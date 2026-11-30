"""Exercise the staged launcher host control on a private X11 display."""
import csv
from hashlib import file_digest
from io import StringIO
import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import time

run = Path(__file__).resolve().parent
evidence = run / "evidence/frozen-tailscale-panel-run2"
evidence.mkdir()
game = run / "suite-linux"
launcher = game / "coop/launcher/CoD-Coop-Launcher"
build = json.loads((run / "evidence/launcher-linux-build.json").read_text())
with launcher.open("rb") as stream:
    assert file_digest(stream, "sha256").hexdigest() == build["executable_sha256"]


def command(*args):
    return subprocess.check_output(args, text=True, timeout=15)


def capture(window, path):
    command("magick", "import", "-window", window, str(path))
    return list(csv.DictReader(StringIO(command("tesseract", str(path), "stdout", "-l", "deu", "--psm", "11", "tsv")), delimiter="\t"))


def find(words, text):
    return next((entry for entry in words if entry["text"] == text), None)


with TemporaryDirectory(prefix="codcoop-frozen-tailscale.") as temp:
    home = Path(temp)
    env = dict(os.environ, XDG_CONFIG_HOME=str(home/"config"),
               XDG_CACHE_HOME=str(home/"cache"), QT_QPA_PLATFORM="xcb", QT_SCALE_FACTOR="2")
    env.pop("WAYLAND_DISPLAY", None)
    assert re.fullmatch(r":\d+", env["DISPLAY"])
    with (evidence/"launcher.log").open("w") as log:
        process = subprocess.Popen(
            [launcher, "--game", game, "--language", "de", "--settings-file", home/"launcher.ini"],
            env=env, stdout=log, stderr=log)
        try:
            for attempt in range(32):
                match = subprocess.run(["xdotool", "search", "--onlyvisible", "--name", "^Call of Duty Coop$"],
                                       check=False, capture_output=True, text=True, timeout=5)
                if match.returncode == 0 and match.stdout.strip():
                    window = match.stdout.strip().splitlines()[0]
                    break
                assert process.poll() is None, "Launcher exited before drawing its window"
                time.sleep(.25)
            else:
                raise TimeoutError("No launcher window found")
            geometry = command("xdotool", "getwindowgeometry", "--shell", window)
            width = int(re.search(r"(?m)^WIDTH=(\d+)$", geometry)[1])
            height = int(re.search(r"(?m)^HEIGHT=(\d+)$", geometry)[1])
            command("xdotool", "windowfocus", window)
            for attempt in range(6):
                words = capture(window, evidence/"before-selection.png")
                label = find(words, "Verbindungsweg")
                if label:
                    break
                command("xdotool", "mousemove", "--window", window, str(width-55), str(height//2), "click", "5")
                time.sleep(.25)
            else:
                raise AssertionError("Host connection selector did not appear")
            center = int(label["top"]) + int(label["height"])//2
            command("xdotool", "mousemove", "--window", window, str(width-100), str(center), "click", "1")
            command("xdotool", "key", "Home", "Down", "Return")
            time.sleep(.75)
            words = capture(window, evidence/"after-selection.png")
            located = [row["text"] for row in words if row["text"]]
            (evidence/"visible-text.txt").write_text(" ".join(located)+"\n")
            tail = " ".join(located).rpartition("Bereit")[0].rstrip()
            visible_action = tail.endswith(("Tailscale installieren", "Tailscale verbinden", "Gerät teilen"))
            assert visible_action, located
            footer = home/"start-control.png"
            command("magick", str(evidence/"after-selection.png"), "-gravity", "southeast",
                    "-crop", "450x170+0+0", "+repage", "-negate", str(footer))
            start_text = command("tesseract", str(footer), "stdout", "-l", "deu", "--psm", "6")
            assert "Kampagne starten" in start_text, start_text
            command("xdotool", "key", "Alt+F4")
            try:
                process.wait(timeout=2)
            except subprocess.TimeoutExpired:  # Xvfb may have no window manager.
                process.terminate()
                process.wait(timeout=5)
        finally:
            if process.poll() is None:
                process.terminate()
                process.wait(timeout=5)

(evidence/"result.json").write_text(json.dumps({
    "passed": True, "candidate": 31, "client_size": [width, height], "scale": 2, "locale": "de",
    "launcher_sha256": build["executable_sha256"], "launcher_graph": build["source_graph_sha256"],
    "tailscale_action_visible_after_selecting_method": visible_action, "start_action_visible": True,
    "temporary_removed": not home.exists(),
}, indent=2)+"\n")
