#!/usr/bin/env bash
set -euo pipefail
qa=$(cd -- "$(dirname -- "$0")" && pwd)
while systemctl --user is-active --quiet codcoop-064-launcher-rebuild31; do sleep 5; done
test "$(cat "$qa/.codcoop-qa-owned")" = 'CoDCoop mainline064 integrated candidate run31'
jq -e '.candidate == 31 and .passed and .temporary_removed' "$qa/evidence/launcher-rebuild/result.json" >/dev/null
test "$(cat "$qa/evidence/launcher-driver.exit")" = "0"
test -s "$qa/evidence/launcher-linux-build.json"
test -s "$qa/evidence/launcher-windows-build.json"
scratch=$(mktemp -d /tmp/codcoop-stage064-run31.XXXXXX)
printf '%s\n' 'CoDCoop stage launchers run31' > "$scratch/.codcoop-qa-owned"
export WINEPREFIX="$scratch/prefix" WINEDEBUG=-all WINEDLLOVERRIDES='mscoree=;mshtml='
cleanup() {
    wineserver -k 2>/dev/null || true
    timeout 15 wineserver -w 2>/dev/null || true
    if [[ "$scratch" == /tmp/codcoop-stage064-run31.* ]] &&
       [[ "$(cat "$scratch/.codcoop-qa-owned")" == 'CoDCoop stage launchers run31' ]]; then
        rm -r -- "$scratch"
    fi
}
trap cleanup EXIT
xvfb-run -a /bin/bash -ec '
    wineboot -u
    wine reg query "HKLM\Software"
    wineboot -s
    timeout 45 wineserver -w || wineserver -k
    test -s "$WINEPREFIX/system.reg"
    exec nice -n 15 python3 -B "$1/stage-suites.py"
' sh "$qa" > "$qa/evidence/stage-suites.log" 2>&1
