"""Retain first mixed-suite attempt and remove only the exact stale prep scripts."""
from hashlib import sha256
import json
from pathlib import Path
import sys

qa = Path(__file__).resolve().parent
evidence = qa / "evidence"
archive = evidence / "mixed-matrix-attempt1"
if archive.is_dir():
    assert (archive / "mixed-matrix.exit").read_text().strip() == "1"
    assert (archive / "mixed-matrix-result.json").is_file()
    assert (evidence / "mixed-matrix-prep-cleanup.log").is_file()
    raise SystemExit(0)
failed = json.loads((evidence / "mixed-matrix-result.json").read_text())
assert failed["candidate"] == 31 and not failed["passed"]
assert set(failed["directions"]) == {"host", "guest"}
assert all(row.get("windows_fixture") == "removed" and row["linux_fixture_removed"] and
           "Unexpected token '-ie'" in row.get("error", "")
           for row in failed["directions"].values())
lock = sha256((evidence / "runtime-lock-windows.json").read_bytes()).hexdigest()
sys.path.insert(0, "/mnt/intern-1tb/.cod-work/winvm")
from winclient import ps
expected = {
    role: sha256((qa / f"prepare-windows-mixed-{role}.ps1").read_bytes().replace(
        b"EXPECTED_LOCK_SHA", lock.encode())).hexdigest() for role in ("host", "guest")
}
code, out, err = ps(rf"""
$ErrorActionPreference='Stop'
$qa='C:\CoopQA\release064-run4'
if ((Get-Content -LiteralPath "$qa\.codcoop-qa-owned" -Raw).Trim() -ne 'CoDCoop release064 run4') {{ throw 'Wrong QA root' }}
foreach ($pair in @(@('host','{expected["host"]}'),@('guest','{expected["guest"]}'))) {{
    $role=$pair[0]
    if ((Test-Path -LiteralPath "$qa\mixed-$role-run31") -or (Get-ScheduledTask -TaskName "CoDCoop-LateJoin064-$($role)31" -ErrorAction SilentlyContinue)) {{
        throw 'Fixture still present'
    }}
    $path=Join-Path $qa "prepare-mixed31-$role.ps1"
    if (Test-Path -LiteralPath $path) {{
        if ((Get-FileHash -LiteralPath $path).Hash -ine $pair[1]) {{ throw 'Unexpected staging script' }}
        Remove-Item -LiteralPath $path
        Write-Output "Removed stale $role prep script"
    }}
}}
""")
(evidence / "mixed-matrix-prep-cleanup.log").write_text(out + err)
assert code == 0
archive.mkdir()
for name in ("mixed-fixtures", "mixed-fixtures-reverse", "mixed-matrix-result.json", "mixed-matrix.exit", "mixed-matrix-driver.log"):
    old = evidence / name
    assert old.exists(), name
    old.rename(archive / name)
