#!/usr/bin/env bash
set -euo pipefail
qa=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$qa/../.." && pwd)
test "$(cat "$qa/evidence/linux-lifecycle-run2.exit")" = 0
source=/mnt/daten/.codcoop-mainline064-guest-run2
exec 9>"$repo/run/qa-release064-run4/linux-game-fixture.lock"
flock -x 9
test "$(cat "$source/.codcoop-qa-owned")" = 'CoDCoop mainline064 guest run2'
cmp "$source/coop/runtime-lock.json" "$repo/run/qa-mainline064-run28/evidence/runtime-lock-linux.json"
scratch=$(mktemp -d /mnt/daten/.codcoop-display064-run31.XXXXXX)
wine_scratch=$(mktemp -d /tmp/codcoop-display064-run31.XXXXXX)
export WINEPREFIX="$wine_scratch/prefix" WINEDEBUG=-all LIBGL_ALWAYS_SOFTWARE=1
export WINEDLLOVERRIDES='ddraw=n,b;mscoree=;mshtml=' LP_NUM_THREADS=3 MESA_EXTENSION_MAX_YEAR=2003
export CODCOOP_QA=1 CODCOOP_QA_NO_STEAM=1 QT_QPA_PLATFORM=offscreen
game="$scratch/game"
run_evidence="$qa/evidence/${CODCOOP_DISPLAY_EVIDENCE:-installed-display}"
mkdir -p "$game" "$run_evidence"
printf '%s\n' 'CoDCoop display candidate 31' >"$game/.codcoop-qa-owned"
cleanup() {
    wineserver -k 2>/dev/null || true
    timeout 20 wineserver -w 2>/dev/null || true
    if [[ "$scratch" == /mnt/daten/.codcoop-display064-run31.* ]] &&
       [[ "$(cat "$game/.codcoop-qa-owned")" == 'CoDCoop display candidate 31' ]]; then
        rm -r -- "$scratch"
    fi
    [[ "$wine_scratch" == /tmp/codcoop-display064-run31.* ]] && rm -r -- "$wine_scratch"
}
trap 'code=$?; cleanup; printf "%s\n" "$code" >"$run_evidence/driver.exit"' EXIT
python3 -B - "$source" "$game" "$qa" <<'STAGE'
from hashlib import file_digest
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

source, game, qa = map(Path, sys.argv[1:])
evidence = qa / "evidence"
baseline = json.loads((source / "coop/runtime-lock.json").read_text())["files"]
lock_path = evidence / "runtime-lock-linux.json"
current = json.loads(lock_path.read_text())["files"]
changed = {name for name in baseline.keys() | current.keys() if baseline.get(name) != current.get(name)}
assert changed == {"coop/launcher/CoD-Coop-Launcher", "coop/launcher/_internal/base_library.zip",
                   "coop/launcher/launcher-build.json"}
package = json.loads((evidence / "integrated-package-result.json").read_text())
assert package["candidate"] == 31 and package["package_contents_verified"]
files = json.loads((source / "coop/install.json").read_text())["files"]
audio = {"mss32.dll"} | {path.relative_to(source).as_posix() for path in (source / "miles").iterdir() if path.is_file()}
for name in (files.keys() | audio | changed | {"coop/variants.json"}) - {"coop/install.json", "coop/runtime-lock.json"}:
    original = (qa / "suite-linux" if name in changed else source) / name
    assert original.is_file() and not original.is_symlink()
    target = game / name
    target.parent.mkdir(parents=True, exist_ok=True)
    if name in changed:
        with original.open("rb") as data:
            assert file_digest(data, "sha256").hexdigest() == current[name]
        shutil.copy2(original, target)
    else:
        os.link(original, target)
shutil.copy2(lock_path, game / "coop/runtime-lock.json")
launcher = game / "coop/launcher/CoD-Coop-Launcher"
with launcher.open("rb") as data:
    assert file_digest(data, "sha256").hexdigest() == package["runtime"]["linux"]["launcher_sha256"]
subprocess.run([str(launcher), "--internal-command", "suite", "seal", "--game", str(game),
                "--variant", "sp_improved"], cwd=game, check=True, timeout=360)
STAGE
cat >"$scratch/wine-log-runner" <<'RUNNER'
#!/usr/bin/env bash
WINEDEBUG=+loaddll exec wine "$@" +set logfile 2 +set com_maxfps 20
RUNNER
chmod 700 "$scratch/wine-log-runner"
cat >"$scratch/run-case" <<'PROBE'
#!/usr/bin/env bash
set -euo pipefail
if [[ -n "${CODCOOP_FOCUS_WM_ROOT:-}" ]]; then
    wm="$CODCOOP_FOCUS_WM_ROOT"
    HOME="$WINEPREFIX/../wm-home"
    export HOME
    mkdir -p "$HOME"
    env LD_LIBRARY_PATH="$wm/usr/lib" XDG_DATA_DIRS="$wm/usr/share:/usr/share" \
        "$wm/usr/bin/openbox" --sm-disable \
        --config-file "$wm/etc/xdg/openbox/rc.xml" >"$2/openbox.log" 2>&1 &
    wm_pid=$!
    trap 'kill "$wm_pid" 2>/dev/null || true; wait "$wm_pid" 2>/dev/null || true' EXIT
    for attempt in {1..30}; do
        if xprop -root _NET_SUPPORTING_WM_CHECK | grep -q 'window id'; then break; fi
        kill -0 "$wm_pid"
        sleep .2
    done
    xprop -root _NET_SUPPORTING_WM_CHECK >"$2/wm-proof.txt"
    grep -q 'window id' "$2/wm-proof.txt"
fi
wineboot -u >"$2/wineboot.log" 2>&1
if [[ -n "${wm_pid:-}" ]]; then kill -0 "$wm_pid"; fi
nice -n 15 python3 -B "$1" "$3" "$2" "$4" "${@:5}"
PROBE
chmod 700 "$scratch/run-case"
runs=('800x600' '800x600-restart' '1920x1080' '1920x1200' '2560x1440' '3440x1440' '3840x2160' '5120x1440')
if [[ "${CODCOOP_DISPLAY_FOCUS:-0}" == 1 ]]; then
    runs=('1920x1080')
    nice -n 15 i686-w64-mingw32-g++ "$qa/source/campaign_patches/qa_campaign_player.cpp" \
        -o "$scratch/qa-campaign-player.exe" -static -O2 -std=c++17 -mwindows
    nice -n 15 i686-w64-mingw32-g++ "$qa/focus-companion.cpp" \
        -o "$scratch/focus-companion.exe" -static -O2 -std=c++17 -mwindows
    export CODCOOP_DISPLAY_GAMEPLAY=1
elif [[ "${CODCOOP_DISPLAY_STARTUP_RECOVERY:-0}" == 1 ]]; then
    runs=('1920x1080')
    test ! -e "$game/sp_improved/uoconfig.cfg"
    cp --reflink=auto "$source/sp_improved/uoconfig.cfg" "$game/sp_improved/uoconfig.cfg"
elif [[ "${CODCOOP_DISPLAY_GAMEPLAY:-0}" == 1 ]]; then
    runs=('3440x1440' '3840x2160' '5120x1440')
fi
for run in "${runs[@]}"; do
    mode="${run%-restart}"
    evidence="$run_evidence/$run"
    mkdir "$evidence"
    extra=()
    if [[ "$run" == *-restart ]]; then extra+=(restart); fi
    xvfb-run -a -s "-screen 0 ${mode}x24 -nolisten tcp" \
        "$scratch/run-case" "$qa/probe-installed-display.py" "$evidence" "$game" "$mode" "${extra[@]}"
    wineserver -k 2>/dev/null || true
    timeout 20 wineserver -w 2>/dev/null || true
done
jq -se --argjson expected "${#runs[@]}" 'length == $expected and all(.[]; .ok and .normal_exit)' "$run_evidence"/*/result.json
