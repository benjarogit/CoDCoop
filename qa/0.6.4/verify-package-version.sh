#!/usr/bin/env bash
set -euo pipefail
qa=$(realpath "$(dirname "$0")")
repo=$(realpath "$qa/../..")
evidence="$qa/evidence"
while systemctl --user is-active --quiet codcoop-064-content-audit31-retry.service; do sleep 5; done
jq -e '.candidate == 31 and .package_contents_verified' "$evidence/integrated-package-result.json" >/dev/null
commit=$(jq -er .commit "$evidence/integrated-package-result.json")
test "$(git -C "$repo" rev-parse release/0.6.4-candidate31-build)" = "$commit"
image=$(cat "$repo/run/qa-release064-run2/evidence/linux-builder-image.txt")
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$qa:/work" -w /work "$image" /opt/coop-gui/bin/python -B \
   read-embedded-launcher-identity.py linux suite-linux/coop/launcher/CoD-Coop-Launcher evidence/version-linux.json
PYTHONPATH="$repo/run/windows-python-dev6/Lib/site-packages" /usr/bin/python3.12 -B \
   "$qa/read-embedded-launcher-identity.py" windows "$qa/suite-windows/coop/launcher/CoD-Coop-Launcher.exe" "$evidence/version-windows.json"
git -C "$repo" show "$commit:docs/release-0.6.4.md" | awk 'NR==1 && $0=="# CoDCoop 0.6.4"{found=1} END{exit !found}'
git -C "$repo" show "$commit:CHANGELOG.md" | awk '/^## 0\.6\.4 /{found=1} END{exit !found}'
jq -n --arg commit "$commit" --slurpfile linux "$evidence/version-linux.json" --slurpfile windows "$evidence/version-windows.json" \
    '{version:"0.6.4",candidate_commit:$commit,platforms:{linux:$linux[0],windows:$windows[0]},scope:"Embedded launcher identity, exact package runtime locks, and release documentation at the candidate commit"}' \
    >"$evidence/version-consistency.json"
