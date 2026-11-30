#!/usr/bin/env python3
"""Capture the bilingual launcher guide screenshots on a private Xvfb display.

The launcher is started without a game session. The script only uses the
launcher's own host/join/Tailscale views, so it does not need a running game.
Run it on Linux with Xvfb, xdotool and ImageMagick installed.
"""

import argparse
from datetime import date
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory

CAPTURE = r"""
set -eu
"$1" --game "$5" --language "$2" --settings-file "$3" &
launcher=$!
trap 'kill "$launcher" 2>/dev/null || true; wait "$launcher" 2>/dev/null || true' EXIT
for attempt in $(seq 1 60); do
    win=$(xdotool search --onlyvisible --name '^Call of Duty Coop$' 2>/dev/null | head -1)
    if test -n "$win"; then break; fi
    kill -0 "$launcher"
    sleep .3
done
test -n "$win"
sleep .7
import -window "$win" "$4/coop-launcher-host-$2.png"
xdotool mousemove --window "$win" 703 342 click 1 key Home Down Return
xdotool windowsize "$win" 740 710
sleep .7
import -window "$win" "$4/coop-launcher-tailscale-$2.png"
xdotool windowsize "$win" 740 650
xdotool mousemove --window "$win" 703 342 click 1 key Home Return
sleep .3
xdotool mousemove --window "$win" 703 245 click 1 key End Return
sleep .7
import -window "$win" "$4/coop-launcher-join-$2.png"
"""

ISOLATE = r"""
set -eu
ip link set lo up
ip address add 192.0.2.10/32 dev lo
ip route add default dev lo src 192.0.2.10
exec xvfb-run -a -s '-screen 0 1366x768x24 -nolisten tcp' bash -c "$@"
"""

ROLES = ("host", "join", "tailscale")


def require(command):
    if shutil.which(command) is None:
        raise SystemExit(f"required command not found: {command}")


def capture(language, launcher, game, settings, output):
    result = subprocess.run(
        [
            "unshare", "-Urn", "bash", "-c", ISOLATE, "launcher-isolation",
            CAPTURE, "launcher-guide", str(launcher), language, str(settings),
            str(output), str(game),
        ],
        capture_output=True, text=True, timeout=60,
    )
    (output / f"{language}.log").write_text(result.stdout + result.stderr, encoding="utf-8")
    result.check_returncode()


def validate(path, size):
    image = path.read_bytes()
    if image[:8] != b"\x89PNG\r\n\x1a\n" or image[12:16] != b"IHDR":
        raise SystemExit(f"not a PNG: {path}")
    if struct.unpack(">II", image[16:24]) != size:
        raise SystemExit(f"unexpected size for {path}: {struct.unpack('>II', image[16:24])}")
    return sha256(image).hexdigest()


def update_manifest(manifest_path, captures, build, suite, captured):
    if not manifest_path.is_file():
        raise SystemExit(f"manifest not found: {manifest_path}")
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    entries = [entry for entry in data.get("captures", [])
               if not (entry.get("screen", "").startswith("launcher-")
                       and entry.get("screen") in {"launcher-host", "launcher-join",
                                                   "launcher-tailscale"})]
    entries.extend(captures)
    data["captures"] = entries
    data["launcher_build"] = build
    data["suite_version"] = suite
    manifest_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                             encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--launcher", type=Path, required=True,
                        help="Frozen launcher executable")
    parser.add_argument("--game", type=Path, required=True,
                        help="Game folder passed to the launcher")
    parser.add_argument("--output", type=Path, required=True,
                        help="New directory for the captures")
    parser.add_argument("--launcher-build", required=True,
                        help="Launcher build id shown by the launcher")
    parser.add_argument("--suite-version", required=True,
                        help="Suite version shown by the launcher")
    parser.add_argument("--languages", default="en,de")
    parser.add_argument("--manifest", type=Path,
                        help="Optional docs/screenshots/manifest.json to update")
    options = parser.parse_args()

    if options.output.exists() and (not options.output.is_dir() or any(options.output.iterdir())):
        parser.error(f"output must be a new or empty directory: {options.output}")
    if not options.launcher.is_file():
        parser.error(f"launcher not found: {options.launcher}")
    if not (options.game / "Main").is_dir():
        parser.error(f"game folder has no Main directory: {options.game}")
    for command in ("unshare", "xvfb-run", "xdotool", "import"):
        require(command)

    languages = [item.strip() for item in options.languages.split(",") if item.strip()]
    if not languages or any(item not in ("en", "de") for item in languages):
        parser.error("--languages must contain en and/or de")

    options.output.mkdir(parents=True, exist_ok=True)
    captured = date.today().isoformat()
    report = {
        "launcher_sha256": sha256(options.launcher.read_bytes()).hexdigest(),
        "launcher_build": options.launcher_build,
        "suite_version": options.suite_version,
        "captured": captured,
        "captures": {},
    }
    manifest_entries = []
    with TemporaryDirectory(prefix="codcoop-guide-captures.") as directory:
        env = dict(os.environ, HOME=directory, XDG_CONFIG_HOME=directory + "/config",
                   XDG_CACHE_HOME=directory + "/cache", QT_QPA_PLATFORM="xcb",
                   QT_SCALE_FACTOR="1")
        for name in ("DISPLAY", "WAYLAND_DISPLAY", "XAUTHORITY", "QT_SCREEN_SCALE_FACTORS"):
            env.pop(name, None)
        for language in languages:
            settings = Path(directory) / f"{language}.ini"
            settings.write_text("[General]\nhost=192.0.2.10:28960\n", encoding="utf-8")
            previous = dict(os.environ)
            os.environ.clear()
            os.environ.update(env)
            try:
                capture(language, options.launcher, options.game, settings, options.output)
            finally:
                os.environ.clear()
                os.environ.update(previous)
            for role in ROLES:
                name = f"coop-launcher-{role}-{language}.png"
                size = (740, 710 if role == "tailscale" else 650)
                path = options.output / name
                report["captures"][name] = {"sha256": validate(path, size), "pixels": size}
                manifest_entries.append({
                    "file": name,
                    "screen": f"launcher-{role}",
                    "language": language,
                    "captured": captured,
                })

    report_path = options.output / "result.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if options.manifest:
        update_manifest(options.manifest, manifest_entries, options.launcher_build,
                        options.suite_version, captured)
    print(report_path)


if __name__ == "__main__":
    main()
