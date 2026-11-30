from base64 import b64decode, b64encode
from hashlib import sha256
import json
from pathlib import Path
import sys

qa = Path(__file__).resolve().parent
evidence = qa / "evidence"
setup = json.loads((qa / "installers/Install-CoD-Coop.provenance.json").read_text())["setup_sha256"]
lock = sha256((evidence / "runtime-lock-windows.json").read_bytes()).hexdigest()
launcher = json.loads((evidence / "launcher-windows-build.json").read_bytes())["executable_sha256"]
payload = (qa / "windows-lifecycle.ps1").read_text()
for key, value in (("EXPECTED_SETUP_SHA", setup), ("EXPECTED_LOCK_SHA", lock), ("EXPECTED_LAUNCHER_SHA", launcher)):
    assert key in payload and len(value) == 64
    payload = payload.replace(key, value)
payload = payload.encode("utf-8")
digest = sha256(payload).hexdigest()
sys.path.insert(0, "/mnt/intern-1tb/.cod-work/winvm")
from winclient import ps

prefix = r"""
$ErrorActionPreference='Stop'
$qa='C:\CoopQA\release064-run4'
if ((Get-Content -LiteralPath "$qa\.codcoop-qa-owned") -ne 'CoDCoop release064 run4') { throw 'Wrong QA root' }
$path=Join-Path $qa 'native-lifecycle31.ps1'
$scratch=Join-Path $qa 'fresh-lifecycle-run31'
"""

def remote(step, body):
    status, out, error = ps(prefix + body)
    if step != "compact-screenshot" or status:
        (evidence / f"windows-lifecycle-{step}.log").write_text(out + error)
    if status:
        raise RuntimeError(f"Native Windows lifecycle step failed: {step}")
    return out

if "--reuse-staged" not in sys.argv:
    remote("stage-ready", r"""
if ((Test-Path -LiteralPath $path) -or (Test-Path -LiteralPath $scratch)) { throw 'QA destination already exists' }
New-Item -ItemType File -Path $path | Out-Null
""")
    for offset in range(0, len(payload), 750):
        encoded = b64encode(payload[offset:offset+750]).decode("ascii")
        remote("stage-transfer", rf"""
$bytes=[Convert]::FromBase64String('{encoded}')
$stream=[IO.File]::Open($path,[IO.FileMode]::Append)
try {{$stream.Write($bytes,0,$bytes.Length)}} finally {{$stream.Dispose()}}
""")
remote("stage-verify", rf"""
if ((Get-FileHash -LiteralPath $path).Hash -ine '{digest}') {{ throw 'Windows driver hash mismatch' }}
$tokens=$null
$errors=$null
$null=[Management.Automation.Language.Parser]::ParseFile($path,[ref]$tokens,[ref]$errors)
if ($errors.Count) {{ throw ($errors | Out-String) }}
[ordered]@{{sha256='{digest}'; parserErrors=$errors.Count}} | ConvertTo-Json -Compress
""")
record = json.loads(remote("retry", rf"""
if ((Test-Path -LiteralPath $scratch) -or (Get-FileHash -LiteralPath $path).Hash -ine '{digest}') {{
    throw 'Unexpected lifecycle fixture or changed test script'
}}
& powershell.exe -NoProfile -NonInteractive -ExecutionPolicy RemoteSigned -File $path
exit $LASTEXITCODE
"""))
assert record["ok"] and set(record["validatedVariants"]) == {"cod1", "uo", "sp_improved", "united_fronts"}
setup = json.loads((qa / "installers/Install-CoD-Coop.provenance.json").read_text())["setup_sha256"]
assert record["setupSha"] == setup and record["installedYapSha256"] == "f9126b51f0abd78389504ba3eafc6f423b5881ba76644a7cd07a26d0a982ce6d"
assert record["launcherCompact"]["fits"]
assert record["launcherCompact"]["scale"] == 2
encoded = remote("compact-screenshot", r"""
if ((Get-Content -LiteralPath "$scratch\.codcoop-qa-owned") -ne 'CoDCoop candidate 31 native lifecycle') {
    throw 'Unowned lifecycle fixture'
}
[Console]::Write([Convert]::ToBase64String([IO.File]::ReadAllBytes("$scratch\launcher-compact.png")))
""")
image = b64decode(encoded, validate=True)
assert sha256(image).hexdigest() == record["launcherCompact"]["sha256"]
(evidence / "windows-installed-launcher-compact.png").write_bytes(image)
remote("cleanup", rf"""
if ((Get-Content -LiteralPath "$scratch\.codcoop-qa-owned") -ne 'CoDCoop candidate 31 native lifecycle') {{
    throw 'Unowned lifecycle fixture'
}}
if ((Get-FileHash -LiteralPath $path).Hash -ine '{digest}') {{ throw 'Changed Windows test script' }}
Remove-Item -LiteralPath $scratch -Recurse -Force
Remove-Item -LiteralPath $path
""")
record["temporaryRemoved"] = True
(evidence / "windows-installed-lifecycle.json").write_text(json.dumps(record, indent=2)+"\n")
print(json.dumps(record), flush=True)
