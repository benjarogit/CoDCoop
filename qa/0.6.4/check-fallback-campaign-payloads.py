"""Match the pinned legacy archive and both stored campaign PK3 payloads."""
from hashlib import sha256
import io
import json
from pathlib import Path
import struct
from urllib.request import Request, urlopen
from zipfile import ZIP_STORED, ZipFile

evidence = Path(__file__).resolve().parent / "evidence"
catalogue = json.loads((evidence / "campaign-mod-origin-catalog31.json").read_bytes())
url = catalogue["archive_url"]
length = catalogue["archive_bytes"]


def download_range(start, end):
    assert 0 <= start <= end < length and end - start < 1_000_000
    request = Request(url, headers={"Range": f"bytes={start}-{end}"})
    with urlopen(request, timeout=18) as response:
        assert response.status == 206
        assert response.headers["Content-Range"] == f"bytes {start}-{end}/{length}"
        data = response.read(end - start + 2)
    assert len(data) == end - start + 1
    return data


tail_start = length - 65557
tail = download_range(tail_start, length - 1)
end = tail.rindex(b"PK\x05\x06")
format_string = "<4s4H2IH"
signature, disk, directory_disk, disk_entries, count, directory_size, directory_start, comment = (
    struct.unpack_from(format_string, tail, end)
)
assert disk == directory_disk == 0 and disk_entries == count
assert end + 22 + comment == len(tail) and directory_start + directory_size == tail_start + end
directory = download_range(directory_start, directory_start + directory_size - 1)
# Read ZipInfo from a directory-only ZIP, with its original member offsets preserved.
standalone_eocd = struct.pack(format_string, signature, 0, 0, count, count, directory_size, 0, 0)
with ZipFile(io.BytesIO(directory + standalone_eocd)) as archive:
    entries = archive.infolist()
assert len(entries) == count

members = []
for path, row in catalogue["campaign_members"].items():
    [declared] = row["fallback_same_name_entries"]
    [entry] = [item for item in entries if item.filename == declared["name"]]
    assert entry.compress_type == ZIP_STORED and entry.file_size == entry.compress_size == row["bundled_size"]
    header_length = 30
    header = download_range(entry.header_offset, entry.header_offset + header_length - 1)
    assert header.startswith(b"PK\x03\x04")
    name_size, extra_size = struct.unpack_from("<HH", header, 26)
    header_extras = download_range(entry.header_offset + header_length,
                                   entry.header_offset + header_length + name_size + extra_size - 1)
    assert header_extras[:name_size].decode("ascii") == entry.filename
    start = entry.header_offset + header_length + name_size + extra_size
    end = start + entry.file_size
    assert end <= directory_start
    members.append((path, row, start, end, sha256()))

digest = sha256()
offset = 0
with urlopen(url, timeout=25) as response:
    assert response.status == 200 and int(response.headers["Content-Length"]) == length
    while block := response.read(2 * 1024 * 1024):
        digest.update(block)
        following = offset + len(block)
        assert following <= length
        for _, _, start, end, member_digest in members:
            if start < following and end > offset:
                member_digest.update(memoryview(block)[max(0, start - offset):min(len(block), end - offset)])
        offset = following
assert offset == length
assert digest.hexdigest() == catalogue["manifest_archive_sha256"]

verified = {}
for path, row, _, _, member_digest in members:
    checksum = member_digest.hexdigest()
    assert checksum == row["bundled_sha256"], path
    verified[path] = checksum
receipt = {
    "scope": "Complete GitHub fallback ZIP streamed once and compared with the manifest and candidate 31 campaign payloads",
    "archive": url,
    "archive_sha256": digest.hexdigest(),
    "archive_bytes_read": offset,
    "package_members_matching_sha256": verified,
    "archive_saved": False,
    "direct_mega_verification": False,
    "redistribution_clearance_verified": False,
    "passed": True,
}
(evidence / "campaign-mod-fallback-sha25631.json").write_text(json.dumps(receipt, indent=2) + "\n")
print("Pinned ZIP and both shipped campaign member SHA-256 values match.")
