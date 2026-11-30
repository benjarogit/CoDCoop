#!/usr/bin/env bash
set -euo pipefail
qa=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$qa/../.." && pwd)
source="$qa/source"
evidence="$qa/evidence"
runtime="$qa/../qa-mainline064-run22/runtime"
test "$(cat "$qa/.codcoop-qa-owned")" = 'CoDCoop mainline064 integrated candidate run31'
scratch=''
cleanup() {
    status=$?
    if [[ "$scratch" == "$qa"/linux-extract-run31.* ]] &&
       [[ "$(cat "$scratch/.codcoop-qa-owned")" == 'CoDCoop AppImage extraction run31' ]]; then
        rm -r -- "$scratch"
    fi
    df -h /mnt/intern-1tb /mnt/daten > "$evidence/disk-after.txt"
    printf '%s\n' "$status" > "$evidence/package-driver.exit"
}
trap cleanup EXIT
df -h /mnt/intern-1tb /mnt/daten > "$evidence/disk-before.txt"
test "$(df --output=avail -BG /mnt/intern-1tb | tail -1 | tr -dc '0-9')" -ge 60
commit=$(jq -r .commit "$evidence/source-commit.json")
test "$(git -C "$repo" rev-parse release/0.6.4-candidate31-build)" = "$commit"
while systemctl --user is-active --quiet codcoop-064-stage31.service; do sleep 4; done
jq -e --arg commit "$commit" '.candidate == 31 and .commit == $commit and (.platforms | length) == 2' "$evidence/stage-verification.json" >/dev/null
mkdir -p "$qa/installers"
nice -n 15 python3 -B "$source/tools/build-installer.py" --from-staged-suite \
    --game-source "$qa/suite-windows" --runtime-source "$runtime" \
    --output "$qa/installers/Install-CoD-Coop.exe" >"$evidence/windows-setup-build.log" 2>&1
nice -n 15 python3 -B "$source/tools/package-windows.py" --suite "$qa/suite-windows" \
    --installer "$qa/installers/Install-CoD-Coop.exe" --output "$qa/installers/Install-CoD-Coop-Windows-x86_64.zip" \
    >"$evidence/package-windows.log" 2>&1
image=$(cat "$repo/run/qa-release064-run2/evidence/linux-builder-image.txt")
docker run --rm --network none --user "$(id -u):$(id -g)" \
    -e XDG_CACHE_HOME=/work/container-cache -e PYINSTALLER_CONFIG_DIR=/work/container-cache/pyinstaller \
    -e QT_QPA_PLATFORM=offscreen -e LANG=C.UTF-8 \
    -e COOP_GUI_PYTHON=/opt/coop-gui/bin/python -e COOP_APPIMAGE_PROCESSORS=2 \
    -e COOP_APPIMAGE_RUNTIME=/builder/runtime-x86_64 \
    -e COOP_APPIMAGE_LINK_SUITE=1 -e COOP_SUITE_SOURCE=/work/suite-linux \
    -e COOP_APPIMAGE_OUTPUT=/work/installers/Install-CoD-Coop-Linux-x86_64.AppImage \
    -v "$qa:/work" -v "$repo/run/portable-builder:/builder:ro" -w /work/source "$image" /bin/sh -ec '
       export PATH="/builder:$PATH"
       nice -n 15 /bin/sh tools/package-appimage.sh
       /opt/coop-gui/bin/python tools/check-linux-abi.py build/CoDCoop-Setup.AppDir --output /work/evidence/linux-setup-abi.json
    ' >"$evidence/package-linux.log" 2>&1
(
    cd "$qa/installers"
    sha256sum Install-CoD-Coop.exe Install-CoD-Coop-Linux-x86_64.AppImage Install-CoD-Coop-Windows-x86_64.zip CoDUO-YAP-633d5517-source.zip >SHA256SUMS
    sha256sum -c SHA256SUMS
) >"$evidence/package-checksums.log"
scratch=$(mktemp -d "$qa/linux-extract-run31.XXXXXX")
printf '%s\n' 'CoDCoop AppImage extraction run31' > "$scratch/.codcoop-qa-owned"
(cd "$scratch" && "$qa/installers/Install-CoD-Coop-Linux-x86_64.AppImage" --appimage-extract) >"$evidence/linux-extract.log" 2>&1
nice -n 15 python3 -B "$qa/check-packages.py" "$scratch" >"$evidence/package-verification.log" 2>&1
timeout 5 '/mnt/intern-1tb/Projekte - Vibe Coding/home-cleanup/cleanup.sh' --cod-status > "$evidence/cleanup-status-after.txt" 2>&1 || true
