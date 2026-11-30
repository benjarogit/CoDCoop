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
package_evidence = root / 'evidence'
evidence = package_evidence / 'windows-host-late-join'
evidence.mkdir(exist_ok=True, parents=True)
sys.path[:0] = [str(root / 'source/tools'), '/mnt/intern-1tb/.cod-work/winvm']
from qa_switch import Supervisor, verify_game_stops
from qmp import run as qmp
from winclient import ps
from winrm.exceptions import WinRMTransportError

fixture = Path(os.environ['CODCOOP_QA_MIXED_LINUX'])
temporary = Path('/tmp/codcoop-mainline064-winhost-latejoin-run31')
target = r'C:\CoopQA\release064-run4\mixed-host-run31'
task_name = 'CoDCoop-LateJoin064-host31'
marker = 'CoDCoop candidate 31 mixed host'
report = {'host': 'Windows 11 QEMU', 'guest': 'Linux/Wine',
          'transport': 'QEMU loopback UDP forward', 'entry_map': 'grave', 'package_run': 31, 'ok': False}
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

def retryable_read_error(error):
    return isinstance(error, WinRMTransportError) and error.code in {500, 502, 503, 504}


def read_remote(script):
    for attempt in range(3):
        try:
            return remote(script)
        except WinRMTransportError as error:
            if not retryable_read_error(error):
                raise
            with (evidence / 'observer-transport-errors.jsonl').open('a') as stream:
                stream.write(json.dumps({'status': error.code, 'attempt': attempt + 1,
                                         'monotonic': time.monotonic()}) + '\n')
            if attempt == 2:
                raise
            time.sleep(attempt + 1)


def hmp(line):
    output = qmp('human-monitor-command', {'command-line': line})
    confirmation = output.get('return')
    if confirmation != '' and not (line.startswith('hostfwd_remove ') and
                                    isinstance(confirmation, str) and 'removed' in confirmation):
        raise RuntimeError(output)

def save_report():
    destination = evidence / 'mixed-package-late-join.json'
    temporary_report = destination.with_suffix('.tmp')
    temporary_report.write_text(json.dumps(report, indent=2) + '\n')
    temporary_report.replace(destination)

def read_json(path):
    try:
        return json.loads(path.read_bytes().decode('utf-8-sig'))
    except (OSError, ValueError):
        return None

def host_sample():
    output = read_remote(r"""
function Read-Shared($file) {
    if(!(Test-Path -LiteralPath $file)){return}
    try {
        $stream=[IO.File]::Open($file,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite)
        $reader=New-Object IO.StreamReader($stream)
        try { $reader.ReadToEnd() } finally { $reader.Dispose() }
    } catch [IO.IOException] { return }
}
$result=[ordered]@{}
foreach($name in 'events.jsonl','driver-error.log','worker-exit.txt') {
    $path=Join-Path $qa ('mainline-candidate31-host-'+$name)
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
            (evidence / ('mainline-candidate31-host-' + name)).write_text(content)
    try:
        return json.loads(snapshot.get('state') or '{}')
    except ValueError:
        return {}

def host_events():
    path = evidence / 'mainline-candidate31-host-events.jsonl'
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
        try:
            host_state = host_sample()
        except WinRMTransportError as error:
            if not retryable_read_error(error):
                raise
            if guest and guest.process.poll() is not None:
                raise RuntimeError('Linux worker stopped during ' + stage) from error
            continue
        guest_state = read_json(fixture / 'coop/runtime-state.json') or {}
        if condition(host_state, guest_state):
            return host_state, guest_state
        if (evidence / 'mainline-candidate31-host-worker-exit.txt').exists():
            raise RuntimeError('Windows worker stopped during ' + stage)
        if guest and guest.process.poll() is not None:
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

def host_control(action, **details):
    data = json.dumps({'action': action, **details}, separators=(',', ':'))
    remote(rf"""
[IO.File]::WriteAllText("$qa\mainline-candidate31-host-control.tmp", '{data}')
Move-Item "$qa\mainline-candidate31-host-control.tmp" "$qa\mainline-candidate31-host-control.json" -Force
""")

driver = (root / 'mainline-candidate31-host.ps1').read_bytes()
driver_hash = hashlib.sha256(driver).hexdigest()

def driver_hash_is_current():
    result = remote(r"""
$path=Join-Path $qa 'mainline-candidate31-host.ps1'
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
$stream=[IO.File]::Open("$qa\mainline-candidate31-host.ps1.stage",[IO.FileMode]::{mode})
try{{$stream.Write($bytes,0,$bytes.Length)}}finally{{$stream.Dispose()}}
""")
        output = remote(rf"""
$path=Join-Path $qa 'mainline-candidate31-host.ps1.stage'
if((Get-FileHash -LiteralPath $path).Hash -ine '{driver_hash}'){{throw 'Driver hash mismatch'}}
$tokens=$null
$errors=$null
$null=[Management.Automation.Language.Parser]::ParseFile($path,[ref]$tokens,[ref]$errors)
if($errors.Count){{throw ($errors | Out-String)}}
Move-Item -LiteralPath $path -Destination "$qa\mainline-candidate31-host.ps1" -Force
[ordered]@{{sha256='{driver_hash}';parserErrors=$errors.Count}} | ConvertTo-Json -Compress
""")
    else:
        output = remote(rf"""
$path=Join-Path $qa 'mainline-candidate31-host.ps1'
if((Get-FileHash -LiteralPath $path).Hash -ine '{driver_hash}'){{throw 'Driver hash mismatch'}}
$tokens=$null
$errors=$null
$null=[Management.Automation.Language.Parser]::ParseFile($path,[ref]$tokens,[ref]$errors)
if($errors.Count){{throw ($errors | Out-String)}}
[ordered]@{{sha256='{driver_hash}';parserErrors=$errors.Count;reused=$true}} | ConvertTo-Json -Compress
""")
    (evidence / 'mainline-candidate31-host-driver-stage.json').write_text(output)
    print(output.strip())
    assert driver_hash_is_current()
    sys.exit(0)

if sys.argv[1:]:
    raise SystemExit('Unknown argument')

fixture_lock = (root.parent/'qa-release064-run4/linux-game-fixture.lock').open('a')
fcntl.flock(fixture_lock, fcntl.LOCK_EX)
assert (fixture / '.codcoop-qa-owned').read_text().strip() == 'CoDCoop candidate 31 mixed Linux'
graph = read_json(package_evidence / 'launcher-linux-build.json')['source_graph_sha256']
prepared = read_json(package_evidence/'mixed-fixtures/ready.json')
assert prepared['commit'] == package['commit']
assert prepared['windows']['launcherSha256'] == package['runtime']['windows']['launcher_sha256']
assert prepared['linux_launcher_sha256'] == package['runtime']['linux']['launcher_sha256']
linux_install = prepared['linux']
windows_install = prepared['windows']['suite']
assert all(install['suite_version'] == '0.6.4' and install['ok'] and not install['errors']
           for install in (linux_install, windows_install))
assert linux_install['variants'] == windows_install['variants']
assert set(linux_install['variants']) == {'cod1', 'uo', 'sp_improved', 'united_fronts'}
proof = {'ok': True, 'launcher_graph': graph, 'suite_version': '0.6.4',
         'variant_fingerprints': linux_install['variants'],
         'scope': 'fresh fixtures with archive-verified launchers and original game files'}
(evidence / 'fixture-coherence.json').write_text(json.dumps(proof, indent=2) + '\n')
assert not (fixture / 'coop/session.lock').exists()
for name in ('mainline-candidate31-host-events.jsonl', 'mainline-candidate31-host-worker-exit.txt',
             'mixed-linux-guest.log', 'mixed-package-late-join.json'):
    if (evidence / name).exists():
        raise RuntimeError('Previous local evidence exists: ' + name)
report['launcher_graph'] = graph
expected_core = read_json(package_evidence / 'runtime-lock-windows.json')['files']['codcoop_core.dll']
assert hashlib.sha256((fixture / 'codcoop_core.dll').read_bytes()).hexdigest() == expected_core
assert remote(r'(Get-FileHash -LiteralPath "$game\codcoop_core.dll").Hash').strip().lower() == expected_core
report['installed_core_sha256'] = expected_core
expected_yap = read_json(package_evidence / 'runtime-lock-windows.json')['files']['plugins/yap/DDRAW.dll']
local_yap = hashlib.sha256((fixture/'plugins/yap/DDRAW.dll').read_bytes()).hexdigest()
remote_yap = remote(r'(Get-FileHash -LiteralPath "$game\plugins\yap\DDRAW.dll").Hash').strip().lower()
assert local_yap == remote_yap == expected_yap
report['installed_yap_sha256'] = expected_yap
temporary.mkdir()
(temporary / '.codcoop-qa-owned').write_text('CoDCoop mainline064 Windows host latejoin run31\n')
display = guest = None
host_started = task_registered = forward = False
env = os.environ.copy()
for key in ('DISPLAY', 'WAYLAND_DISPLAY', 'XAUTHORITY'):
    env.pop(key, None)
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
    with (evidence / 'mainline-candidate31-host-stage.log').open('w') as log:
        log.write(remote(rf"""
foreach($name in 'opengl32.dll','libgallium_wgl.dll','dxil.dll','spirv_to_dxil.dll'){{
    if(!(Test-Path -LiteralPath (Join-Path $game $name))){{throw "Missing QA renderer DLL: $name"}}
}}
if(Get-ChildItem -LiteralPath $qa -Filter 'mainline-candidate31-host-*' -File){{throw 'Previous Windows QA output exists'}}
if(Test-Path -LiteralPath "$game\coop\session.lock"){{throw 'Game session lock exists'}}
if(Get-Process -Name CoDUOSP,CoDSP,Install-CoD-Coop -ErrorAction SilentlyContinue){{throw 'Game or setup still running'}}
if(Test-Path -LiteralPath "$game\coop\runtime-state.json"){{
    Move-Item -LiteralPath "$game\coop\runtime-state.json" -Destination "$qa\pre-mainline-candidate31-runtime-state.json"
}}
$a=New-ScheduledTaskAction -Execute 'powershell.exe' -Argument ('-NoProfile -ExecutionPolicy RemoteSigned -File "'+$qa+'\mainline-candidate31-host.ps1"')
$p=New-ScheduledTaskPrincipal -UserId "$env:COMPUTERNAME\coop" -LogonType Interactive -RunLevel Highest
$settings=New-ScheduledTaskSettingsSet -Hidden
Register-ScheduledTask -TaskName '{task_name}' -Action $a -Principal $p -Settings $settings | Out-Null
"""))
    task_registered = True
    hmp('hostfwd_add net0 udp:127.0.0.1:28997-:28997')
    forward = True
    remote(f"Start-ScheduledTask -TaskName '{task_name}'")
    host_started = True
    task_requested = time.monotonic()
    wait_for('native Windows game process starts',
             lambda _h, _g: any(e.get('phase') == 'running' for e in host_events()), timeout=240)
    started = time.monotonic()
    report['host_launch_observed_after_seconds'] = round(started - task_requested, 1)
    save_report()
    before, _ = wait_for('United Fronts grave host renders',
                         lambda h, _g: h.get('map') == 'grave' and h.get('variant') == 'united_fronts'
                         and h.get('role') == 'host' and h.get('render_ready') is True, timeout=180)
    host_pid = [e['pid'] for e in host_events() if e.get('phase') == 'running'][-1]
    report['host_before_join'] = before
    save_report()
    print('Windows host ready in United Fronts grave; starting Linux in SP Improved', flush=True)
    command = [str(fixture / 'coop/launcher/CoD-Coop-Launcher'), '--internal-command', 'session', '--game',
               str(fixture), '--variant', 'sp_improved', '--host', '127.0.0.1:28997', '--windowed',
               '--runner', shlex.quote(str(runner))]
    requested = time.monotonic()
    guest = Supervisor(fixture, command, env, evidence / 'mixed-linux-guest.log')
    after = wait_for('both players in United Fronts grave',
                     lambda h, g: ready(h, g, 'united_fronts', 'grave'), timeout=240)
    redirects = [event for event in guest.events if event.get('phase') == 'matching_host_chapter']
    launches = [event for event in guest.events if event.get('phase') == 'running']
    assert len(redirects) == 1 and redirects[0].get('variant') == 'united_fronts', redirects
    assert [event['variant'] for event in launches] == ['sp_improved', 'united_fronts'], launches
    assert len(set(guest.game_pids())) == 2
    assert [e['pid'] for e in host_events() if e.get('phase') == 'running'] == [host_pid]
    report['seconds_to_party_ready'] = round(time.monotonic() - requested, 1)
    report['runtime'] = after
    report['host_pids'] = [host_pid]
    report['guest_pids'] = guest.game_pids()
    report['guest_launch_variants'] = [event['variant'] for event in launches]
    report['automatic_late_join'] = True
    save_report()
    print('Linux opened United Fronts and joined the same Windows host process', flush=True)
except Exception as error:
    report['error'] = str(error)
    raise
finally:
    errors = []
    if guest:
        try:
            guest.stop()
            guest.process.stdin.close()
            guest.process.stdout.close()
        except Exception as error:
            errors.append(str(error))
    if host_started:
        try:
            if not (evidence / 'mainline-candidate31-host-worker-exit.txt').exists():
                host_control('stop')
            for _ in range(15):
                try:
                    host_sample()
                except WinRMTransportError as error:
                    if not retryable_read_error(error):
                        raise
                if (evidence / 'mainline-candidate31-host-worker-exit.txt').exists():
                    if int((evidence / 'mainline-candidate31-host-worker-exit.txt').read_text().strip()) != 0:
                        raise RuntimeError('Windows worker exited with nonzero status')
                    break
                time.sleep(3)
            else:
                raise RuntimeError('Windows worker shutdown was not verified')
        except Exception as error:
            errors.append(str(error))
    if host_started:
        try:
            memory = evidence / 'mainline-candidate31-host-memory.jsonl'
            memory.touch(exist_ok=False)
            offset = 0
            while True:
                chunk = read_remote(rf"""
$file = Join-Path $qa 'mainline-candidate31-host-memory.jsonl'
if(Test-Path -LiteralPath $file) {{
    [IO.File]::ReadLines($file) | Select-Object -Skip {offset} -First 40
}}
""")
                rows = chunk.splitlines()
                if not rows:
                    break
                with memory.open('a') as stream:
                    for row in rows:
                        stream.write(json.dumps(json.loads(row)) + '\n')
                offset += len(rows)
                if len(rows) < 40:
                    break
        except Exception as error:
            report['memory_observation_error'] = str(error)
    if task_registered:
        try:
            remote(f"Unregister-ScheduledTask -TaskName '{task_name}' -Confirm:$false")
        except Exception as error:
            errors.append(str(error))
    if forward:
        try:
            hmp('hostfwd_remove net0 udp:127.0.0.1:28997')
        except Exception as error:
            errors.append(str(error))
    subprocess.run(['wineserver', '-k'], env=env, timeout=10, check=False)
    if display:
        display.terminate()
        display.wait(timeout=10)
    if (temporary / '.codcoop-qa-owned').read_text().strip() == 'CoDCoop mainline064 Windows host latejoin run31':
        shutil.rmtree(temporary)
        report['temporary_removed'] = not temporary.exists()
    if report.get('automatic_late_join') and not errors:
        try:
            report['host_exit'] = verify_game_stops(report['host_pids'], host_events())
            report['guest_exit'] = verify_game_stops(report['guest_pids'], guest.events)
            report['ok'] = True
        except ValueError as error:
            errors.append(str(error))
    if errors:
        report['cleanup_errors'] = errors
    save_report()

if not report['ok']:
    raise SystemExit('Windows-host late join did not pass: ' +
                     str(report.get('cleanup_errors', report.get('error', 'missing proof'))))
