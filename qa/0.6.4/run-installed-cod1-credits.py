"""Observe the installed SP Improved original credits → Bastogne transition."""
from contextlib import ExitStack
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import select
import shutil
import subprocess
import sys
import tempfile
import time

run = Path(__file__).resolve().parent
repo = run.parents[1]
evidence = run / 'evidence/installed-cod1-credits'
evidence.mkdir()
sys.path.insert(0, str(run / 'source/tools'))
from qa_coop import command, read_state
from qa_switch import Supervisor, verify_game_stops, wait_for

game_source = Path('/mnt/daten/.codcoop-mainline064-guest-run2')
lease = repo / 'run/qa-release064-run4/linux-game-fixture.lock'
expected_lock = (run / 'evidence/runtime-lock-linux.json').read_bytes()
port = 28995
report = {'candidate': 31, 'passed': False, 'scope': 'two packaged Linux/Wine players, targeted original credits to Bastogne over loopback UDP at normal engine time', 'phases': {}}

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
        base_lock = (run.with_name('qa-mainline064-run28') / 'evidence/runtime-lock-linux.json').read_bytes()
        assert (game_source / 'coop/runtime-lock.json').read_bytes() == base_lock
        pins = json.loads(expected_lock)['files']
        prior = json.loads(base_lock)['files']
        assert pins.keys() == prior.keys()
        changed = {name for name in pins if pins[name] != prior[name]}
        assert changed == {'coop/launcher/CoD-Coop-Launcher', 'coop/launcher/_internal/base_library.zip',
                           'coop/launcher/launcher-build.json'}
        for name in ('codcoop_core.dll', 'ddraw.dll', 'plugins/yap/DDRAW.dll'):
            assert hashlib.sha256((game_source / name).read_bytes()).hexdigest() == pins[name]
        package = json.loads((run / 'evidence/integrated-package-result.json').read_bytes())
        assert package['candidate'] == 31 and package['package_contents_verified']
        assert (run / 'evidence/linux-lifecycle-run2.exit').read_text().strip() == '0'
        assert package['runtime']['linux']['runtime_lock_sha256'] == hashlib.sha256(expected_lock).hexdigest()
        report['artifact_sha256'] = package['artifacts']['Install-CoD-Coop-Linux-x86_64.AppImage']['sha256']
        report['package_source_commit'] = package['commit']
        report['verified_installed_launcher_sha256'] = pins['coop/launcher/CoD-Coop-Launcher']
        report['runtime'] = {name: pins[name] for name in ('codcoop_core.dll', 'ddraw.dll', 'plugins/yap/DDRAW.dll')}
        workspace = Path(stack.enter_context(tempfile.TemporaryDirectory(
            prefix='.codcoop-cod1-credits-run31.', dir='/mnt/daten')))
        (workspace / '.codcoop-qa-owned').write_text('CoDCoop candidate 31 original credits QA')
        runner = workspace / 'runner.sh'
        runner.write_text('#!/bin/sh\nexec wine "$@" +set logfile 2 +set com_maxfps 20\n')
        runner.chmod(0o700)
        receipt = json.loads((game_source / 'coop/install.json').read_bytes())
        original_audio = {'mss32.dll'} | {path.relative_to(game_source).as_posix()
                                        for path in (game_source/'miles').iterdir() if path.is_file()}
        worker_args = {}
        for label, name in (('host','Jäger'), ('guest','François')):
            folder = workspace / label
            files = (receipt['files'].keys() | original_audio | changed | {'coop/variants.json'}) - {
                'coop/install.json', 'coop/runtime-lock.json'}
            for relative in sorted(files):
                source = (run / 'suite-linux' if relative in changed else game_source) / relative
                assert source.is_file() and not source.is_symlink()
                target = folder / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                if relative in changed:
                    assert hashlib.sha256(source.read_bytes()).hexdigest() == pins[relative]
                    shutil.copy2(source, target)
                else:
                    os.link(source, target)
            (folder / 'coop/runtime-lock.json').write_bytes(expected_lock)
            launcher = folder / 'coop/launcher/CoD-Coop-Launcher'
            with (evidence / (label + '-seal.log')).open('wb') as log:
                subprocess.run([str(launcher), '--internal-command', 'suite', 'seal', '--game', str(folder),
                                '--variant', 'sp_improved'], stdout=log, stderr=log, check=True, timeout=360)
            sealed = json.loads((folder / 'coop/install.json').read_bytes())
            assert sealed['runtime_lock_sha256'] == hashlib.sha256(expected_lock).hexdigest()
            config = folder / 'sp_improved/uoconfig.cfg'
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
                               stderr=out, check=True, timeout=90)
            worker_args[label] = folder, env

        def launch(role, label, *extra):
            folder, env = worker_args[role]
            launcher = folder/'coop/launcher/CoD-Coop-Launcher'
            args = [str(launcher), '--internal-command', 'session', '--game', str(folder),
                    '--variant', 'sp_improved', '--port', str(port), '--runner', str(runner), '--windowed', *extra]
            supervisor = Supervisor(folder, args, env, evidence / (label+'.jsonl'))
            stack.callback(supervisor.stop)
            return supervisor


        host, _ = worker_args['host']
        guest, _ = worker_args['guest']
        credits_map = 'coop_cod1_credits'
        next_map = 'bastogne1'
        def active_pair(map_name):
            host_state, guest_state = state(host), state(guest)
            a, b = runtime(host), runtime(guest)
            if (host_state.get('map') == guest_state.get('map') == map_name
                    and guest_state.get('joined') is True and guest_state.get('compatible') is True
                    and a.get('render_ready') and b.get('render_ready') and a.get('live_players') == 2):
                return {'runtime': [a, b], 'game_state': [host_state, guest_state]}
            return None

        host_worker = launch('host', 'host', '--hosting', '--map', credits_map)
        wait_for(lambda: state(host).get('map') == credits_map and runtime(host).get('render_ready'),
                 [host_worker], 180, 'host renders the original credits alias')
        command(host, 'coopqastart')
        guest_worker = launch('guest', 'guest', '--host', f'127.0.0.1:{port}')
        peers = [host_worker, guest_worker]
        both_credits = wait_for(lambda: active_pair(credits_map), peers, 150, 'both players joined original credits')
        old_pids = [worker.game_pids()[-1] for worker in peers]
        (evidence/'credits-state.json').write_text(json.dumps(both_credits, indent=2) + '\n')
        started = time.monotonic()
        both_next = wait_for(lambda: active_pair(next_map), peers, 900, 'natural original credits to Bastogne route')
        transition_seconds = round(time.monotonic() - started, 2)
        new_pids = [worker.game_pids()[-1] for worker in peers]
        assert old_pids == new_pids, 'same-profile transition unexpectedly restarted a game'
        (evidence/'bastogne-state.json').write_text(json.dumps(both_next, indent=2) + '\n')

        guest_slot = both_next['game_state'][1]['slot']
        assert guest_slot != 0

        def controllable_pair():
            pair = active_pair(next_map)
            if not pair or pair['game_state'][1].get('slot') != guest_slot:
                return None
            players = {p['slot']: p for p in pair['game_state'][0].get('players', [])}
            owners = [players.get(0), players.get(guest_slot)]
            if (owners[1] and owners[1]['active']
                    and all(owner and owner['health'] > 0 and owner['pm_type'] == 0 and not owner['linked']
                            for owner in owners)):
                return owners
            return None

        wait_for(controllable_pair, peers, 240, 'both players released by Bastogne introduction')
        movement = []
        report['phases']['post_intro_movement'] = movement
        for role, folder in enumerate((host, guest)):
            accepted = False
            for action in ('back', 'forward', 'moveleft', 'moveright'):
                before = wait_for(controllable_pair, peers, 20, 'both players ready before input')[role]
                command(folder, '+' + action, joiner=bool(role))
                try:
                    time.sleep(.45)
                finally:
                    command(folder, '-' + action, joiner=bool(role))
                time.sleep(.25)

                def after_input():
                    owners = controllable_pair()
                    if owners and owners[role]['command_time'] > before['command_time']:
                        return owners[role]
                    return None

                after = wait_for(after_input, peers, 20, 'selected player advances command time')
                distance = math.dist(before['position'], after['position'])
                movement.append({'slot': after['slot'], 'action': action, 'distance': round(distance, 3)})
                if distance > 12:
                    accepted = True
                    break
            assert accepted, f'No position change after injecting movement to slot {before["slot"]}'
        report['phases']['transition'] = {
            'from': credits_map, 'to': next_map, 'transition_seconds_after_guest_ready': transition_seconds,
            'processes_unchanged': True, 'host_population': both_next['runtime'][0]['live_players'],
            'both_controllable_after_intro': True,
        }
        stop_worker(guest_worker, 'guest_exit')
        stop_worker(host_worker, 'host_exit')
        report['passed'] = True
except Exception as error:
    report['error'] = repr(error)
    raise
finally:
    report['temporary_removed'] = workspace is not None and not workspace.exists()
    (evidence/'result.json').write_text(json.dumps(report, indent=2)+'\n')
