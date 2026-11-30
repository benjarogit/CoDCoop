"""Verify the Linux upgrade from the released 0.6.3 AppImage to candidate 31."""
from hashlib import file_digest
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

qa = Path(__file__).resolve().parent
repo = qa.parents[1]
evidence = qa / "evidence"
report = evidence / "linux-upgrade-063"
report.mkdir()
filename = "Install-CoD-Coop-Linux-x86_64.AppImage"
original = repo / "build/release-0.6.3" / filename
current = qa / "installers" / filename
fixture_source = Path("/mnt/daten/.codcoop-release064-source-run4")
lock_name = Path("coop/runtime-lock.json")
launch_name = Path("coop/launcher/CoD-Coop-Launcher")
config = Path("Main/config.cfg")
save = Path("sp_improved/save/autosave/upgrade-qa.svg")


def sha256(path):
    with path.open("rb") as data:
        return file_digest(data, "sha256").hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def run(command, phase, *, expected=0, cwd=None, env=None):
    with (report / f"{phase}.log").open("wb") as log:
        result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT,
                                timeout=720, cwd=cwd, env=env, check=False)
    assert result.returncode == expected, (phase, result.returncode)


def extract(executable, phase, scratch):
    root = scratch / phase
    root.mkdir()
    run([str(executable), "--appimage-extract"], f"extract-{phase}", cwd=root)
    return root / "squashfs-root"


def build_fixture(game, suites):
    assert (fixture_source / ".codcoop-qa-owned").read_text().strip() == "CoDCoop release064 source run4"
    for source in sorted(fixture_source.rglob("*")):
        if not source.is_file() or source.name == ".codcoop-qa-owned":
            continue
        assert not source.is_symlink(), source
        rel = source.relative_to(fixture_source)
        target = game / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        may_replace = source.suffix != ".pk3" or source.name.startswith("localized_") or any(
            (suite / rel).is_file() for suite in suites)
        (shutil.copy2 if may_replace else os.link)(source, target)
    (game / ".codcoop-qa-owned").write_text("CoDCoop 0.6.3 to candidate 31 isolated upgrade\n")


prior_hashes = {name: digest for digest, name in (
    row.split() for row in (evidence / "published-v0.6.3-SHA256SUMS").read_text().splitlines())}
candidate = load(evidence / "integrated-package-result.json")
assert candidate["candidate"] == 31 and candidate["package_contents_verified"]
assert sha256(original) == prior_hashes[filename]
assert sha256(current) == candidate["artifacts"][filename]["sha256"]
assert all(shutil.disk_usage(path).free >= 60 * 2**30 for path in (qa, fixture_source))
with TemporaryDirectory(dir=qa, prefix="linux-upgrade-063-run31.") as work_dir, \
     TemporaryDirectory(dir="/mnt/daten", prefix=".codcoop-upgrade-063-run31.") as game_dir:
    scratch, game = Path(work_dir), Path(game_dir)
    previous, upgraded = (extract(image, phase, scratch) for image, phase in (
        (original, "v063"), (current, "candidate31")))
    setup_suffix = Path("usr/bin/CoDCoop-Setup/suite")
    suites = tuple(image / setup_suffix for image in (previous, upgraded))
    old_lock, new_lock = (load(suite / lock_name) for suite in suites)
    assert old_lock["suite_version"] == "0.6.3" and new_lock["suite_version"] == "0.6.4"
    assert (suites[1] / lock_name).read_bytes() == (evidence / "runtime-lock-linux.json").read_bytes()
    build_fixture(game, suites)
    env = dict(os.environ, XDG_CONFIG_HOME=str(scratch / "config"), XDG_CACHE_HOME=str(scratch / "cache"),
               XDG_DATA_HOME=str(scratch / "data"), QT_QPA_PLATFORM="offscreen")

    def setup(root, phase, *args, **kwargs):
        run([str(root / "AppRun"), "--backend", "--game", str(game), *args], phase, env=env, **kwargs)

    def validate(phase, expected_lock):
        command = [str(game / launch_name), "--internal-command", "suite", "check", "--game", str(game)]
        if expected_lock["suite_version"] == "0.6.4":
            command.append("--quick")
        result = subprocess.check_output(command, cwd=game, env=env, timeout=360)
        (report / f"{phase}-check.json").write_bytes(result)
        data = json.loads(result)
        assert data["ok"] and not data["errors"]
        assert data["suite_version"] == expected_lock["suite_version"]
        assert set(data["variants"]) == {"cod1", "uo", "sp_improved", "united_fronts"}
        assert sha256(game / launch_name) == expected_lock["files"][launch_name.as_posix()]
        assert load(game / lock_name) == expected_lock
        receipt_path = game / "coop/install.json"
        return sha256(receipt_path)

    setup(previous, "install-v063", "--yes", "--language", "en")
    old_receipt_hash = validate("v063", old_lock)
    for rel, payload in ((config, b'seta name "Upgrade QA"\n'), (save, b"Upgrade fixture save\n")):
        (game / rel).parent.mkdir(parents=True, exist_ok=True)
        (game / rel).write_bytes(payload)
    personal = {rel: sha256(game / rel) for rel in (config, save)}
    setup(upgraded, "upgrade", "--repair", "--yes", "--language", "en")
    upgraded_receipt_hash = validate("candidate31", new_lock)
    assert upgraded_receipt_hash != old_receipt_hash
    assert all(sha256(game / rel) == digest for rel, digest in personal.items())
    shortcut = Path(env["XDG_DATA_HOME"]) / "applications/codcoop.desktop"
    assert shortcut.is_file() and "Exec=" in shortcut.read_text() and str(game) in shortcut.read_text()
    # Older journals omit the metadata required for complete uninstall.
    receipt = game / "coop/install.json"
    before_preview = {item: sha256(item) for item in (receipt, game / launch_name, shortcut)}
    setup(upgraded, "legacy-uninstall-preview", "--uninstall", "--dry-run", expected=2)
    assert "an older backup lacks the checksums needed for full uninstall; use rollback" in (
        report / "legacy-uninstall-preview.log").read_text()
    assert all(sha256(item) == digest for item, digest in before_preview.items())
    setup(upgraded, "rollback-candidate31", "--rollback")
    validate("rollback-v063", old_lock)
    assert all(sha256(game / rel) == digest for rel, digest in personal.items())

result = {
    "candidate": 31, "commit": candidate["commit"], "baseline_release": "v0.6.3",
    "baseline_appimage_sha256": prior_hashes[filename], "candidate_appimage_sha256": candidate["artifacts"][filename]["sha256"],
    "verified_variants": ["cod1", "uo", "sp_improved", "united_fronts"], "personal_files_retained": 2,
    "patched_launcher_and_menu_entry_verified": True, "legacy_uninstall_preview_rejected_without_changes": True,
    "rollback_to_063_verified": True, "temporary_removed": not scratch.exists() and not game.exists(), "passed": True,
}
assert result["temporary_removed"]
(report / "result.json").write_text(json.dumps(result, indent=2) + "\n")
