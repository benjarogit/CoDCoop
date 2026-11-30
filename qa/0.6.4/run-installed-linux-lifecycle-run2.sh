#!/usr/bin/env bash
set -euo pipefail
qa=$(cd -- "$(dirname -- "$0")" && pwd)
evidence="$qa/evidence"
scratch=''
finish() {
    status=$?
    if [[ "$scratch" == "$qa"/linux-lifecycle-extract-run31-retry.* ]] &&
       [[ "$(cat "$scratch/.codcoop-qa-owned")" == 'CoDCoop candidate 31 lifecycle extraction' ]]; then
        rm -r -- "$scratch"
    fi
    df -h /mnt/intern-1tb /mnt/daten > "$evidence/lifecycle-run2-disk-after.txt"
    printf '%s\n' "$status" > "$evidence/linux-lifecycle-run2.exit"
}
trap finish EXIT
test "$(cat "$qa/.codcoop-qa-owned")" = 'CoDCoop mainline064 integrated candidate run31'
while systemctl --user is-active --quiet codcoop-064-package31.service; do sleep 5; done
test "$(cat "$evidence/package-driver.exit")" = 0
jq -e '.candidate == 31 and .archive_runtime_inventories_exact' "$evidence/package-content.json" >/dev/null
df -h /mnt/intern-1tb /mnt/daten > "$evidence/lifecycle-run2-disk-before.txt"
for drive in /mnt/intern-1tb /mnt/daten; do
    test "$(df --output=avail -BG "$drive" | tail -1 | tr -dc '0-9')" -ge 60
done
timeout 5 '/mnt/intern-1tb/Projekte - Vibe Coding/home-cleanup/cleanup.sh' --cod-status > "$evidence/lifecycle-run2-cleanup-before.txt" 2>&1 || true
scratch=$(mktemp -d "$qa/linux-lifecycle-extract-run31-retry.XXXXXX")
printf '%s\n' 'CoDCoop candidate 31 lifecycle extraction' > "$scratch/.codcoop-qa-owned"
(cd "$scratch" && nice -n 15 "$qa/installers/Install-CoD-Coop-Linux-x86_64.AppImage" --appimage-extract) >"$evidence/linux-lifecycle-run2-extract.log" 2>&1
nice -n 15 /bin/bash "$qa/test-packaged-linux-uninstall-run2.sh" "$scratch" >"$evidence/linux-lifecycle-run2.log" 2>&1
jq -e '.ok and .completed_transactions_uninstalled == 2 and .managed_menu_and_icon_removed'     "$evidence/linux-lifecycle-run2/linux-uninstall-package-result.json" >/dev/null
test ! -e /mnt/daten/.codcoop-mainline064-uninstall-run31-retry
timeout 5 '/mnt/intern-1tb/Projekte - Vibe Coding/home-cleanup/cleanup.sh' --cod-status > "$evidence/lifecycle-run2-cleanup-after.txt" 2>&1 || true
