"""Exercise the packaged setup's folder-to-settings navigation in private Xvfb."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

qa = Path(__file__).resolve().parent
root = Path(sys.argv[1]).resolve()
evidence = qa / "evidence/linux-setup-wheel"
evidence.mkdir()
package = json.loads((qa/"evidence/package-content.json").read_bytes())
assert package["candidate"] == 31 and package["archive_runtime_inventories_exact"]
exe = root/"usr/bin/CoDCoop-Setup/CoDCoop-Setup"
setup_sha256 = sha256(exe.read_bytes()).hexdigest()
assert setup_sha256 == sha256((qa/"source/build/CoDCoop-Setup.AppDir/usr/bin/CoDCoop-Setup/CoDCoop-Setup").read_bytes()).hexdigest()
assert (exe.parent/"suite/coop/runtime-lock.json").read_bytes() == (qa/"evidence/runtime-lock-linux.json").read_bytes()
appimage_sha256 = next(sha for sha, name in (line.split() for line in (qa/"installers/SHA256SUMS").read_text().splitlines())
                      if name.endswith(".AppImage"))

driver = r'''
set -eu
"$1" --ui-language "$2" &
pid=$!
trap 'kill "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true' EXIT
window=''
for attempt in $(seq 1 80); do
  window=$(xdotool search --onlyvisible --name '^CoDCoop (Setup|installieren)$' 2>/dev/null | head -1)
  [ -z "$window" ] || break
  kill -0 "$pid"
  sleep .25
done
test -n "$window"
xdotool windowfocus "$window"
xdotool getwindowgeometry "$window"
xdotool mousemove --window "$window" 570 340 click 1 key ctrl+a
xdotool type --clearmodifiers -- "$3"
sleep .35
import -window "$window" "$4/folder-$2.png"
xdotool mousemove --window "$window" 1205 632 click 1
sleep .45
import -window "$window" "$4/settings-$2.png"
xdotool mousemove --window "$window" 1190 480 click --repeat 7 5
sleep .35
import -window "$window" "$4/settings-scrolled-$2.png"
xdotool mousemove --window "$window" 1250 223 click --repeat 29 1
sleep .35
import -window "$window" "$4/settings-returned-$2.png"
xdotool mousemove --window "$window" 118 632 click 1
sleep .4
import -window "$window" "$4/back-$2.png"
'''

def ocr(image, language):
    return subprocess.check_output(["tesseract",str(image),"stdout","-l",language,"--psm","11"],
                                   stderr=subprocess.DEVNULL, text=True, timeout=9)

report = {"candidate": 31, "setup_program_sha256": setup_sha256,
          "appimage_sha256": appimage_sha256,
          "screen": [1366, 768], "qt_scale": 2, "scope": "Extracted candidate 31 AppImage setup in private Xvfb, wheel over unexpanded resolution selector, no install operation",
          "runs": {}}
with TemporaryDirectory(prefix="codcoop-scaled-wizard-run31.") as scratch:
    home = Path(scratch)
    game = home/"qa-game"
    (game/"Main").mkdir(parents=True)
    (game/"CoDSP.exe").touch()
    (game/"Main/pak0.pk3").touch()
    env = dict(os.environ, XDG_CONFIG_HOME=str(home/"config"), XDG_CACHE_HOME=str(home/"cache"),
               XDG_DATA_HOME=str(home/"data"), QT_QPA_PLATFORM="xcb", QT_SCALE_FACTOR="2")
    for key in ("DISPLAY","WAYLAND_DISPLAY","XAUTHORITY","QT_SCREEN_SCALE_FACTORS"):
        env.pop(key, None)
    for language, ocr_language, confirm, path_found, second_step, back in (
        ("en","eng","Install","game files found","Set up your game","Back"),
        ("de","deu","Installieren","Spieldateien gefunden","Spiel einrichten","Zurück"),
    ):
        run = subprocess.run(["xvfb-run","-a","-s","-screen 0 1366x768x24 -nolisten tcp",
                              "bash","-c",driver,"wizard",str(root/"AppRun"),language,str(game),str(evidence)],
                             env=env, timeout=50, capture_output=True, text=True)
        (evidence/f"{language}.log").write_text(run.stdout+run.stderr)
        run.check_returncode()
        for page in ("folder","settings","settings-scrolled","settings-returned","back"):
            screenshot = evidence/f"{page}-{language}.png"
            (evidence/f"{page}-{language}.txt").write_text(ocr(screenshot,ocr_language))
        text = lambda page: (evidence/f"{page}-{language}.txt").read_text()
        captures = {page: sha256((evidence/f"{page}-{language}.png").read_bytes()).hexdigest()
                    for page in ("folder","settings","settings-scrolled","settings-returned","back")}
        geometry = re.search(r"Geometry: (\d+)x(\d+)",run.stdout)
        assert geometry and int(geometry[1])<=1366 and int(geometry[2])<=768
        assert path_found in text("folder") and second_step in text("settings")
        assert second_step in text("settings-scrolled") and back in text("settings-scrolled")
        assert "1366x768" in text("settings") and "1366x768" in text("settings-returned")
        assert any(marker in text("settings-scrolled") for marker in ("Quality", "Qualität", "Fullscreen", "Vollbild"))
        assert path_found in text("back")
        report["runs"][language] = {"client_pixels": [int(geometry[1]),int(geometry[2])],
                                    "verified_continue_and_back": True,
                                    "resolution_unchanged_after_wheel": True,
                                    "scroll_changed_capture": captures["settings"] != captures["settings-scrolled"],
                                    "screenshots_sha256": captures}
    assert all(item["scroll_changed_capture"] for item in report["runs"].values())
    assert not (game/"coop").exists()
report["temporary_removed"] = not home.exists()
(evidence/"result.json").write_text(json.dumps(report,indent=2)+"\n")
