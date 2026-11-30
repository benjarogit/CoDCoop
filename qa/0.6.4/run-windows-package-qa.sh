#!/usr/bin/env bash
set -euo pipefail
qa=$(cd -- "$(dirname -- "$0")" && pwd)
python=/mnt/intern-1tb/.cod-work/winvm/venv/bin/python
evidence="$qa/evidence"
server=''
finish() {
    status=$?
    if [[ -n "$server" ]]; then
        kill "$server" 2>/dev/null || true
        wait "$server" 2>/dev/null || true
    fi
    printf '%s\n' "$status" > "$evidence/windows-package-qa.exit"
}
trap finish EXIT
test "$(cat "$qa/.codcoop-qa-owned")" = 'CoDCoop mainline064 integrated candidate run31'
while systemctl --user is-active --quiet codcoop-064-package31.service; do sleep 5; done
while systemctl --user is-active --quiet codcoop-064-lifecycle31.service; do sleep 5; done
test "$(cat "$evidence/package-driver.exit")" = 0
test "$(cat "$evidence/linux-lifecycle-run2.exit")" = 0
jq -e '.candidate == 31 and .archive_runtime_inventories_exact' "$evidence/package-content.json" > /dev/null
nice -n 15 python3 -B "$qa/build-windows-delta.py"
python3 -B "$qa/serve-windows-delta.py" >"$evidence/windows-package-delta-http.log" 2>&1 &
server=$!
ready=0
for attempt in {1..30}; do
    kill -0 "$server"
    if curl --silent --fail --head http://127.0.0.1:48180/native-repair-delta.zip >/dev/null; then
        ready=1
        break
    fi
    sleep 1
done
test "$ready" = 1
"$python" -B "$qa/stage-windows-delta.py"
"$python" -B "$qa/run-windows-lifecycle.py"
jq -e '.ok and .temporaryRemoved' "$evidence/windows-installed-lifecycle.json" >/dev/null
