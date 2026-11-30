#!/usr/bin/env bash
set -euo pipefail
qa=$(cd -- "$(dirname -- "$0")" && pwd)
game=/mnt/daten/.codcoop-mainline064-uninstall-run31-retry
base=/mnt/daten/.codcoop-release064-source-run4
scratch="$1"
report="$qa/evidence/linux-lifecycle-run2"
mkdir "$report"
test "$(cat "$scratch/.codcoop-qa-owned")" = 'CoDCoop candidate 31 lifecycle extraction'
setup="$scratch/squashfs-root"
test "$(cat "$base/.codcoop-qa-owned")" = 'CoDCoop release064 source run4'
test -s "$qa/evidence/package-content.json"
cmp "$qa/source/tools/install-linux.py" "$setup/usr/bin/CoDCoop-Setup/_internal/install-linux.py"
test -s "$qa/evidence/package-checksums.log"
cmp "$qa/evidence/runtime-lock-linux.json" "$setup/usr/bin/CoDCoop-Setup/suite/coop/runtime-lock.json"
mkdir "$game"
printf '%s\n' 'CoDCoop mainline064 uninstall run31' > "$game/.codcoop-qa-owned"
cleanup() {
    if [[ "$game" == /mnt/daten/.codcoop-mainline064-uninstall-run31-retry ]] &&
        [[ "$(cat "$game/.codcoop-qa-owned")" == 'CoDCoop mainline064 uninstall run31' ]]; then
        rm -r -- "$game"
    fi
}
trap 'status=$?; cleanup; printf "%s\n" "$status" >"$report/linux-uninstall-driver.exit"' EXIT

export XDG_CONFIG_HOME="$scratch/config" XDG_CACHE_HOME="$scratch/cache" XDG_DATA_HOME="$scratch/data" QT_QPA_PLATFORM=offscreen
mkdir -p "$XDG_CONFIG_HOME" "$XDG_CACHE_HOME" "$XDG_DATA_HOME"
nice -n 15 python3 - "$base" "$game" "$setup" "$report" <<'PY'
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

base, game, setup, evidence = map(Path, sys.argv[1:])
audio_source = Path("/mnt/daten/.codcoop-mainline064-guest-run2")
assert (audio_source / ".codcoop-qa-owned").read_text().strip() == "CoDCoop mainline064 guest run2"
for name in ("mss32.dll", *(str(p.relative_to(audio_source)) for p in (audio_source/"miles").iterdir() if p.is_file())):
    source = audio_source / name
    assert source.is_file() and not source.is_symlink(), source
    destination = game / name
    destination.parent.mkdir(parents=True, exist_ok=True)
    assert not destination.exists(), destination
    shutil.copy2(source, destination)
suite = setup / 'usr/bin/CoDCoop-Setup/suite'
snapshot = {}
for source in sorted(base.rglob('*')):
    if not source.is_file() or source.name == '.codcoop-qa-owned':
        continue
    relative = source.relative_to(base)
    destination = game / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    packaged = suite / relative
    if source.name.startswith('localized_') or packaged.exists() or source.suffix != '.pk3':
        shutil.copy2(source, destination)
        with source.open('rb') as stream:
            snapshot[relative.as_posix()] = hashlib.file_digest(stream, 'sha256').hexdigest()
    else:
        os.link(source, destination)
        snapshot[relative.as_posix()] = {'shared_inode': source.stat().st_ino}
(evidence / 'linux-uninstall-baseline.json').write_text(json.dumps(snapshot, indent=2) + '\n')
PY


repo=$(cd -- "$qa/../.." && pwd)
suite="$setup/usr/bin/CoDCoop-Setup/suite"
export PYTHONDONTWRITEBYTECODE=1
setup_cli() {
    nice -n 15 "$setup/AppRun" --backend --game "$game" "$@"
}
config="$game/Main/config.cfg"
save="$game/sp_improved/save/autosave/qa-uninstall.svg"
mkdir -p "$(dirname -- "$save")"
printf '%s\n' 'seta name "QA player before install"' > "$config"
printf '%s\n' 'synthetic test save before install' > "$save"
setup_cli --yes --language en >"$report/linux-uninstall-package-install.log" 2>&1
launcher="$game/coop/launcher/CoD-Coop-Launcher"
test -x "$launcher"
yap=$(jq -r '.files["plugins/yap/DDRAW.dll"]' "$qa/evidence/runtime-lock-linux.json")
printf '%s  %s\n' "$yap" "$game/plugins/yap/DDRAW.dll" | sha256sum -c > "$report/linux-uninstall-installed-yap.log"
test -s "$XDG_DATA_HOME/applications/codcoop.desktop"
printf '%s\n' 'seta name "QA player after install"' > "$config"
printf '%s\n' 'synthetic test save after install' > "$save"
sha256sum "$config" "$save" > "$report/linux-uninstall-personal.sha256"
setup_cli --repair --yes --language en >"$report/linux-uninstall-package-update.log" 2>&1
launcher_sha=$(jq -er .executable_sha256 "$qa/evidence/launcher-linux-build.json")
printf '%s  %s\n' "$launcher_sha" "$launcher" | sha256sum -c >"$report/linux-verified-launcher.log"
cmp "$game/coop/runtime-lock.json" "$qa/evidence/runtime-lock-linux.json"
"$launcher" --internal-command suite check --game "$game" --quick >"$report/linux-uninstall-package-suite.json"
# Exercise the ordinary installed launcher with a saved custom fullscreen
# profile. The runner sets log and frame limits only.
video="$report/linux-installed-fullscreen"
mkdir "$video"
export WINEPREFIX="$scratch/prefix" WINEDEBUG=-all LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=2 MESA_EXTENSION_MAX_YEAR=2003
export WINEDLLOVERRIDES='ddraw=n,b;mscoree=;mshtml=' CODCOOP_QA=1 CODCOOP_QA_NO_STEAM=1
export CODCOOP_QA_DISPLAY_MODE=fullscreen CODCOOP_QA_RUNNER="$scratch/wine-log-runner"
cat >"$CODCOOP_QA_RUNNER" <<'SH'
#!/bin/sh
WINEDEBUG=+loaddll exec wine "$@" +set logfile 2 +set com_maxfps 20
SH
chmod 700 "$CODCOOP_QA_RUNNER"
video_rc=0
xvfb-run -a -s '-screen 0 1920x1080x24 -nolisten tcp' /bin/bash -ec '
    wineboot -u
    exec nice -n 15 python3 -B "$@"
' sh "$qa/probe-installed-fullscreen.py" "$game" "$video" 1920x1080 >"$video/driver.log" 2>&1 || video_rc=$?
wineserver -k 2>/dev/null || true
timeout 20 wineserver -w 2>/dev/null || true
printf '%s\n' "$video_rc" >"$video/exit.txt"
sha256sum "$launcher" "$game/coop/install.json" >"$report/linux-uninstall-preview-before.sha256"
setup_cli --uninstall --dry-run >"$report/linux-uninstall-package-dry.log" 2>&1
test -x "$launcher"
sha256sum -c "$report/linux-uninstall-preview-before.sha256"
setup_cli --uninstall >"$report/linux-uninstall-package-remove.log" 2>&1
sha256sum --check "$report/linux-uninstall-personal.sha256"
test ! -e "$launcher"
test ! -e "$XDG_DATA_HOME/applications/codcoop.desktop"
test ! -e "$XDG_DATA_HOME/icons/hicolor/256x256/apps/codcoop.png"
nice -n 15 python3 - "$game" "$report" <<'PY'
import hashlib
import json
import sys
from pathlib import Path
game, evidence = map(Path, sys.argv[1:])
def read(name):
    return json.loads((evidence / name).read_text())
suite = read('linux-uninstall-package-suite.json')
assert suite['ok'] and set(suite['variants']) == {'cod1', 'uo', 'sp_improved', 'united_fronts'}
lock = json.loads((evidence.parent/'runtime-lock-linux.json').read_text())['files']
assert suite.get('errors', []) == []
baseline = read('linux-uninstall-baseline.json')
for name, expected in baseline.items():
    path = game / name
    if isinstance(expected, str):
        with path.open('rb') as file:
            assert hashlib.file_digest(file, 'sha256').hexdigest() == expected, name
    else:
        assert path.stat().st_ino == expected['shared_inode'], name
journals = [json.loads(path.read_text()) for path in (game / 'coop/backups').glob('*/journal.json')]
assert len(journals) == 2 and all(row['state'] == 'uninstalled' for row in journals)
managed = {}
for row in sorted(journals, key=lambda item: item['started_ns']):
    for name, digest in row['before_sha256'].items():
        managed.setdefault(name, digest)
for name, digest in managed.items():
    path = game / name
    if digest is None:
        assert not path.exists(), name
    else:
        with path.open('rb') as file:
            assert hashlib.file_digest(file, 'sha256').hexdigest() == digest, name
result = {'ok': True, 'original_files_verified': len(baseline), 'personal_files_verified': 2,
          'managed_files_verified_after_uninstall': len(managed),
          'completed_transactions_uninstalled': len(journals), 'managed_menu_and_icon_removed': True,
          'backend': 'extracted exact candidate 31 CoDCoop 0.6.4 AppImage',
          'checked_launcher_variant_count': len(suite['variants']), 'staged_lock_file_count': len(lock)}
(evidence / 'linux-uninstall-package-result.json').write_text(json.dumps(result, indent=2) + '\n')
PY
test "$video_rc" = 0
jq -e '.ok and .requested_mode_in_renderer and .saved_config_retained and .normal_exit' "$video/result.json" >/dev/null
