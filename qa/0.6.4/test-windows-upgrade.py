"""Stage the released Windows 0.6.3 installer by verified delta and test upgrade."""
from base64 import b64encode
from hashlib import file_digest, sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
from secrets import token_hex
import sys
from threading import Thread
from zipfile import ZipFile, ZIP_DEFLATED

qa = Path(__file__).resolve().parent
evidence = qa / "evidence"
report = evidence / "windows-upgrade-063"
report.mkdir()
sys.path.insert(0, "/mnt/intern-1tb/.cod-work/winvm")
from winclient import ps

prefix = r"""
$ErrorActionPreference='Stop'
$qa='C:\CoopQA\release064-run4'
if ((Get-Content -LiteralPath "$qa\.codcoop-qa-owned" -Raw).Trim() -ne 'CoDCoop release064 run4') { throw 'Wrong QA root' }
$previous=Join-Path $qa 'package-v063-upgrade-run31'
$stage=Join-Path $qa 'package-mainline-run31'
$delta=Join-Path $qa 'delta-v063-upgrade-run31.zip'
$driver=Join-Path $qa 'native-upgrade-063-run31.ps1'
$test=Join-Path $qa 'upgrade-063-run31'
"""

def remote(name, script):
    status, output, error = ps(prefix + script)
    (report / f"{name}.log").write_text(output + error)
    if status:
        raise RuntimeError(f"Windows QA step failed: {name}")
    return output.strip()


filename = "Install-CoD-Coop-Windows-x86_64.zip"
old_path = qa.parents[1] / "build/release-0.6.3" / filename
prior_hashes = dict(reversed(line.split()) for line in (evidence / "published-v0.6.3-SHA256SUMS").read_text().splitlines())
with old_path.open("rb") as file:
    assert file_digest(file, "sha256").hexdigest() == prior_hashes[filename]
package = json.loads((evidence / "integrated-package-result.json").read_text())
assert package["candidate"] == 31 and package["package_contents_verified"]
target_lock = (evidence / "runtime-lock-windows.json").read_bytes()
current = json.loads(target_lock)["files"]
buffer = BytesIO()
with ZipFile(old_path) as archive:
    raw_lock = archive.read("suite/coop/runtime-lock.json")
    old = json.loads(raw_lock)
    assert old["suite_version"] == "0.6.3"
    same = sorted(name for name, digest in old["files"].items() if current.get(name) == digest)
    source = {member.filename for member in archive.infolist() if not member.is_dir()}
    assert {"suite/" + name for name in old["files"]} <= source
    for name in source:
        assert not PurePosixPath(name).is_absolute() and ".." not in PurePosixPath(name).parts
    with ZipFile(buffer, "w", ZIP_DEFLATED, compresslevel=1) as delta:
        delta.writestr("shared-members.json", json.dumps(same))
        for name in sorted(source - {"suite/" + name for name in same}):
            data = archive.read(name)
            pinned = old["files"].get(name.removeprefix("suite/"))
            if pinned:
                assert sha256(data).hexdigest() == pinned, name
            delta.writestr(name, data)
    old_setup = sha256(archive.read("Install-CoD-Coop.exe")).hexdigest()
data = buffer.getvalue()
token = token_hex(12)
delta_sha = sha256(data).hexdigest()
old_lock = sha256(raw_lock).hexdigest()

class DeltaRequest(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != f"/{token}/delta.zip":
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


replacements = {
    "EXPECTED_SETUP_SHA": package["artifacts"]["Install-CoD-Coop.exe"]["sha256"],
    "EXPECTED_LOCK_SHA": sha256(target_lock).hexdigest(),
    "EXPECTED_LAUNCHER_SHA": package["runtime"]["windows"]["launcher_sha256"],
    "OLD_SETUP_SHA": old_setup, "OLD_LOCK_SHA": old_lock,
    "OLD_LAUNCHER_SHA": old["files"]["coop/launcher/CoD-Coop-Launcher.exe"],
}
payload = (qa / "windows-upgrade-063.ps1").read_text()
for key, value in replacements.items():
    assert key in payload
    payload = payload.replace(key, value)
driver_bytes = payload.encode()
driver_sha = sha256(driver_bytes).hexdigest()

try:
    with ThreadingHTTPServer(("127.0.0.1", 0), DeltaRequest) as listener:
        worker = Thread(target=listener.serve_forever, daemon=True)
        worker.start()
        try:
            url = f"http://10.0.2.2:{listener.server_address[1]}/{token}/delta.zip"
            stage = json.loads(remote("legacy-package-stage", rf"""
if ((Get-Content -LiteralPath "$stage\.codcoop-qa-owned" -Raw).Trim() -ne 'CoDCoop mainline064 Windows stage run31' -or
    (Get-FileHash -LiteralPath "$stage\suite\coop\runtime-lock.json").Hash -ine '{replacements["EXPECTED_LOCK_SHA"]}') {{ throw 'Current stage mismatch' }}
foreach ($path in @($previous,$delta,$test,$driver)) {{ if (Test-Path -LiteralPath $path) {{ throw 'Previous upgrade fixture exists' }} }}
if (Get-Process -Name CoDSP,CoDUOSP,Install-CoD-Coop,CoD-Coop-Launcher -ErrorAction SilentlyContinue) {{ throw 'Game or installer running' }}
& curl.exe -fsS --max-time 120 -o $delta '{url}'
if ($LASTEXITCODE -or (Get-FileHash -LiteralPath $delta).Hash -ine '{delta_sha}') {{ throw 'Delta checksum mismatch' }}
New-Item -ItemType Directory -Path $previous | Out-Null
Set-Content -LiteralPath "$previous\.codcoop-qa-owned" 'CoDCoop published v0.6.3 stage for upgrade run31'
Expand-Archive -LiteralPath $delta -DestinationPath $previous
$names=Get-Content -Raw -LiteralPath "$previous\shared-members.json" | ConvertFrom-Json
foreach ($name in $names) {{
    $from=Join-Path "$stage\suite" $name
    $to=Join-Path "$previous\suite" $name
    if ((Get-Item -LiteralPath $from).Attributes -band [IO.FileAttributes]::ReparsePoint) {{ throw 'Invalid staging source' }}
    New-Item -Force -ItemType Directory -Path (Split-Path $to) | Out-Null
    New-Item -ItemType HardLink -Path $to -Target $from | Out-Null
}}
Remove-Item -LiteralPath "$previous\shared-members.json"
Remove-Item -LiteralPath $delta
if ((Get-FileHash -LiteralPath "$previous\suite\coop\runtime-lock.json").Hash -ine '{old_lock}') {{ throw 'Older lock mismatch' }}
[ordered]@{{hardlinked=@($names).Count; deltaSha256='{delta_sha}'}} | ConvertTo-Json -Compress
"""))
            assert stage["hardlinked"] == len(same)
        finally:
            listener.shutdown()
            worker.join(timeout=5)

    remote("new-driver", "New-Item -ItemType File -Path $driver | Out-Null")
    for offset in range(0, len(driver_bytes), 750):
        block = b64encode(driver_bytes[offset:offset+750]).decode()
        remote("driver-transfer", rf"""
$data=[Convert]::FromBase64String('{block}')
$stream=[IO.File]::Open($driver,[IO.FileMode]::Append)
try {{ $stream.Write($data,0,$data.Length) }} finally {{ $stream.Dispose() }}
""")
    result = json.loads(remote("upgrade-run", rf"""
if ((Get-FileHash -LiteralPath $driver).Hash -ine '{driver_sha}') {{ throw 'Upgrade driver mismatch' }}
$tokens=$null
$errors=$null
$null=[Management.Automation.Language.Parser]::ParseFile($driver,[ref]$tokens,[ref]$errors)
if ($errors.Count) {{ throw ($errors | Out-String) }}
& powershell.exe -NoProfile -NonInteractive -ExecutionPolicy RemoteSigned -File $driver
exit $LASTEXITCODE
"""))
    assert result["ok"] and result["rolledBackTo063"] and result["originalShortcutRestored"]
    assert result["personalFiles"] == 2 and result["verifiedVariants"] == 4
    assert result["verifiedOriginalBaseline"] and result["legacyPreviewReadOnly"] and result["legacyPreviewExit"] == 0
finally:
    # Retain logs before clearing any owned fixture, and never remove a live installation.
    remote("fixture-logs", r"""
if (Test-Path -LiteralPath $test) {
    if ((Get-Content -LiteralPath "$test\.codcoop-qa-owned" -Raw).Trim() -ne 'CoDCoop 0.6.3 to candidate 31 native upgrade') { throw 'Wrong upgrade fixture' }
    Get-ChildItem -LiteralPath $test -File | Where-Object { $_.Extension -in '.out','.err' } | ForEach-Object {
        Write-Output $_.Name
        Get-Content -Tail 18 -LiteralPath $_.FullName
    }
}
""")
    remote("cleanup", rf"""
if (Get-CimInstance Win32_Process | Where-Object {{ $_.ExecutablePath -like "$test\*" -or $_.ExecutablePath -like "$previous\*" }}) {{ throw 'Test still active' }}
foreach ($entry in @(@{{path=$test; marker='CoDCoop 0.6.3 to candidate 31 native upgrade'}},
                     @{{path=$previous; marker='CoDCoop published v0.6.3 stage for upgrade run31'}})) {{
    if (!(Test-Path -LiteralPath $entry.path)) {{ continue }}
    if ((Get-Item -LiteralPath $entry.path).Attributes -band [IO.FileAttributes]::ReparsePoint -or
        (Get-Content -LiteralPath (Join-Path $entry.path '.codcoop-qa-owned') -Raw).Trim() -ne $entry.marker) {{ throw 'Wrong cleanup fixture' }}
    Remove-Item -LiteralPath $entry.path -Recurse
}}
if ((Test-Path -LiteralPath $driver) -and (Get-FileHash -LiteralPath $driver).Hash -ieq '{driver_sha}') {{ Remove-Item -LiteralPath $driver }}
if ((Test-Path -LiteralPath $delta) -and (Get-FileHash -LiteralPath $delta).Hash -ieq '{delta_sha}') {{ Remove-Item -LiteralPath $delta }}
foreach ($path in @($previous,$test,$driver,$delta)) {{ if (Test-Path -LiteralPath $path) {{ throw 'Fixture retained for follow-up' }} }}
'Removed'
""")

result.update(candidate=31, commit=package["commit"], baseline_release="v0.6.3",
              baseline_windows_sha256=prior_hashes[filename], candidate_windows_sha256=package["artifacts"][filename]["sha256"],
              confirmed_shared_files=len(same), transfer_bytes=len(data), temporary_removed=True, passed=True)
(report / "result.json").write_text(json.dumps(result, indent=2) + "\n")
