from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

qa = Path(__file__).resolve().parent
evidence = qa/"evidence"
assert (evidence/"package-driver.exit").read_text().strip() == "0"
assert (qa/".codcoop-qa-owned").read_text().strip() == "CoDCoop mainline064 integrated candidate run31"
appimage = qa/"installers/Install-CoD-Coop-Linux-x86_64.AppImage"
with TemporaryDirectory(dir=qa, prefix="linux-setup-wheel-run31.") as temp:
    root = Path(temp)
    (root/".codcoop-qa-owned").write_text("CoDCoop Linux package verification and setup run31\n")
    with (evidence/"linux-setup-wheel-extract.log").open("w") as log:
        subprocess.run([appimage, "--appimage-extract"], cwd=root, stdout=log, stderr=log,
                       check=True, timeout=180)
    subprocess.run([sys.executable, "-B", qa/"check-linux-setup-wheel.py", root/"squashfs-root"],
                   check=True, timeout=180)
assert not root.exists()
(evidence/"linux-setup-wheel-outer-cleanup.txt").write_text("temporary extraction removed\n")
