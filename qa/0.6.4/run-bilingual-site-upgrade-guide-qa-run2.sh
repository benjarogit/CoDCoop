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
    printf '%s\n' "$status" >"$evidence/website-upgrade-guide-exact-run2.exit"
}
trap cleanup EXIT
commit=$(jq -er .commit "$evidence/upgrade-guide-source-commit-run2.json")
git -C "$root" archive "$commit" -- tools/build-project-site.py tools/codcoop-icon.png site docs README.md README.de.md CHANGELOG.md | tar -xf - -C "$scratch"
python3 -B "$scratch/tools/build-project-site.py" "$scratch/CoDCoop" >"$evidence/site-build-upgrade-guide-run2.log" 2>&1
node "$qa/check-website-upgrade-guide.cjs" "$scratch/CoDCoop" "$commit" "$evidence/site-browser-upgrade-guide-exact-run2.json" >"$evidence/site-browser-upgrade-guide-run2.log" 2>&1
jq -e '.ok or ((.issues | length) == 0 and (.locales | length) == 2)' "$evidence/site-browser-upgrade-guide-exact-run2.json" >/dev/null
