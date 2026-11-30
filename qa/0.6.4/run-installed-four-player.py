"""Run four packaged local Linux/Wine peers without changing an active game install."""
from contextlib import ExitStack
import fcntl
import hashlib
import json
import os
from pathlib import Path
import select
import shutil
import subprocess
import sys
import tempfile

run = Path(__file__).resolve().parent
repo = run.parents[1]
evidence = run / 'evidence/installed-four-player'
evidence.mkdir()
sys.path.insert(0, str(run / 'source/tools'))
from qa_coop import command, read_state
from qa_switch import Supervisor, verify_game_stops, wait_for

game_source = Path('/mnt/daten/.codcoop-mainline064-guest-run2')
lease = repo / 'run/qa-release064-run4/linux-game-fixture.lock'
expected_lock = (run / 'evidence/runtime-lock-linux.json').read_bytes()
port = 28996
report = {'candidate': 31, 'passed': False, 'scope': 'four packaged Linux/Wine players, loopback UDP in UO Training', 'phases': {}}

def xvfb(label, stack):
    read_fd, write_fd = os.pipe()
    with (evidence / (label + '-xvfb.log')).open('wb') as log:
        display = subprocess.Popen(
            ['Xvfb', '-displayfd', str(write_fd), '-screen', '0', '640x480x24', '-nolisten', 'tcp'],
            pass_fds=(write_fd,), stdout=log, stderr=log)
    stack.callback(stop_display, display)
    os.close(write_fd)
    try:
        if not select.select([read_fd], [], [], 10)[0]:
            raise TimeoutError('private display did not become ready')
        return ':' + os.read(read_fd, 16).decode().strip()
    finally:
        os.close(read_fd)


def stop_display(display):
    display.terminate()
    try:
        display.wait(timeout=8)
    except subprocess.TimeoutExpired:
        display.kill()
        display.wait(timeout=5)


def stop_wine(env, prefix):
    subprocess.run(prefix + ['wineserver', '-k'], env=env, check=False, timeout=15)
    subprocess.run(prefix + ['wineserver', '-w'], env=env, check=False, timeout=20)


def stop_worker(worker, name):
    worker.stop()
    report['phases'][name] = verify_game_stops(worker.game_pids(), worker.events)


def state(folder):
    return read_state(folder) or {}

def runtime(folder):
    try:
        return json.loads((folder/'coop/runtime-state.json').read_bytes())
    except (OSError, ValueError):
        return {}


workspace = None
try:
    with lease.open('a') as lock, ExitStack() as stack:
        fcntl.flock(lock, fcntl.LOCK_EX)
        assert (game_source / '.codcoop-qa-owned').read_text().strip() == 'CoDCoop mainline064 guest run2'
        baseline_lock = run.with_name('qa-mainline064-run28')/'evidence/runtime-lock-linux.json'
        assert (game_source / 'coop/runtime-lock.json').read_bytes() == baseline_lock.read_bytes()
        baseline_pins = json.loads(baseline_lock.read_bytes())['files']
        pins = json.loads(expected_lock)['files']
        assert baseline_pins.keys() == pins.keys()
        changed = {name for name in pins if pins[name] != baseline_pins[name]}
        assert changed == {'coop/launcher/CoD-Coop-Launcher', 'coop/launcher/_internal/base_library.zip',
                           'coop/launcher/launcher-build.json'}
        for name in ('codcoop_core.dll', 'ddraw.dll', 'plugins/yap/DDRAW.dll'):
            assert hashlib.sha256((game_source / name).read_bytes()).hexdigest() == pins[name]
        package = json.loads((run / 'evidence/integrated-package-result.json').read_bytes())
        assert package['candidate'] == 31 and package['package_contents_verified']
        assert package['runtime']['linux']['runtime_lock_sha256'] == hashlib.sha256(expected_lock).hexdigest()
        assert (run/'evidence/linux-lifecycle-run2.exit').read_text().strip() == '0'
        report['fixture'] = 'Archive-verified candidate 31 launcher files with original-game inputs from an immutable installed fixture and fresh receipts' 
        report['artifact_sha256'] = package['artifacts']['Install-CoD-Coop-Linux-x86_64.AppImage']['sha256']
        report['package_source_commit'] = package['commit']
        report['verified_installed_launcher_sha256'] = pins['coop/launcher/CoD-Coop-Launcher']
        report['runtime'] = {name: pins[name] for name in ('codcoop_core.dll', 'ddraw.dll', 'plugins/yap/DDRAW.dll')}
        workspace = Path(stack.enter_context(tempfile.TemporaryDirectory(
            prefix='.codcoop-four-player-run31.', dir='/mnt/daten')))
        (workspace / '.codcoop-qa-owned').write_text('CoDCoop candidate 31 installed four-player')
        payload = workspace/'candidate-launcher'
        for name in changed:
            staged = run/'suite-linux'/name
            assert staged.is_file() and not staged.is_symlink()
            assert hashlib.sha256(staged.read_bytes()).hexdigest() == pins[name]
            replacement = payload/name
            replacement.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(staged, replacement)
        runner = workspace / 'runner.sh' 
        runner.write_text('#!/bin/sh\nexec wine "$@" +set logfile 2 +set com_maxfps 20\n')
        runner.chmod(0o700)
        receipt = json.loads((game_source / 'coop/install.json').read_bytes())
        original_audio = {'mss32.dll'} | {path.relative_to(game_source).as_posix()
                                        for path in (game_source/'miles').iterdir() if path.is_file()}
        worker_args = {}
        for label, name in (('host','Jäger'), ('guest1','François'), ('guest2','Zoë'), ('guest3','André')):
            folder = workspace / label
            for relative in (receipt['files'].keys() | original_audio | changed) - {'coop/runtime-lock.json','coop/install.json'}:
                source = (payload if relative in changed else game_source) / relative
                assert source.is_file() and not source.is_symlink()
                target = folder / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                os.link(source, target)
            (folder/'coop/runtime-lock.json').write_bytes(expected_lock)
            if not (folder/'coop/variants.json').exists():
                shutil.copy2(game_source/'coop/variants.json', folder/'coop/variants.json')
            launcher = folder/'coop/launcher/CoD-Coop-Launcher'
            with (evidence/(label+'-seal.log')).open('wb') as log:
                subprocess.run([launcher, '--internal-command', 'suite', 'seal', '--game',
                                str(folder), '--variant', 'uo'], cwd=folder, stdout=log, stderr=log,
                               check=True, timeout=360)
            assert json.loads((folder/'coop/install.json').read_bytes())['runtime_lock_sha256'] == hashlib.sha256(expected_lock).hexdigest()
            config = folder / 'uo/uoconfig.cfg'
            assert not config.exists()
            config.write_bytes((f'seta name "{name}"\n'
                                'seta r_mode "-1"\nseta r_mode_auto "0"\nseta r_fullscreen "0"\n'
                                'seta r_customwidth "640"\nseta r_customheight "480"\n').encode('latin-1'))
            env = dict(os.environ, DISPLAY=xvfb(label, stack), WINEPREFIX=str(workspace/(label+'-prefix')),
                       WINEDEBUG='-all', WINEDLLOVERRIDES='ddraw=n,b;mscoree=;mshtml=', LIBGL_ALWAYS_SOFTWARE='1',
                       LP_NUM_THREADS='1', MESA_EXTENSION_MAX_YEAR='2003', CODCOOP_QA='1', CODCOOP_QA_NO_STEAM='1',
                       QT_QPA_PLATFORM='offscreen')
            env.pop('XAUTHORITY', None)
            prefix = []
            stack.callback(stop_wine, env, prefix)
            with (evidence / (label + '-wineboot.log')).open('wb') as out:
                subprocess.run(prefix + ['wineboot', '-u'], env=env, stdout=out,
                               stderr=out, check=True, timeout=180)
            worker_args[label] = folder, env

        def launch(role, label, *extra):
            folder, env = worker_args[role]
            launcher = folder/'coop/launcher/CoD-Coop-Launcher'
            args = [str(launcher), '--internal-command', 'session', '--game', str(folder),
                    '--variant', 'uo', '--port', str(port), '--runner', str(runner), '--windowed', *extra]
            supervisor = Supervisor(folder, args, env, evidence / (label+'.jsonl'))
            stack.callback(supervisor.stop)
            return supervisor


        host, _ = worker_args['host']
        players = {'host': launch('host','host','--hosting','--map','training')}
        wait_for(lambda: state(host).get('map') == 'training' and runtime(host).get('render_ready'),
                 list(players.values()), 180, 'host renders Training')
        command(host,'coopqastart')
        assigned_slots = {}
        for guest in ('guest1','guest2','guest3'):
            folder, _ = worker_args[guest]
            players[guest] = launch(guest,guest,'--host',f'127.0.0.1:{port}')
            def guest_ready():
                peer = state(folder)
                if peer.get('map') == 'training' and peer.get('joined') is True and runtime(folder).get('render_ready'):
                    return peer
                return None
            joined = wait_for(guest_ready,list(players.values()),150,f'{guest} joined Training')
            assigned_slots[guest] = joined['slot']
        assert set(assigned_slots.values()) == {1,2,3}
        def active_group():
            home = state(host)
            peers = {name: state(worker_args[name][0]) for name in assigned_slots}
            live_players = runtime(host).get('live_players')
            if live_players != 4 or home.get('server_time',0) <= 1000:
                return None
            for name, peer in peers.items():
                if (peer.get('map') != 'training' or not peer.get('joined') or not runtime(worker_args[name][0]).get('render_ready')
                        or peer.get('slot') != assigned_slots[name] or peer.get('snapshot_time',0) <= 0):
                    return None
            return {'host_time':home['server_time'], 'host_count':live_players,
                    'guest_snapshots':{name: peer['snapshot_time'] for name,peer in peers.items()}}
        first = wait_for(active_group,list(players.values()),90,'four simultaneous players')
        def advancing_group():
            sample = active_group()
            if sample and sample['host_time'] > first['host_time'] + 5000 and all(
                sample['guest_snapshots'][name] > first['guest_snapshots'][name] + 5000 for name in assigned_slots
            ):
                return sample
            return None
        last = wait_for(advancing_group,list(players.values()),50,'snapshots advance for all three guests')
        report['phases']['play'] = {'first': first, 'last': last, 'slots': assigned_slots}
        for name, worker in reversed(players.items()):
            stop_worker(worker,name+'_exit')
        report['passed'] = True
except Exception as error:
    report['error'] = repr(error)
    raise
finally:
    report['temporary_removed'] = workspace is not None and not workspace.exists()
    (evidence/'result.json').write_text(json.dumps(report, indent=2)+'\n')
