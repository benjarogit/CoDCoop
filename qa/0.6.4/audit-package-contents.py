"""Audit verified candidate 31 package members and selected third-party inputs."""
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile

qa = Path(__file__).resolve().parent
evidence = qa / "evidence"
installers = qa / "installers"
image_tree = Path(sys.argv[1]).resolve()
assert image_tree.name == "squashfs-root" and image_tree.parent.parent == qa
assert (image_tree.parent / ".codcoop-qa-owned").read_text().strip() in {
    "CoDCoop Linux package verification and setup run31"
}
linux_setup = image_tree / "usr/bin/CoDCoop-Setup"
linux_suite = linux_setup / "suite"
linux_name = "Install-CoD-Coop-Linux-x86_64.AppImage"
windows_name = "Install-CoD-Coop-Windows-x86_64.zip"

def load(path):
    return json.loads(path.read_bytes())

package = load(evidence / "integrated-package-result.json")
verified = load(evidence / "package-content.json")
assert package["candidate"] == verified["candidate"] == 31
assert verified["archive_runtime_inventories_exact"] and verified["exact_runtime_digests_verified"]
windows_lock = load(evidence / "runtime-lock-windows.json")
linux_lock = load(evidence / "runtime-lock-linux.json")
assert load(linux_suite / "coop/runtime-lock.json") == linux_lock

risky_file = re.compile(
    r"(?:^|/)(?:\.git|\.env(?:\.[^/]+)?|__pycache__|test(?:s|data)?|debug|"
    r"id_rsa|id_ed25519|steam_appid\.txt|profile\.ini|session\.lock|"
    r"runtime-state\.json|userconfig\.cfg|uoconfig\.cfg)(?:/|$)"
    r"|\.(?:pdb|log|dmp|qcow2|pem|pfx)$", re.IGNORECASE
)
credential_key = re.compile(
    rb"(?im)^\s*(?:github_token|gh_token|steam_api_key|password|client_secret|"
    rb"access_token|refresh_token|api_key)\s*[:=]\s*['\"]?[A-Za-z0-9+/=_-]{16,}"
    rb"|-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----"
)
config_suffixes = {".ini", ".cfg", ".conf", ".json", ".toml", ".yaml", ".yml", ".env"}
limit = 2 * 1024 * 1024

def inspect(records, read_data):
    filenames = []
    indicators = []
    inspected = 0
    for name, size in records.items():
        if risky_file.search(name):
            filenames.append(name)
        if Path(name).suffix.lower() in config_suffixes and size <= limit:
            inspected += 1
            if credential_key.search(read_data(name)):
                indicators.append(name)
    return {"regular_entries": len(records), "flagged_filenames": sorted(filenames),
            "text_configuration_files_inspected": inspected,
            "credential_indicator_paths": sorted(indicators)}

linux_records = {
    path.relative_to(image_tree).as_posix():path.stat().st_size
    for path in image_tree.rglob("*") if path.is_file() and not path.is_symlink()
}
selected = load(qa.with_name("qa-mainline064-run20") / "evidence/selected-distribution-inputs.json")
with ZipFile(installers / windows_name) as windows_zip:
    assert json.loads(windows_zip.read("suite/coop/runtime-lock.json")) == windows_lock
    windows_records = {entry.filename: entry.file_size for entry in windows_zip.infolist() if not entry.is_dir()}
    windows_report = inspect(windows_records, windows_zip.read)
    linux_report = inspect(linux_records, lambda name: (image_tree/name).read_bytes())
    linux_prefix = "usr/bin/CoDCoop-Setup/suite/"
    paths = []
    for group in selected["selected_third_party_files"].values():
        for row in group["files"]:
            name = row["path"]
            assert windows_lock["files"][name] == linux_lock["files"][name] == row["sha256"], name
            assert windows_records["suite/"+name] == linux_records[linux_prefix+name] == row["bytes"], name
            paths.append(name)
    base_paths = {entry["path"].casefold() for entry in load(qa/"source/content/base-packages.json")["packages"]}
    base_members = {}
    for name, records, prefix in ((windows_name, windows_records, "suite/"), (linux_name, linux_records, linux_prefix)):
        base_members[name] = sorted(
            path.removeprefix(prefix) for path in records
            if path.startswith(prefix) and path.removeprefix(prefix).casefold() in base_paths
        )
        assert not base_members[name]
assert len(paths) == len(set(paths)) == selected["selected_file_count"] == 21
report = {
    "candidate": 31, "package_source_commit": package["commit"],
    "artifact_sha256": {name: package["artifacts"][name]["sha256"] for name in (windows_name, linux_name)},
    "scope": "All regular filenames and configuration text up to 2 MiB in the two installer archives. No binaries, embedded executable resources, or nested archives scanned for credentials.",
    "hygiene": {windows_name: windows_report, linux_name: linux_report},
    "manifest_listed_full_base_archives": base_members,
    "selected_third_party_files": selected["selected_third_party_files"],
    "selected_unchanged_count": len(paths),
    "selected_uncompressed_bytes_per_archive": selected["selected_bytes_per_platform"],
    "redistribution_clearance": "unresolved",
}
pending = evidence / "release-content-audit.tmp"
pending.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
pending.replace(evidence / "release-content-audit.json")
if any(scan["flagged_filenames"] or scan["credential_indicator_paths"] for scan in report["hygiene"].values()):
    raise SystemExit(1)
