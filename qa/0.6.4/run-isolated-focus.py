"""Run the packaged Wine focus test in a private, pinned Openbox environment."""
from hashlib import file_digest
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

qa = Path(__file__).resolve().parent
evidence = qa / "evidence"
notes = qa.with_name("qa-mainline064-run22") / "evidence/isolated-wm-provenance.json"
inputs = json.loads(notes.read_bytes())
assert {entry["name"] for entry in inputs} == {"openbox", "startup-notification"}
assert all(shutil.disk_usage(path).free >= (60 << 30) for path in (qa, Path("/mnt/daten")))
with TemporaryDirectory(prefix="codcoop-focus-wm-run31.") as directory:
    scratch = Path(directory)
    wm = scratch / "root"
    wm.mkdir()
    for entry in inputs:
        url = urlsplit(entry["url"])
        assert url.scheme == "https" and url.hostname == "cdn77.cachyos.org"
        package = scratch / Path(url.path).name
        subprocess.run(["curl", "--fail", "--silent", "--show-error", "--location", "--max-time", "45",
                        entry["url"], "--output", str(package)], check=True)
        with package.open("rb") as stream:
            assert file_digest(stream, "sha256").hexdigest() == entry["sha256"], package.name
        subprocess.run(["bsdtar", "-xf", str(package), "-C", str(wm), "usr", *(
            ["etc/xdg"] if entry["name"] == "openbox" else [])], check=True, timeout=45)
    env = dict(os.environ, CODCOOP_DISPLAY_FOCUS="1", CODCOOP_DISPLAY_EVIDENCE="installed-focus",
               CODCOOP_FOCUS_WM_ROOT=str(wm))
    with (evidence / "focus-driver.log").open("wb") as log:
        subprocess.run(["/bin/bash", str(qa / "check-installed-focus.sh")],
                       env=env, stdout=log, stderr=subprocess.STDOUT, check=True, timeout=950)
    proof_dir = evidence / "installed-focus/1920x1080"
    game = json.loads((proof_dir / "result.json").read_text())
    focus = json.loads((proof_dir / "focus-result.json").read_text())
    assert game["ok"] and game["normal_exit"] and focus["ok"] and focus["alt_tab_roundtrip_verified"]
assert not scratch.exists()
(evidence / "isolated-focus-runtime.json").write_text(json.dumps(
    {"candidate": 31, "graph": game["graph"], "inputs": inputs, "focus": focus,
     "scope": "Private Xvfb/Openbox desktop, native game camera samples and injected relative pointer/Alt+Tab events",
     "temporary_removed": True}, indent=2) + "\n")
