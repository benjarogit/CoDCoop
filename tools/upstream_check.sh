#!/bin/sh
# Review upstream history. The fetches update only named remote-tracking refs.
# Apply selected patches separately and record the decision in the release handoff.
#   tools/upstream_check.sh          CoDCoop fork and related upstreams
#   tools/upstream_check.sh --log    also show CoDCoop commit descriptions
# REMOTE and BRANCH override the CoDCoop source for a focused comparison.
set -eu

REVIEW_RELATED=1
TRACKING=upstream
if [ -n "${REMOTE:-}${BRANCH:-}" ]; then
    REVIEW_RELATED=0
    TRACKING=upstream-focused
fi
REMOTE=${REMOTE:-https://github.com/TheTiranix/CoDCoop}
BRANCH=${BRANCH:-master}
HERE=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$HERE"

UPSTREAM="$TRACKING/$BRANCH"
git fetch --quiet --no-tags "$REMOTE" "+refs/heads/$BRANCH:refs/remotes/$UPSTREAM"
base=$(git merge-base HEAD "$UPSTREAM") || {
    printf 'No common ancestor between HEAD and %s\n' "$UPSTREAM" >&2
    exit 2
}
echo "HEAD            $(git rev-parse --short HEAD) $(git rev-parse --abbrev-ref HEAD)"
echo "$UPSTREAM $(git rev-parse --short "$UPSTREAM")"
echo "Basis           $(git rev-parse --short=12 "$base")"
echo "nur upstream    $(git rev-list --count "HEAD..$UPSTREAM")"
echo "nur hier        $(git rev-list --count "$UPSTREAM..HEAD")"
echo

if [ -z "$(git rev-list "HEAD..$UPSTREAM")" ]; then
    echo "Keine neuen Upstream-Commits."
else
    git log --format='%h %ad %s' --date=short "HEAD..$UPSTREAM"
    echo
    stats=$(git diff --stat "HEAD...$UPSTREAM")
    printf '%s\n' "$stats" | tail -25
fi

if [ "${1:-}" = "--log" ]; then
    echo
    for c in $(git rev-list "HEAD..$UPSTREAM"); do
        echo "== $(git log -1 --format='%h %s' "$c")"
        git log -1 --format='%b' "$c" | sed -n '1,12p'
        echo
    done
fi

related_history() {
    url=$1
    branch=$2
    ref=$3
    baseline=$4
    shift 4
    previous=$(git rev-parse --verify "$ref" 2>/dev/null || true)
    git fetch --quiet --no-tags "$url" "+refs/heads/$branch:$ref"
    printf '\n%s  %s\n' "$url" "$(git rev-parse --short "$ref")"
    if [ -n "$baseline" ]; then
        if ! git merge-base --is-ancestor "$baseline" "$ref"; then
            printf 'Pinned commit %s is absent from the history of %s\n' "$baseline" "$ref" >&2
            return 2
        fi
        printf 'Commits since the currently pinned integration (%s)\n' "$baseline"
        commits=$(git log --format='%h %ad %s' --date=short "$baseline..$ref" -- "$@")
        printf '%s\n' "${commits:-No new commits in the reviewed paths.}"
    elif [ -n "$previous" ] && [ "$previous" != "$(git rev-parse "$ref")" ]; then
        printf 'Commits since the previous fetch (%s)\n' "$previous"
        git log --format='%h %ad %s' --date=short "$previous..$ref"
    else
        git log -12 --format='%h %ad %s' --date=short "$ref"
    fi
}

if [ "$REVIEW_RELATED" -eq 1 ]; then
    related_history https://github.com/opencoduo/coduomp.git master refs/remotes/opencoduo/master ""
    # Keep the review anchored to the version actually used by our package.
    related_history https://github.com/Clippy95/CoDUO-YAP.git master refs/remotes/coduo-yap/master cfb01070cea05ab7055684fa340070731026252b
    # Read the QA pin from the integration that enforces it.
    chaos_pin=$(sed -n "s/^COOP_ANYTHING_REVISION = '\([0-9a-f]\{40\}\)'$/\1/p" tools/qa_coop.py)
    if [ -z "$chaos_pin" ]; then
        echo "Could not read Co-op Anything revision from tools/qa_coop.py." >&2
        exit 2
    fi
    related_history https://github.com/cranebeaker/coop-anything.git main refs/remotes/coop-anything/main "$chaos_pin" \
        tools/chaos .agents/skills/coop-qa .agents/skills/coop-sync-testing \
        .agents/skills/coop-switch playbook/automated-qa.md playbook/network-chaos-testing.md
fi
