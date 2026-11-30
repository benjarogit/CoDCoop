"""Retry the candidate 31 natural mixed-platform UO credits transition.

Derivative of run-mixed-credits.py. The only changes are an unbuffered
driver (so a hang is observable in driver.log) and a longer driver
timeout (2700 s) to cover the ~595 s natural credits plus VM startup.
The earlier attempt was killed after 1800 s while it waited on the shared
Linux fixture lock held by the concurrent launcher-to-play unit.
"""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory

qa = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("mixed_matrix_fixture", qa / "run-mixed-matrix.py")
matrix = importlib.util.module_from_spec(spec)
spec.loader.exec_module(matrix)
assert matrix.artifacts["candidate"] == 31 and matrix.artifacts["package_contents_verified"]
assert all(shutil.disk_usage(path).free >= (60 << 30) for path in (qa, matrix.linux_source))
evidence = qa / "evidence" / "windows-host-credits"
evidence.mkdir()
driver = [sys.executable, "-u", "-B", str(qa / "run-windows-host-credits.py")]
fixture_root = None
result = {"commit": matrix.artifacts["commit"], "passed": False}
try:
    with TemporaryDirectory(prefix=".codcoop-mixed-credits31-retry.", dir="/mnt/daten") as fixture_root:
        fixture = Path(fixture_root) / "game"
        linux, launcher_digest = matrix.prepare_linux(fixture, evidence)
        windows = matrix.prepare_windows("host", evidence)
        assert linux["ok"] and windows["suite"]["ok"]
        assert linux["variants"] == windows["suite"]["variants"]
        proof = {"commit": result["commit"], "linux": linux, "windows": windows,
                 "linux_launcher_sha256": launcher_digest}
        (evidence / "prepared-suites.json").write_text(json.dumps(proof, indent=2) + "\n")
        env = dict(os.environ, CODCOOP_QA_MIXED_LINUX=str(fixture), PYTHONUNBUFFERED="1")
        matrix.run_command(driver + ["--stage-driver"], evidence / "driver-stage.log",
                           env=env, timeout=240, check=True)
        completed = matrix.run_command(driver, evidence / "driver.log", env=env, timeout=2700)
        runtime = matrix.load(evidence / "mixed-credits-reconnect.json")
        result["transition_passed"] = (completed.returncode == 0 and runtime["ok"] and
                                       runtime["package_commit"] == result["commit"] and
                                       runtime["temporary_removed"])
except Exception as error:
    result["error"] = str(error)
finally:
    result["linux_fixture_removed"] = fixture_root is None or not Path(fixture_root).exists()
    try:
        result["windows_fixture"] = matrix.cleanup_windows("host")
    except Exception as error:
        result["windows_cleanup_error"] = str(error)
    result["passed"] = (result.get("transition_passed", False) and
                        result["linux_fixture_removed"] and result.get("windows_fixture") == "removed")
    (evidence / "result.json").write_text(json.dumps(result, indent=2) + "\n")
raise SystemExit(not result["passed"])
