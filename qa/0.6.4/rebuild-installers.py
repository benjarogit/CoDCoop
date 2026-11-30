"""Rebuild both candidate installers and compare final artifacts independently."""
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
original = qa / "installers"
runtime = qa.with_name("qa-mainline064-run22") / "runtime"
portable = repo / "run/portable-builder"
image = (repo / "run/qa-release064-run2/evidence/linux-builder-image.txt").read_text().strip()


def sha256(path):
    with path.open("rb") as data:
        return file_digest(data, "sha256").hexdigest()


def run(command, name):
    with (evidence / f"rebuild-{name}.log").open("w") as log:
        subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, check=True, timeout=600)


def compare_tree(before, after):
    def contents(tree):
        return {
            path.relative_to(tree).as_posix(): (
                ("link", os.readlink(path)) if path.is_symlink()
                else ("file", sha256(path), path.stat().st_mode & 0o777)
            )
            for path in tree.rglob("*") if path.is_symlink() or path.is_file()
        }

    left, right = contents(before), contents(after)
    return [name for name in sorted(left.keys() | right.keys()) if left.get(name) != right.get(name)]


assert (qa / ".codcoop-qa-owned").read_text().strip() == "CoDCoop mainline064 integrated candidate run31"
assert (evidence / "package-driver.exit").read_text().strip() == "0"
assert shutil.disk_usage(qa).free >= 60 * (2**30)
snapshot = json.loads((evidence / "source-files.json").read_bytes())
source_identity = json.loads((evidence / "source-commit.json").read_bytes())
expected = {name: digest for digest, name in
            (line.split() for line in (original / "SHA256SUMS").read_text().splitlines())}
report = {"candidate": 31, "commit": source_identity["commit"], "platforms": {}}
with TemporaryDirectory(prefix="installer-rebuild-run31.", dir=qa) as directory:
    sandbox = Path(directory)
    source = sandbox / "source"
    targets = sandbox / "installers"
    targets.mkdir()
    for name, digest in snapshot.items():
        path = qa / "source" / name
        assert sha256(path) == digest, name
        target = source / name
        target.parent.mkdir(parents=True, exist_ok=True)
        os.link(path, target)

    exe = "Install-CoD-Coop.exe"
    windows_zip = "Install-CoD-Coop-Windows-x86_64.zip"
    run(["python3", "-B", str(source / "tools/build-installer.py"), "--from-staged-suite",
         "--game-source", str(qa / "suite-windows"), "--runtime-source", str(runtime),
         "--output", str(targets / exe)], "windows-setup")
    run(["python3", "-B", str(source / "tools/package-windows.py"), "--suite", str(qa / "suite-windows"),
         "--installer", str(targets / exe), "--output", str(targets / windows_zip)], "windows-zip")

    shutil.copytree(qa / "suite-linux", sandbox / "suite-linux", copy_function=os.link)
    appimage = "Install-CoD-Coop-Linux-x86_64.AppImage"
    run(["docker", "run", "--rm", "--network", "none", "--user", f"{os.getuid()}:{os.getgid()}",
         "-e", "XDG_CACHE_HOME=/work/container-cache", "-e", "PYINSTALLER_CONFIG_DIR=/work/container-cache/pyinstaller",
         "-e", "QT_QPA_PLATFORM=offscreen", "-e", "LANG=C.UTF-8", "-e", "COOP_GUI_PYTHON=/opt/coop-gui/bin/python",
         "-e", "COOP_APPIMAGE_PROCESSORS=2", "-e", "COOP_APPIMAGE_RUNTIME=/builder/runtime-x86_64",
         "-e", "COOP_APPIMAGE_LINK_SUITE=1", "-e", "COOP_SUITE_SOURCE=/work/suite-linux",
         "-e", f"COOP_APPIMAGE_OUTPUT=/work/installers/{appimage}",
         "-v", f"{sandbox}:/work", "-v", f"{portable}:/builder:ro", "-w", "/work/source", image,
         "/bin/sh", "-ec", 'export PATH="/builder:$PATH"; nice -n 15 /bin/sh tools/package-appimage.sh'],
        "linux-appimage")

    for platform, names in (("windows", (exe, windows_zip)), ("linux", (appimage,))):
        result = report["platforms"].setdefault(platform, {"artifacts": {}})
        for name in names:
            assert sha256(original / name) == expected[name]
            actual = sha256(targets / name)
            result["artifacts"][name] = {
                "sha256": expected[name], "repeat_sha256": actual, "byte_identical": actual == expected[name],
            }
    if not report["platforms"]["linux"]["artifacts"][appimage]["byte_identical"]:
        appdir = Path("build/CoDCoop-Setup.AppDir")
        report["platforms"]["linux"]["changed_appdir_paths"] = compare_tree(qa / "source" / appdir, source / appdir)

report["temporary_removed"] = not sandbox.exists()
report["passed"] = report["temporary_removed"] and all(
    artifact["byte_identical"] for platform in report["platforms"].values()
    for artifact in platform["artifacts"].values())
(evidence / "installer-rebuild.json").write_text(json.dumps(report, indent=2) + "\n")
raise SystemExit(not report["passed"])
