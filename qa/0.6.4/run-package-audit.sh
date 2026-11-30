#!/usr/bin/env bash
set -euo pipefail
qa=$(realpath "$(dirname "$0")")
repo=$(realpath "$qa/../..")
evidence="$qa/evidence"
scratch=''
marker='CoDCoop Linux package verification and setup run31'
finish() {
    status=$?
    if [[ "$scratch" == "$qa"/audit-extract-run31.* &&
          "$(cat "$scratch/.codcoop-qa-owned")" == "$marker" ]]; then
        rm -r -- "$scratch"
        test ! -e "$scratch" || status=1
    fi
    df -h /mnt/intern-1tb >"$evidence/audit-disk-after.txt"
    printf '%s\n' "$status" >"$evidence/package-content-audit.exit"
}
trap finish EXIT
while systemctl --user is-active --quiet codcoop-064-package31.service; do sleep 5; done
test "$(cat "$evidence/package-driver.exit")" = 0
for attempt in {1..18}; do
    if test -f "$evidence/integrated-package-result.json"; then break; fi
    systemctl --user is-active --quiet codcoop-064-package-receipt31.service
    sleep 5
done
jq -e '.candidate == 31 and .package_contents_verified' "$evidence/integrated-package-result.json" >/dev/null
df -h /mnt/intern-1tb >"$evidence/audit-disk-before.txt"
test "$(df --output=avail -BG /mnt/intern-1tb | tail -1 | tr -dc '0-9')" -ge 60
timeout 5 '/mnt/intern-1tb/Projekte - Vibe Coding/home-cleanup/cleanup.sh' --cod-status >"$evidence/audit-cleanup-before.txt" 2>&1 || true
scratch=$(mktemp -d "$qa/audit-extract-run31.XXXXXX")
printf '%s\n' "$marker" >"$scratch/.codcoop-qa-owned"
(cd "$scratch" && "$qa/installers/Install-CoD-Coop-Linux-x86_64.AppImage" --appimage-extract) >"$evidence/audit-extract.log" 2>&1
python3 -B "$qa/audit-package-contents.py" "$scratch/squashfs-root" >"$evidence/audit-content.log" 2>&1
image=$(cat "$repo/run/qa-release064-run2/evidence/linux-builder-image.txt")
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$qa:/work" -w /work "$image" \
    /opt/coop-gui/bin/python -B /work/audit-nested-content.py "/work/${scratch##*/}/squashfs-root" >"$evidence/audit-nested.log" 2>&1
jq -e '.findings == []' "$evidence/nested-package-content-audit.json" >/dev/null
