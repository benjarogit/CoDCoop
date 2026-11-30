#!/usr/bin/env bash
set -euo pipefail
qa=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$qa/../.." && pwd)
evidence="$qa/evidence"
test "$(cat "$qa/.codcoop-qa-owned")" = 'CoDCoop mainline064 integrated candidate run31'
while systemctl --user is-active --quiet codcoop-064-windows-hardware-recovery30.service; do sleep 5; done
timeout 5 '/mnt/intern-1tb/Projekte - Vibe Coding/home-cleanup/cleanup.sh' --cod-status >"$evidence/launcher-build-cleanup-before.txt" 2>&1 || true

test "$(df --output=avail -BG /mnt/intern-1tb | tail -1 | tr -dc '0-9')" -ge 60
jq -e '.tablet_moves_view_without_jump and .temporary_removed' "$repo/run/qa-mainline064-run26/evidence/windows-input-run10/measurements.json" >/dev/null
jq -e '.passed and .temporary_removed' "$repo/run/qa-mainline064-run24/evidence/installed-checkpoint-yap-run2/result.json" >/dev/null
image=$(cat "$repo/run/qa-release064-run2/evidence/linux-builder-image.txt")
docker image inspect "$image" >"$evidence/builder-image.json"
scratch=$(mktemp -d /tmp/codcoop-launcher-run31.XXXXXX)
printf '%s\n' 'CoDCoop candidate 31 launcher build' >"$scratch/.codcoop-qa-owned"
export WINEPREFIX="$scratch/prefix" WINEDEBUG=-all WINEDLLOVERRIDES='mscoree=;mshtml=' LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=2
cleanup() {
    status=$?
    wineserver -k 2>/dev/null || true
    timeout 20 wineserver -w 2>/dev/null || true
    if [[ "$scratch" == /tmp/codcoop-launcher-run31.* ]] &&
       [[ "$(cat "$scratch/.codcoop-qa-owned")" == 'CoDCoop candidate 31 launcher build' ]]; then
        rm -r -- "$scratch"
    fi
    df -h /mnt/intern-1tb >"$evidence/launcher-build-disk-after.txt"
    timeout 5 '/mnt/intern-1tb/Projekte - Vibe Coding/home-cleanup/cleanup.sh' --cod-status >"$evidence/launcher-build-cleanup-after.txt" 2>&1 || true
    printf '%s\n' "$status" >"$evidence/launcher-driver.exit"
}
trap cleanup EXIT
df -h /mnt/intern-1tb >"$evidence/launcher-build-disk-before.txt"
nice -n 12 docker run --rm --network none --user "$(id -u):$(id -g)"     -e PYINSTALLER_CONFIG_DIR=/work/container-cache/pyinstaller -e XDG_CACHE_HOME=/work/container-cache     -e QT_QPA_PLATFORM=offscreen -e LANG=C.UTF-8     -v "$qa:/work" -w /work/source "$image" /bin/sh -ec '
        /opt/coop-gui/bin/python tools/build-launcher.py --source-graph build/launcher-source-graph.json
        /opt/coop-gui/bin/python tools/check-linux-abi.py build/launcher/CoD-Coop-Launcher --output /work/evidence/linux-launcher-abi.json
    ' >"$evidence/build-linux-launcher.log" 2>&1
cd "$qa/source"
nice -n 12 xvfb-run -a wine "$repo/run/windows-python-dev6/python.exe" tools/build-launcher.py     --source-graph build/launcher-source-graph.json --output build/launcher-win >"$evidence/build-windows-launcher.log" 2>&1
cp build/launcher/CoD-Coop-Launcher/launcher-build.json "$evidence/launcher-linux-build.json"
cp build/launcher-win/CoD-Coop-Launcher/launcher-build.json "$evidence/launcher-windows-build.json"
