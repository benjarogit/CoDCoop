"""Remove the temporary old CoDCoop path after the pre-move jobs stop."""
import json
import os
from pathlib import Path
import subprocess
import time

evidence = Path(__file__).resolve().parent / "evidence"
receipt = json.loads((evidence / "project-relocation.json").read_bytes())
source = Path(receipt["old_path"])
target = Path(receipt["canonical_path"])
jobs = [
    "installed-soak31", "cod1-credits31", "nameplate-geometry31-run2",
    "windows-nameplates31", "launcher-to-play31", "windows-guided-first-use31-run2",
    "mixed-credits31", "checkpoint31",
]
old_argument = os.fsencode(source)


def jobs_still_running():
    units = [f"codcoop-064-{name}.service" for name in jobs]
    output = subprocess.check_output(
        ["systemctl", "--user", "show", "-p", "ActiveState", "--value", *units],
        text=True,
    )
    states = output.split()
    assert len(states) == len(units)
    return any(state not in {"inactive", "failed"} for state in states)


def processes_using_alias():
    for entry in Path("/proc").iterdir():
        if not entry.name.isdigit():
            continue
        try:
            if old_argument in (entry / "cmdline").read_bytes():
                return True
        except (FileNotFoundError, ProcessLookupError, PermissionError):
            continue
    return False


while jobs_still_running() or processes_using_alias():
    time.sleep(15)
assert source.is_symlink() and source.readlink() == target and target.is_dir()
assert os.path.samefile(source, target)
worktrees = subprocess.check_output(
    ["git", "worktree", "list", "--porcelain"], cwd=target, text=True)
assert str(source) not in worktrees and f"worktree {target}\n" in worktrees
if jobs_still_running() or processes_using_alias():
    raise RuntimeError("A process started using the old location during cleanup")
source.unlink()
assert not source.exists() and not source.is_symlink()
(evidence / "project-relocation-alias-cleanup.json").write_text(
    json.dumps({"old_alias_removed": True, "project_path": str(target)}, indent=2) + "\n")
