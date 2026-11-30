import base64
import fcntl
import hashlib
import json
import os
from pathlib import Path
import select
import shlex
import shutil
import subprocess
import sys
import time

root = Path(__file__).resolve().parent
repo = root.parents[1]
evidence = root / 'evidence/late-join-mixed'
evidence.mkdir(exist_ok=True, parents=True)
sys.path[:0] = [str(root / 'source/tools'), '/mnt/intern-1tb/.cod-work/winvm']
from qa_switch import Supervisor, verify_game_stops
from winclient import ps
from winrm.exceptions import WinRMTransportError

fixture = Path(os.environ['CODCOOP_QA_MIXED_LINUX'])
temporary = Path('/mnt/daten/.codcoop-mainline064-late-join-run31')
target = r'C:\CoopQA\release064-run4\mixed-guest-run31'
task_name = 'CoDCoop-LateJoin064-guest31'
marker = 'CoDCoop candidate 31 mixed guest'
report = {'package_run': 31, 'host': 'Linux/Wine', 'guest': 'Windows 11 QEMU',
          'transport': 'QEMU user-mode NAT to host through 10.0.2.2:28998', 'ok': False}
package = json.loads((root / "evidence/integrated-package-result.json").read_bytes())
assert package["candidate"] == 31 and package["package_contents_verified"]
report["installer_sha256"] = {
    name:digest for name,digest in package["artifacts"].items()
    if name.endswith((".zip",".AppImage")) and name.startswith("Install-")
}
assert len(report["installer_sha256"]) == 2


def remote(script):
    prefix = rf"""
$ErrorActionPreference='Stop'
$qa='{target}'
$game=Join-Path $qa 'game'
if((Get-Content -LiteralPath "$qa\.codcoop-qa-owned") -ne '{marker}'){{throw 'Unowned QA path'}}
"""
    status, out, error = ps(prefix + script)
    if status:
        raise RuntimeError(out + error)
    return out

def save_report():
    (evidence / 'mixed-package-late-join.json').write_text(json.dumps(report, indent=2) + '\n')

def read_json(path):
    try:
        return json.loads(path.read_bytes().decode('utf-8-sig'))
    except (OSError, ValueError):
        return None

def read_with_retry(command):
    for attempt in range(4):
        try:
            return remote(command)
        except WinRMTransportError as error:
            if error.code not in (500, 502, 503, 504) or attempt == 3:
                raise
            time.sleep(0.8 * (attempt + 1))


def guest_sample():
    output = read_with_retry(r"""
function Read-Shared($file) {
    if(!(Test-Path -LiteralPath $file)){return}
    try {
        $stream=[IO.File]::Open($file,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite)
        $reader=New-Object IO.StreamReader($stream)
        try { $reader.ReadToEnd() } finally { $reader.Dispose() }
    } catch [IO.IOException] { return }
}
$result=[ordered]@{}
foreach($name in 'events.jsonl','driver-error.log','worker-exit.txt','stderr.log') {
    $path=Join-Path $qa ('mainline-candidate31-guest-'+$name)
    $value=Read-Shared $path
    if($null -ne $value){$result[$name]=[string]$value}
}
$state=Join-Path $game 'coop\runtime-state.json'
$value=Read-Shared $state
if($null -ne $value){$result['state']=[string]$value}
ConvertTo-Json -InputObject $result -Compress
""")
    snapshot = json.loads(output)
    for name, content in snapshot.items():
        if name != 'state' and content:
            (evidence / ('mainline-candidate31-guest-' + name)).write_text(content)
    try:
        return json.loads(snapshot.get('state') or '{}')
    except ValueError:
        return {}

def guest_events():
    path = evidence / 'mainline-candidate31-guest-events.jsonl'
    if not path.is_file():
        return []
    events = []
    for line in path.read_text().splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and 'phase' in event:
            events.append(event)
    return events

def wait_for(stage, condition, timeout=180):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        host_state = read_json(fixture / 'coop/runtime-state.json') or {}
        guest_state = guest_sample() if guest_started else {}
        if condition(host_state, guest_state):
            return host_state, guest_state
        if (evidence / 'mainline-candidate31-guest-worker-exit.txt').exists():
            raise RuntimeError('Windows worker stopped during ' + stage)
        if host and host.process.poll() is not None:
            raise RuntimeError('Linux worker stopped during ' + stage)
        time.sleep(4)
    raise TimeoutError(stage)

def ready(host, guest_state, variant, mission):
    return (
        host.get('variant') == guest_state.get('variant') == variant
        and host.get('map') == guest_state.get('map') == mission
        and host.get('role') == 'host' and host.get('live_players', 0) == 2
        and guest_state.get('role') == 'joiner' and guest_state.get('joined') is True
        and host.get('render_ready') is guest_state.get('render_ready') is True
    )

def guest_control(action, **details):
    data = json.dumps({'action': action, **details}, separators=(',', ':'))
    remote(rf"""
[IO.File]::WriteAllText("$qa\mainline-candidate31-guest-control.tmp", '{data}')
Move-Item "$qa\mainline-candidate31-guest-control.tmp" "$qa\mainline-candidate31-guest-control.json" -Force
""")

driver = (root / 'mainline-candidate31-guest.ps1').read_bytes()
driver_hash = hashlib.sha256(driver).hexdigest()

def driver_hash_is_current():
    result = remote(r"""
$path=Join-Path $qa 'mainline-candidate31-guest.ps1'
if(Test-Path -LiteralPath $path){(Get-FileHash -LiteralPath $path).Hash}
""")
    return result.strip().lower() == driver_hash

if sys.argv[1:] == ['--stage-driver']:
    if not driver_hash_is_current():
        for offset in range(0, len(driver), 750):
            chunk = base64.b64encode(driver[offset:offset + 750]).decode()
            mode = 'Create' if not offset else 'Append'
            remote(rf"""
$bytes=[Convert]::FromBase64String('{chunk}')
$stream=[IO.File]::Open("$qa\mainline-candidate31-guest.ps1.stage",[IO.FileMode]::{mode})
try{{$stream.Write($bytes,0,$bytes.Length)}}finally{{$stream.Dispose()}}
""")
        output = remote(rf"""
$path=Join-Path $qa 'mainline-candidate31-guest.ps1.stage'
if((Get-FileHash -LiteralPath $path).Hash -ine '{driver_hash}'){{throw 'Driver hash mismatch'}}
$tokens=$null
$errors=$null
$null=[Management.Automation.Language.Parser]::ParseFile($path,[ref]$tokens,[ref]$errors)
if($errors.Count){{throw ($errors | Out-String)}}
Move-Item -LiteralPath $path -Destination "$qa\mainline-candidate31-guest.ps1" -Force
[ordered]@{{sha256='{driver_hash}';parserErrors=$errors.Count}} | ConvertTo-Json -Compress
""")
    else:
        output = remote(rf"""
$path=Join-Path $qa 'mainline-candidate31-guest.ps1'
if((Get-FileHash -LiteralPath $path).Hash -ine '{driver_hash}'){{throw 'Driver hash mismatch'}}
$tokens=$null
$errors=$null
$null=[Management.Automation.Language.Parser]::ParseFile($path,[ref]$tokens,[ref]$errors)
if($errors.Count){{throw ($errors | Out-String)}}
[ordered]@{{sha256='{driver_hash}';parserErrors=$errors.Count;reused=$true}} | ConvertTo-Json -Compress
""")
    (evidence / 'mainline-candidate31-guest-driver-stage.json').write_text(output)
    print(output.strip())
    assert driver_hash_is_current()
    sys.exit(0)

fixture_lock = (root.parent/'qa-release064-run4/linux-game-fixture.lock').open('a')
fcntl.flock(fixture_lock, fcntl.LOCK_EX)
assert (fixture / '.codcoop-qa-owned').read_text().strip() == 'CoDCoop candidate 31 mixed Linux'
assert not (fixture / 'coop/session.lock').exists()
assert not temporary.exists()
q = root / 'evidence'
prepared = read_json(q/'mixed-fixtures-reverse/ready.json')
assert prepared['commit'] == package['commit']
assert prepared['windows']['launcherSha256'] == package['runtime']['windows']['launcher_sha256']
assert prepared['linux_launcher_sha256'] == package['runtime']['linux']['launcher_sha256']
windows = prepared['windows']['suite']
linux = prepared['linux']
assert windows['ok'] and linux['ok'] and set(windows['variants']) == {'cod1','uo','sp_improved','united_fronts'}
assert windows['variants'] == linux['variants']
report['launcher_graph'] = read_json(q / 'launcher-linux-build.json')['source_graph_sha256']
expected = read_json(q / 'runtime-lock-windows.json')['files']['codcoop_core.dll']
assert hashlib.sha256((fixture / 'codcoop_core.dll').read_bytes()).hexdigest() == expected
assert remote(r'(Get-FileHash -LiteralPath "$game\codcoop_core.dll").Hash').strip().lower() == expected
report['installed_core_sha256'] = expected
expected_yap = read_json(q / 'runtime-lock-windows.json')['files']['plugins/yap/DDRAW.dll']
local_yap = hashlib.sha256((fixture/'plugins/yap/DDRAW.dll').read_bytes()).hexdigest()
remote_yap = remote(r'(Get-FileHash -LiteralPath "$game\plugins\yap\DDRAW.dll").Hash').strip().lower()
assert local_yap == remote_yap == expected_yap
report['installed_yap_sha256'] = expected_yap
temporary.mkdir()
temporary_marker = 'CoDCoop isolated reverse package run31'
(temporary / '.codcoop-qa-owned').write_text(temporary_marker + '\n')
display = host = None
guest_started = task_registered = False
env = os.environ.copy()
env.update(WINEPREFIX=str(temporary / 'prefix'), WINEDEBUG='-all', CODCOOP_QA='1',
           CODCOOP_QA_NO_STEAM='1', CODCOOP_QA_PROFILE='1', LIBGL_ALWAYS_SOFTWARE='1',
           WINEDLLOVERRIDES='ddraw=n,b;mscoree=;mshtml=', MESA_EXTENSION_MAX_YEAR='2003',
           LP_NUM_THREADS='3')
try:
    with (evidence / 'mixed-xvfb.log').open('wb') as log:
        read_fd, write_fd = os.pipe()
        display = subprocess.Popen(['Xvfb', '-displayfd', str(write_fd), '-screen', '0', '1024x768x24',
                                    '-nolisten', 'tcp'], pass_fds=(write_fd,), stdout=log, stderr=log)
        os.close(write_fd)
        try:
            if not select.select([read_fd], [], [], 10)[0]:
                raise TimeoutError('Xvfb display allocation')
            env['DISPLAY'] = ':' + os.read(read_fd, 64).decode().strip()
        finally:
            os.close(read_fd)
    with (evidence / 'mixed-wineboot.log').open('ab') as log:
        subprocess.run(['nice', '-n', '10', 'wineboot', '--init'], env=env, stdout=log,
                       stderr=subprocess.STDOUT, check=True, timeout=200)
    runner = temporary / 'wine-runner.sh'
    runner.write_text('''#!/bin/sh
exec nice -n 10 wine "$@" +set r_fullscreen 0 +set r_mode -1 +set r_customwidth 640 +set r_customheight 480 +set r_mode_auto 0 +set logfile 2 +set com_introplayed 1 +set com_maxfps 30
''')
    runner.chmod(0o700)
    assert driver_hash_is_current(), 'Stage the reviewed Windows test driver first'
    with (evidence / 'mainline-candidate31-guest-stage.log').open('w') as log:
        log.write(remote(rf"""
if(Get-Process -Name CoDUOSP,CoDSP,Install-CoD-Coop -ErrorAction SilentlyContinue){{throw 'Game or setup already in use'}}
if(Test-Path -LiteralPath "$game\coop\session.lock"){{throw 'Existing game session lock'}}
if(Get-ChildItem -LiteralPath $qa -Filter 'mainline-candidate31-guest-*' -File){{throw 'Previous Windows QA output exists'}}
foreach($name in 'opengl32.dll','libgallium_wgl.dll','dxil.dll','spirv_to_dxil.dll'){{
    if(!(Test-Path -LiteralPath (Join-Path $game $name))){{throw "Missing QA renderer DLL: $name"}}
}}
$a=New-ScheduledTaskAction -Execute 'powershell.exe' -Argument ('-NoProfile -ExecutionPolicy RemoteSigned -File "'+$qa+'\mainline-candidate31-guest.ps1"')
$p=New-ScheduledTaskPrincipal -UserId "$env:COMPUTERNAME\coop" -LogonType Interactive -RunLevel Highest
Register-ScheduledTask -TaskName '{task_name}' -Action $a -Principal $p | Out-Null
"""))
    task_registered = True
    command = [str(fixture / 'coop/launcher/CoD-Coop-Launcher'), '--internal-command', 'session',
               '--game', str(fixture), '--variant', 'united_fronts', '--hosting', '--map', 'kuban1',
               '--port', '28998', '--windowed', '--runner', shlex.quote(str(runner))]
    started_ns = time.time_ns()
    host = Supervisor(fixture, command, env, evidence / 'linux-host.log')

    def host_ready(state, _guest):
        if not host.game_pids():
            return False
        try:
            updated_ns = (fixture / 'coop/runtime-state.json').stat().st_mtime_ns
        except FileNotFoundError:
            return False
        return (updated_ns >= started_ns and state.get('map') == 'kuban1' and
                state.get('variant') == 'united_fronts' and state.get('role') == 'host' and
                state.get('render_ready') is True)

    before, _ = wait_for('United Fronts host renders', host_ready)
    host_pid = host.game_pids()[-1]
    report['host_before_join'] = before
    save_report()
    print('Linux host ready in United Fronts kuban1; starting Windows in SP Improved', flush=True)
    requested = time.monotonic()
    remote(f"Start-ScheduledTask -TaskName '{task_name}'")
    guest_started = True
    after = wait_for('both players in United Fronts kuban1',
                     lambda h, g: ready(h, g, 'united_fronts', 'kuban1'), timeout=240)
    events = guest_events()
    redirects = [e for e in events if e.get('phase') == 'matching_host_chapter']
    starts = [e for e in events if e.get('phase') == 'running']
    assert len(redirects) == 1 and redirects[0]['variant'] == 'united_fronts', redirects
    assert [e['variant'] for e in starts] == ['sp_improved', 'united_fronts'], starts
    assert len({e['pid'] for e in starts}) == 2 and host.game_pids() == [host_pid]
    report['seconds_to_party_ready'] = round(time.monotonic() - requested, 1)
    report['redirect'] = redirects[0]
    report['host_pids'] = [host_pid]
    report['guest_pids'] = [e['pid'] for e in starts]
    report['guest_launch_variants'] = [e['variant'] for e in starts]
    report['runtime'] = after
    report['automatic_late_join'] = True
    save_report()
    print('Windows reopened United Fronts and joined the unchanged Linux game process', flush=True)
except Exception as error:
    report['error'] = str(error)
    raise
finally:
    errors = []
    if guest_started:
        try:
            finished = evidence / 'mainline-candidate31-guest-worker-exit.txt'
            if not finished.exists():
                guest_control('stop')
            for _ in range(22):
                guest_sample()
                if finished.exists():
                    if int(finished.read_text().strip()) != 0:
                        raise RuntimeError('Windows worker exited with nonzero status')
                    break
                time.sleep(3)
            else:
                raise RuntimeError('Windows worker shutdown was not verified')
        except Exception as error:
            errors.append(str(error))
    if task_registered:
        try:
            remote(f"""
$task=Get-ScheduledTask -TaskName '{task_name}'
if($task.State -eq 'Running'){{throw 'QA task still running'}}
Unregister-ScheduledTask -TaskName '{task_name}' -Confirm:$false
'done'
""")
        except Exception as error:
            errors.append(str(error))
    if host:
        try:
            host.stop()
            host.process.stdin.close()
            host.process.stdout.close()
        except Exception as error:
            errors.append(str(error))
    subprocess.run(['wineserver', '-k'], env=env, timeout=10, check=False)
    if display:
        display.terminate()
        display.wait(timeout=10)
    if (temporary/'.codcoop-qa-owned').read_text().strip() == temporary_marker:
        shutil.rmtree(temporary)
        report['temporary_removed'] = not temporary.exists()
    if report.get('automatic_late_join') and not errors:
        try:
            report['host_exit'] = verify_game_stops(report['host_pids'], host.events)
            report['guest_exit'] = verify_game_stops(report['guest_pids'], guest_events())
            report['ok'] = True
        except ValueError as error:
            errors.append(str(error))
    if errors:
        report['cleanup_errors'] = errors
    save_report()

if not report['ok']:
    raise SystemExit('Current package late join did not pass')
