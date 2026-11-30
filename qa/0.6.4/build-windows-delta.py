import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

run = Path(__file__).resolve().parent
base = run.with_name("qa-mainline064-run30")
evidence = run / "evidence"
installers = run / "installers"
def read(path):
    return json.loads(path.read_bytes())
def hash_file(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

previous = read(base / "evidence/runtime-lock-windows.json")["files"]
lock_path = evidence / "runtime-lock-windows.json"
current = read(lock_path)["files"]
assert previous.keys() == current.keys()
changed = sorted(name for name in current if current[name] != previous.get(name))
windows_zip = installers / "Install-CoD-Coop-Windows-x86_64.zip"
delta = installers / "native-repair-delta.zip"
setup = read(installers / "Install-CoD-Coop.provenance.json")["setup_sha256"]
current_content = read(evidence / "package-content.json")
assert current_content["candidate"] == 31 and current_content["archive_runtime_inventories_exact"]
extra = current_content["windows_approved_localizations_outside_lock"]
previous_extra = read(base / "evidence/package-content.json")["windows_approved_localizations_outside_lock"]
assert extra == previous_extra == ["Main/localized_english_codcoop_ui.pk3"]
changed_extras = {"suite/" + name: hash_file(run / "suite-windows" / name) for name in extra}
with ZipFile(windows_zip) as full, ZipFile(delta, "x", ZIP_DEFLATED, compresslevel=1) as subset:
    expected = {
        "Install-CoD-Coop.exe": setup,
        "suite/coop/runtime-lock.json": hash_file(lock_path),
        **{"suite/" + name: current[name] for name in changed},
        **changed_extras,
    }
    for name, digest in expected.items():
        data = full.read(name)
        assert hashlib.sha256(data).hexdigest() == digest, name
        subset.writestr(name, data)
(evidence / "windows-repair-delta.json").write_text(json.dumps({
    "baseline_locked_files": len(previous),
    "changed_locked_files": changed,
    "changed_unlocked_files": extra,
    "delta_sha256": hash_file(delta),
    "delta_bytes": delta.stat().st_size,
    "verified_against_archive": expected,
}, indent=2) + "\n")
(evidence / "windows-zip.sha256").write_text(
    f"{hash_file(windows_zip)}  {windows_zip.name}\n")
