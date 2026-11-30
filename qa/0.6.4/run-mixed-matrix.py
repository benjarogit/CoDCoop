"""Coordinate the existing direct-IP mixed-platform checks on candidate 31."""
from base64 import b64encode
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

qa = Path(__file__).resolve().parent
evidence = qa / "evidence"
sys.path.insert(0, "/mnt/intern-1tb/.cod-work/winvm")
from winclient import ps

vm_root = r"C:\CoopQA\release064-run4"
shared_guard = rf"""
$ErrorActionPreference='Stop'
$qa='{vm_root}'
if ((Get-Content -LiteralPath "$qa\.codcoop-qa-owned" -Raw).Trim() -ne 'CoDCoop release064 run4') {{ throw 'Wrong QA root' }}
"""
linux_source = Path("/mnt/daten/.codcoop-mainline064-guest-run2")
original_lock_path = qa.with_name("qa-mainline064-run28") / "evidence/runtime-lock-linux.json"
linux_lock_path = evidence / "runtime-lock-linux.json"
windows_lock_path = evidence / "runtime-lock-windows.json"
artifacts = json.loads((evidence / "integrated-package-result.json").read_text())


def load(path):
    return json.loads(path.read_bytes())


def remote(command):
    status, output, error = ps(shared_guard + command)
    if status:
        raise RuntimeError(output + error)
    return output.strip()


def run_command(command, target, **kwargs):
    with target.open("wb") as log:
        return subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, **kwargs)


def attach(fixture, source, name, copy=False):
    file = source / name
    assert file.is_file() and not file.is_symlink(), name
    relative = Path(name)
    assert not relative.is_absolute() and ".." not in relative.parts
    destination = fixture / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    (shutil.copy2 if copy else os.link)(file, destination)


def prepare_linux(fixture, report_dir):
    assert (linux_source / ".codcoop-qa-owned").read_text().strip() == "CoDCoop mainline064 guest run2"
    assert (linux_source / "coop/runtime-lock.json").read_bytes() == original_lock_path.read_bytes()
    before, after = (load(path)["files"] for path in (original_lock_path, linux_lock_path))
    assert before.keys() == after.keys()
    changed = {name for name in before if before[name] != after[name]}
    assert changed == {"coop/launcher/CoD-Coop-Launcher", "coop/launcher/launcher-build.json",
                       "coop/launcher/_internal/base_library.zip"}
    receipt = load(linux_source / "coop/install.json")
    original_audio = {"mss32.dll"} | {
        path.relative_to(linux_source).as_posix() for path in (linux_source / "miles").iterdir() if path.is_file()
    }
    files = (receipt["files"].keys() | original_audio | changed | {"coop/variants.json"}) - {
        "coop/runtime-lock.json", "coop/install.json"}
    for name in sorted(files):
        attach(fixture, qa / "suite-linux" if name in changed else linux_source, name, copy=name in changed)
    shutil.copy2(linux_lock_path, fixture / "coop/runtime-lock.json")
    marker = fixture / ".codcoop-qa-owned"
    marker.write_text("CoDCoop candidate 31 mixed Linux\n")
    launcher = fixture / "coop/launcher/CoD-Coop-Launcher"
    digest = sha256(launcher.read_bytes()).hexdigest()
    assert digest == artifacts["runtime"]["linux"]["launcher_sha256"]
    command = [str(launcher), "--internal-command", "suite"]
    run_command([*command, "seal", "--game", str(fixture), "--variant", "united_fronts"],
                report_dir / "linux-seal.log", cwd=fixture, timeout=360, check=True)
    result = subprocess.check_output([*command, "check", "--game", str(fixture), "--quick"],
                                     cwd=fixture, timeout=120)
    (report_dir / "linux-suite-check.json").write_bytes(result)
    return json.loads(result), digest


def prepare_windows(role, report_dir):
    path = f"prepare-mixed31-{role}.ps1"
    payload = (qa / f"prepare-windows-mixed-{role}.ps1").read_bytes()
    payload = payload.replace(b"EXPECTED_LOCK_SHA", sha256(windows_lock_path.read_bytes()).hexdigest().encode())
    digest = sha256(payload).hexdigest()
    remote(rf"""
$path=Join-Path $qa '{path}'
if (Test-Path -LiteralPath $path) {{ throw 'Previous staging script exists' }}
New-Item -ItemType File -Path $path | Out-Null
""")
    try:
        for index in range(0, len(payload), 750):
            block = b64encode(payload[index:index + 750]).decode()
            remote(rf"""
$path=Join-Path $qa '{path}'
[byte[]]$block=[Convert]::FromBase64String('{block}')
$stream=[IO.File]::Open($path,[IO.FileMode]::Append)
try {{ $stream.Write($block,0,$block.Length) }} finally {{ $stream.Dispose() }}
""")
        output = remote(rf"""
$path=Join-Path $qa '{path}'
if ((Get-FileHash -LiteralPath $path).Hash -ine '{digest}') {{ throw 'Staging driver mismatch' }}
& powershell.exe -NoProfile -NonInteractive -ExecutionPolicy RemoteSigned -File $path
exit $LASTEXITCODE
""")
        (report_dir / "windows-preparation.log").write_text(output + "\n")
        result = json.loads(output)
        assert result["launcherSha256"] == artifacts["runtime"]["windows"]["launcher_sha256"]
        return result
    finally:
        remote(rf"""
$path=Join-Path $qa '{path}'
if ((Get-FileHash -LiteralPath $path).Hash -ieq '{digest}') {{ Remove-Item -LiteralPath $path }}
""")


def cleanup_windows(role):
    return remote(rf"""
$test=Join-Path $qa 'mixed-{role}-run31'
if (!(Test-Path -LiteralPath $test)) {{ Write-Output 'absent'; exit }}
if ((Get-Content -LiteralPath "$test\.codcoop-qa-owned" -Raw).Trim() -ne 'CoDCoop candidate 31 mixed {role}') {{ throw 'Wrong mixed test root' }}
if ((Get-Item -LiteralPath $test).Attributes -band [IO.FileAttributes]::ReparsePoint) {{ throw 'Test root is a reparse point' }}
if (Get-ScheduledTask -TaskName 'CoDCoop-LateJoin064-{role}31' -ErrorAction SilentlyContinue) {{ throw 'Mixed QA task still registered' }}
if ('{role}' -eq 'host' -and (Get-ScheduledTask -TaskName 'CoDCoop-Credits064-WindowsHost31' -ErrorAction SilentlyContinue)) {{ throw 'Credits QA task still registered' }}
if (Get-CimInstance Win32_Process | Where-Object {{$_.ExecutablePath -like "$test\*" -or $_.CommandLine -like "*$test\*"}}) {{ throw 'Mixed fixture still in use' }}
Remove-Item -LiteralPath $test -Recurse
if (Test-Path -LiteralPath $test) {{ throw 'Mixed QA fixture remains' }}
Write-Output 'removed'
""")


if __name__ == "__main__":
    assert artifacts["candidate"] == 31 and artifacts["package_contents_verified"]
    assert shutil.disk_usage(qa).free >= (60 << 30) and shutil.disk_usage(linux_source).free >= (60 << 30)
    cases = (
        ("host", "mixed-fixtures", "run-windows-host-late-join.py", "windows-host-late-join"),
        ("guest", "mixed-fixtures-reverse", "run-linux-host-late-join.py", "late-join-mixed"),
    )
    results = {}
    for role, preparation, driver, proof in cases:
        report_dir = evidence / preparation
        report_dir.mkdir()
        phase = {"windows_role": role, "passed": False}
        directory = None
        try:
            with TemporaryDirectory(prefix=f".codcoop-mixed-run31-{role}.", dir="/mnt/daten") as directory:
                fixture = Path(directory) / "game"
                linux, linux_launcher = prepare_linux(fixture, report_dir)
                windows = prepare_windows(role, report_dir)
                assert linux["ok"] and windows["suite"]["ok"]
                assert linux["variants"] == windows["suite"]["variants"]
                preparing = {"commit": artifacts["commit"], "linux": linux, "windows": windows,
                             "linux_launcher_sha256": linux_launcher}
                (report_dir / "ready.json").write_text(json.dumps(preparing, indent=2) + "\n")
                env = dict(os.environ, CODCOOP_QA_MIXED_LINUX=str(fixture))
                run_command([sys.executable, "-B", str(qa / driver), "--stage-driver"],
                            report_dir / "driver-stage.log", env=env, timeout=240, check=True)
                completed = run_command([sys.executable, "-B", str(qa / driver)], report_dir / "driver.log",
                                        env=env, timeout=1200)
                result = load(evidence / proof / "mixed-package-late-join.json")
                phase["passed"] = (completed.returncode == 0 and result["ok"] and
                                   result["package_run"] == 31 and result["temporary_removed"])
                phase["report"] = f"{proof}/mixed-package-late-join.json"
        except (OSError, ValueError, AssertionError, RuntimeError, subprocess.SubprocessError) as error:
            phase["error"] = str(error)
        finally:
            phase["linux_fixture_removed"] = directory is None or not Path(directory).exists()
            try:
                phase["windows_fixture"] = cleanup_windows(role)
            except Exception as error:
                phase["windows_cleanup_error"] = str(error)
            (report_dir / "cleanup.json").write_text(json.dumps(phase, indent=2) + "\n")
        results[role] = phase

    passed = all(row["passed"] and row["linux_fixture_removed"] and row.get("windows_fixture") == "removed"
                 for row in results.values())
    (evidence / "mixed-matrix-result.json").write_text(json.dumps({
        "candidate": 31, "commit": artifacts["commit"], "scope": "local direct UDP through QEMU",
        "directions": results, "passed": passed,
    }, indent=2) + "\n")
    raise SystemExit(not passed)
