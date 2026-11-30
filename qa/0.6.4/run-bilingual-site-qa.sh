#!/usr/bin/env bash
set -euo pipefail
qa=$(realpath "$(dirname "$0")")
root=$(realpath "$qa/../..")
evidence="$qa/evidence"
scratch=$(mktemp -d "${TMPDIR:-/tmp}/codcoop-website-qa-run31.XXXXXX")
marker='CoDCoop candidate 31 local website preview'
printf '%s\n' "$marker" >"$scratch/.codcoop-qa-owned"
cleanup() {
    status=$?
    if [[ "$(cat "$scratch/.codcoop-qa-owned")" == "$marker" ]]; then
        rm -r -- "$scratch"
        test ! -e "$scratch" || status=1
    fi
    printf '%s\n' "$status" >"$evidence/website-guide.exit"
}
trap cleanup EXIT
commit=$(jq -er .commit "$evidence/source-commit.json")
git -C "$root" archive "$commit" -- tools/build-project-site.py tools/codcoop-icon.png site docs README.md README.de.md CHANGELOG.md | tar -xf - -C "$scratch"
overlays=(
    docs/screenshots/coop-launcher-{host,join,tailscale}-{en,de}.png
    docs/release-0.6.4.md
    CHANGELOG.md
)
for path in "${overlays[@]}"; do
    cp "$root/$path" "$scratch/$path"
done
(cd "$scratch" && sha256sum "${overlays[@]}") >"$evidence/site-overlays.sha256"
python3 -B "$scratch/tools/build-project-site.py" "$scratch/CoDCoop" >"$evidence/site-build.log" 2>&1
node "$qa/check-website.cjs" "$scratch/CoDCoop" "$commit" "$evidence/site-browser-guide-commit.json" >"$evidence/site-browser-test.log" 2>&1
jq -e '.ok or ((.issues | length) == 0 and (.locales | length) == 2)' "$evidence/site-browser-guide-commit.json" >/dev/null
