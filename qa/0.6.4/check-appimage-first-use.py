"""Install the exact AppImage through its German Qt GUI on a private display."""
from hashlib import file_digest
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
from tempfile import TemporaryDirectory
import time

qa = Path(__file__).resolve().parent
evidence = qa / "evidence"
case = evidence / "linux-appimage-gui-first-use"
package = json.loads((evidence / "integrated-package-result.json").read_text())
artifact = "Install-CoD-Coop-Linux-x86_64.AppImage"
appimage = qa / "installers" / artifact
base = Path("/mnt/daten/.codcoop-release064-source-run4")
audio = Path("/mnt/daten/.codcoop-mainline064-guest-run2")


def sha256(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def run(*command, timeout=15):
    return subprocess.check_output(command, text=True, stderr=subprocess.DEVNULL, timeout=timeout).strip()


def window(title):
    try:
        return run("xdotool", "search", "--onlyvisible", "--name", title).splitlines()[0]
    except (subprocess.CalledProcessError, IndexError):
        return None


def wait(predicate, seconds, label):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        value = predicate()
        if value:
            return value
        time.sleep(.8)
    raise TimeoutError(label)


def capture(window_id, phase):
    picture = case / f"{phase}.png"
    subprocess.run(["import", "-window", window_id, str(picture)], check=True, timeout=20)
    body = run("tesseract", str(picture), "stdout", "-l", "deu", "--psm", "11", timeout=20)
    (case / f"{phase}.txt").write_text(body + "\n")
    return picture, body


def click(window_id, x, y):
    run("xdotool", "mousemove", "--window", window_id, str(x), str(y), "click", "1")


def interact(setup, game):
    assert re.fullmatch(r":\d+", os.environ["DISPLAY"])
    assert Path(os.environ["XAUTHORITY"]).is_file()
    log_path = case / "setup.log"
    launcher_pid = None
    try:
        with log_path.open("wb") as log:
            app = subprocess.Popen([str(setup / "AppRun"), "--ui-language", "de"], stdout=log, stderr=log)
            try:
                setup_window = wait(lambda: window("^CoDCoop installieren$"), 40, "initial window")
                geometry = run("xdotool", "getwindowgeometry", "--shell", setup_window)
                width = int(re.search(r"(?m)^WIDTH=(\d+)$", geometry)[1])
                height = int(re.search(r"(?m)^HEIGHT=(\d+)$", geometry)[1])
                assert (width, height) == (1318, 704), geometry
                run("xdotool", "windowfocus", setup_window)
                click(setup_window, 570, 340)
                run("xdotool", "key", "ctrl+a")
                run("xdotool", "type", "--clearmodifiers", "--", str(game))
                time.sleep(.4)
                _, folder = capture(setup_window, "folder-de")
                assert "Spieldateien gefunden" in folder
                click(setup_window, 1205, 632)
                time.sleep(.5)
                _, settings = capture(setup_window, "settings-de")
                assert "Spiel einrichten" in settings
                click(setup_window, 1205, 632)
                done = game / "coop/install.json"
                wait(done.is_file, 840, "installed receipt")
                complete = None
                for _ in range(25):
                    picture, body = capture(setup_window, "install-complete-de")
                    if "Fertig" in body and "CoDCoop öffnen" in body:
                        complete = picture
                        break
                    time.sleep(1)
                assert complete, body
                click(setup_window, 1205, 632)
                launcher = wait(lambda: window("^Call of Duty Coop$"), 30, "launcher opened by setup")
                launcher_pid = int(run("xdotool", "getwindowpid", launcher))
                real_launcher = (game / "coop/launcher/CoD-Coop-Launcher").resolve()
                assert Path(f"/proc/{launcher_pid}/exe").resolve() == real_launcher
                assert sha256(real_launcher) == package["runtime"]["linux"]["launcher_sha256"]
                shot, text = capture(launcher, "installed-launcher-de")
                assert "6822d3fc" in text and "0.6.4" in text
                app.wait(timeout=15)
                assert app.returncode == 0
            finally:
                if app.poll() is None:
                    app.terminate()
                    app.wait(timeout=15)
        (case / "gui-result.json").write_text(json.dumps({
            "setup_window": [width, height], "clicked_install": True,
            "setup_completion_shown": True, "opened_exact_launcher": True,
            "launcher_screenshot_sha256": sha256(shot),
        }, indent=2) + "\n")
    finally:
        if launcher_pid is not None:
            proc = Path(f"/proc/{launcher_pid}/exe")
            launcher = (game / "coop/launcher/CoD-Coop-Launcher").resolve()
            if proc.exists() and proc.resolve() == launcher:
                os.kill(launcher_pid, signal.SIGTERM)
                wait(lambda: not proc.is_symlink(), 15, "isolated launcher cleanup")


def main():
    assert (evidence / "linux-lifecycle-run2.exit").read_text().strip() == "0"
    assert package["candidate"] == 31 and sha256(appimage) == package["artifacts"][artifact]["sha256"]
    assert all(shutil.disk_usage(path).free >= 60 * (2 ** 30) for path in (qa, base))
    assert (base / ".codcoop-qa-owned").read_text().strip() == "CoDCoop release064 source run4"
    assert (audio / ".codcoop-qa-owned").read_text().strip() == "CoDCoop mainline064 guest run2"
    case.mkdir()
    with TemporaryDirectory(dir=qa, prefix="linux-first-use-extract-run31.") as workspace, \
         TemporaryDirectory(dir="/mnt/daten", prefix=".codcoop-first-use-run31.") as installation:
        root, game = Path(workspace), Path(installation)
        with (case / "extract.log").open("wb") as log:
            subprocess.run([str(appimage), "--appimage-extract"], cwd=root, stdout=log, stderr=log,
                           check=True, timeout=250)
        setup = root / "squashfs-root"
        suite = setup / "usr/bin/CoDCoop-Setup/suite"
        assert (suite / "coop/runtime-lock.json").read_bytes() == (evidence / "runtime-lock-linux.json").read_bytes()
        for file in sorted(base.rglob("*")):
            if not file.is_file() or file.name == ".codcoop-qa-owned":
                continue
            assert not file.is_symlink()
            relative = file.relative_to(base)
            target = game / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            changed = file.suffix != ".pk3" or file.name.startswith("localized_") or (suite / relative).exists()
            (shutil.copy2 if changed else os.link)(file, target)
        for relative in ("mss32.dll", *(p.relative_to(audio).as_posix() for p in (audio / "miles").iterdir() if p.is_file())):
            target = game / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists():
                shutil.copy2(audio / relative, target)
        config = game / "Main/config.cfg"
        saved = game / "sp_improved/save/autosave/first-use-qa.svg"
        saved.parent.mkdir(parents=True, exist_ok=True)
        config.write_text('seta name "FirstUseQA"\n')
        saved.write_text("synthetic fixture save\n")
        personal = {path: sha256(path) for path in (config, saved)}
        env = {name: value for name, value in os.environ.items()
               if name not in {"DISPLAY", "WAYLAND_DISPLAY", "XAUTHORITY", "QT_SCREEN_SCALE_FACTORS"}}
        home = root / "home"
        home.mkdir()
        env.update(HOME=str(home), XDG_CACHE_HOME=str(home / "cache"), XDG_CONFIG_HOME=str(home / "config"),
                   XDG_DATA_HOME=str(home / "data"), QT_QPA_PLATFORM="xcb", QT_SCALE_FACTOR="2")
        with (case / "interaction.log").open("wb") as log:
            subprocess.run(["xvfb-run", "-a", "-s", "-screen 0 1366x768x24 -nolisten tcp",
                            sys.executable, "-B", __file__, "interact", str(setup), str(game)],
                           env=env, stdout=log, stderr=log, check=True, timeout=1010)
        assert all(sha256(path) == checksum for path, checksum in personal.items())
        menu = home / "data/applications/codcoop.desktop"
        assert menu.is_file() and str(game) in menu.read_text()
    assert not root.exists() and not game.exists()
    result = json.loads((case / "gui-result.json").read_text())
    result.update(candidate=31, commit=package["commit"], artifact_sha256=package["artifacts"][artifact]["sha256"],
                  display=[1366, 768], qt_scale=2, language="de", personal_test_files=2,
                  shortcut_written=True, temporary_removed=True, passed=True)
    (case / "result.json").write_text(json.dumps(result, indent=2) + "\n")


if len(sys.argv) == 4 and sys.argv[1] == "interact":
    interact(Path(sys.argv[2]), Path(sys.argv[3]))
else:
    main()
