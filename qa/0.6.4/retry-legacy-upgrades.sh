#!/usr/bin/env bash
set -euo pipefail
qa=$(realpath "$(dirname "$0")")
e="$qa/evidence"
while systemctl --user is-active --quiet codcoop-064-windows-upgrade31.service ||
      systemctl --user is-active --quiet codcoop-064-nameplates31.service ||
      systemctl --user is-active --quiet codcoop-064-mixed-matrix31-retry.service; do sleep 8; done
df -h /mnt/intern-1tb /mnt/daten >"$e/upgrade-retry-disk-before.txt"
for drive in /mnt/intern-1tb /mnt/daten; do
    test "$(df --output=avail -BG "$drive" | tail -1 | tr -dc '0-9')" -ge 60
done
timeout 5 '/mnt/intern-1tb/Projekte - Vibe Coding/home-cleanup/cleanup.sh' --cod-status >"$e/upgrade-retry-cleanup-before.txt" 2>&1 || true

linux_status=0
windows_status=0
if test "$(cat "$e/linux-upgrade.exit")" != 0; then
    rg -q 'unrecognized arguments: --quick' "$e/linux-upgrade-driver.log"
    mkdir "$e/linux-upgrade-attempt1"
    mv -- "$e/linux-upgrade-063" "$e/linux-upgrade-driver.log" "$e/linux-upgrade.exit" "$e/linux-upgrade-attempt1/"
    python3 -B "$qa/test-linux-upgrade.py" >"$e/linux-upgrade-retry.log" 2>&1 || linux_status=$?
    printf '%s\n' "$linux_status" >"$e/linux-upgrade-retry.exit"
fi

if test "$(cat "$e/windows-upgrade.exit")" != 0; then
    if rg -qi 'unrecognized arguments: --quick' "$e/windows-upgrade-063/fixture-logs.log" &&
       rg -q '^Removed' "$e/windows-upgrade-063/cleanup.log"; then
        mkdir "$e/windows-upgrade-attempt1"
        mv -- "$e/windows-upgrade-063" "$e/windows-upgrade-driver.log" "$e/windows-upgrade.exit" "$e/windows-upgrade-attempt1/"
        /mnt/intern-1tb/.cod-work/winvm/venv/bin/python -B "$qa/test-windows-upgrade.py" >"$e/windows-upgrade-retry.log" 2>&1 || windows_status=$?
    else
        windows_status=1
    fi
    printf '%s\n' "$windows_status" >"$e/windows-upgrade-retry.exit"
fi
df -h /mnt/intern-1tb /mnt/daten >"$e/upgrade-retry-disk-after.txt"
timeout 5 '/mnt/intern-1tb/Projekte - Vibe Coding/home-cleanup/cleanup.sh' --cod-status >"$e/upgrade-retry-cleanup-after.txt" 2>&1 || true
test "$linux_status" = 0 && test "$windows_status" = 0
