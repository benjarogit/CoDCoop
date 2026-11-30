"""Exercise packaged nameplate rendering and local preference after a guest restart."""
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

run = Path(__file__).resolve().parent
repo = run.parents[1]
visual_check = os.environ.get('CODCOOP_QA_NAMEPLATE_VISUAL') == '1'
geometry_check = os.environ.get('CODCOOP_QA_NAMEPLATE_GEOMETRY') == '1'
geometry_retry = os.environ.get('CODCOOP_QA_NAMEPLATE_GEOMETRY_RETRY') == '1'
evidence_dir = 'nameplate-visual'
if geometry_check:
    evidence_dir = 'nameplate-geometry-retry' if geometry_retry else 'nameplate-geometry'
evidence = run / 'evidence' / evidence_dir
evidence.mkdir()
sys.path.insert(0, str(run / 'source/tools'))
from qa_coop import command, read_state
from qa_switch import Supervisor, verify_game_stops, wait_for

game_source = Path('/mnt/daten/.codcoop-mainline064-guest-run2')
lease = repo / 'run/qa-release064-run4/linux-game-fixture.lock'
expected_lock = (run / 'evidence/runtime-lock-linux.json').read_bytes()
port = 28983
report = {'candidate': 31, 'passed': False, 'scope': 'two packaged Linux/Wine players, same-machine UDP',
          'arrangement': 'QA directed facing and separation in the real training map; native renderer and launcher',
          'phases': {}}


def xvfb(label, stack):
    read_fd, write_fd = os.pipe()
    with (evidence / (label + '-xvfb.log')).open('wb') as log:
        display = subprocess.Popen(
            ['Xvfb', '-displayfd', str(write_fd), '-screen', '0', '1280x720x24', '-nolisten', 'tcp'],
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


def stop_wine(env):
    subprocess.run(['wineserver', '-k'], env=env, check=False, timeout=15)
    subprocess.run(['wineserver', '-w'], env=env, check=False, timeout=20)


def stop_worker(worker, name):
    worker.stop()
    report['phases'][name] = verify_game_stops(worker.game_pids(), worker.events)


def image(env, name):
    target = evidence / (name + '.jpg')
    for attempt in range(12 if visual_check else 1):
        subprocess.run(['magick', 'import', '-window', 'root', str(target)],
                       env=env, check=True, timeout=20)
        if not visual_check:
            return
        brightness = subprocess.check_output(
            ['magick', str(target), '-gravity', 'center', '-crop', '960x420+0+0',
             '-colorspace', 'Gray', '-format', '%[fx:mean]', 'info:'], text=True, timeout=15)
        if float(brightness) > 0.1:
            report.setdefault('screenshot_luminance', {})[name] = float(brightness)
            return
        subprocess.run(['sleep', '1'], check=True)
    raise RuntimeError(f'The scene was still fading during {name}')


def state(folder):
    return read_state(folder) or {}


def mask(folder, expected):
    value = state(folder)
    return value if value.get('nameplate_drawn_mask') == expected else None


def save_samples(phase, host, guest):
    report['phases'][phase] = {role: {key: data.get(key) for key in
                                ('nameplate_drawn_mask', 'player_name_slots_hex', 'slot', 'nameplate_probe')}
                              for role, data in [('host', state(host)), ('guest', state(guest))]}


def check_geometry(host, host_env, slot, peers):
    bit = 1 << slot
    result = {'samples': [], 'range_observed': False, 'occlusion_observed': False}
    for requested in (450, 700, 900, 1150, 1400, 1640, 1850):
        initial = state(host)['nameplate_probe']['scenes']
        command(host, f'cooplook 0 {slot} {requested}')

        def sample():
            data = state(host)
            probe = data.get('nameplate_probe', {})
            if probe.get('scenes', 0) <= initial + 2 or not probe.get('bodies', 0) & bit:
                return None
            own, teammate = (data['players'][player]['position'] for player in (0, slot))
            separation = math.dist(own, teammate)
            if abs(separation - requested) > 60:
                return None
            return {'requested': requested, 'separation': separation, 'positions': [own, teammate],
                    'probe': probe, 'teammate_drawn': bool(data['nameplate_drawn_mask'] & bit)}

        try:
            observed = wait_for(sample, peers, 8, f'world placement at {requested} units')
        except TimeoutError:
            result['samples'].append({'requested': requested, 'observed': False})
            continue
        result['samples'].append(observed)
        if (requested >= 1640 and observed['separation'] > 1590 and
                not observed['probe']['projected'] & bit and not observed['teammate_drawn']):
            if not result['range_observed']:
                image(host_env, 'distant-name-hidden')
            result['range_observed'] = True
        if (observed['probe']['projected'] & bit and 0 < observed['probe']['fraction'] < 0.98
                and not observed['teammate_drawn']):
            if not result['occlusion_observed']:
                image(host_env, 'occluded-name-hidden')
            result['occlusion_observed'] = True
        if result['range_observed'] and result['occlusion_observed']:
            break
    command(host, f'cooplook 0 {slot} 155')
    wait_for(lambda: mask(host, bit), peers, 30, 'name restored at clear close range')
    result['restored_near_label'] = True
    return result


workspace = None
try:
    with lease.open('a') as lock, ExitStack() as stack:
        fcntl.flock(lock, fcntl.LOCK_EX)
        assert (game_source / '.codcoop-qa-owned').read_text().strip() == 'CoDCoop mainline064 guest run2'
        baseline = run.with_name('qa-mainline064-run28') / 'evidence/runtime-lock-linux.json'
        assert (game_source / 'coop/runtime-lock.json').read_bytes() == baseline.read_bytes()
        old = json.loads(baseline.read_bytes())['files']
        pins = json.loads(expected_lock)['files']
        assert old.keys() == pins.keys()
        changed = {name for name in old if old[name] != pins[name]}
        assert changed == {'coop/launcher/CoD-Coop-Launcher', 'coop/launcher/launcher-build.json',
                           'coop/launcher/_internal/base_library.zip'}
        for name in ('codcoop_core.dll', 'ddraw.dll', 'plugins/yap/DDRAW.dll'):
            assert hashlib.sha256((game_source / name).read_bytes()).hexdigest() == pins[name]
        package = json.loads((run / 'evidence/integrated-package-result.json').read_text())
        assert package['candidate'] == 31 and package['package_contents_verified']
        assert package['runtime']['linux']['runtime_lock_sha256'] == hashlib.sha256(expected_lock).hexdigest()
        report['artifact_sha256'] = package['artifacts']['Install-CoD-Coop-Linux-x86_64.AppImage']['sha256']
        report['package_source_commit'] = package['commit']
        report['launcher_sha256'] = pins['coop/launcher/CoD-Coop-Launcher']
        report['runtime'] = {name: pins[name] for name in ('codcoop_core.dll', 'ddraw.dll', 'plugins/yap/DDRAW.dll')}
        workspace = Path(stack.enter_context(tempfile.TemporaryDirectory(
            prefix='.codcoop-nameplate-run31.', dir='/mnt/daten')))
        (workspace / '.codcoop-qa-owned').write_text('CoDCoop candidate 31 nameplate test')
        runner = workspace / 'runner.sh'
        runner.write_text('#!/bin/sh\nexec wine "$@" +set logfile 2 +set com_maxfps 20\n')
        runner.chmod(0o700)
        receipt = json.loads((game_source / 'coop/install.json').read_bytes())
        original_audio = {'mss32.dll'} | {path.relative_to(game_source).as_posix()
                                        for path in (game_source/'miles').iterdir() if path.is_file()}
        worker_args = {}
        for label, name in (('host', 'Jäger'), ('guest', 'François')):
            folder = workspace / label
            files = (receipt['files'].keys() | original_audio | changed | {'coop/variants.json'}) - {
                'coop/install.json', 'coop/runtime-lock.json'}
            for relative in files:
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
                                '--variant', 'uo'], stdout=log, stderr=log, check=True, timeout=360)
            sealed = json.loads((folder / 'coop/install.json').read_bytes())
            assert sealed['runtime_lock_sha256'] == hashlib.sha256(expected_lock).hexdigest()
            config = folder / 'uo/uoconfig.cfg'
            assert not config.exists()
            config.write_bytes((f'seta name "{name}"\n'
                                'seta r_mode "-1"\nseta r_mode_auto "0"\nseta r_fullscreen "0"\n'
                                'seta r_customwidth "1280"\nseta r_customheight "720"\n').encode('latin-1'))
            env = dict(os.environ, DISPLAY=xvfb(label, stack), WINEPREFIX=str(workspace/(label+'-prefix')),
                       WINEDEBUG='-all', WINEDLLOVERRIDES='ddraw=n,b;mscoree=;mshtml=', LIBGL_ALWAYS_SOFTWARE='1',
                       LP_NUM_THREADS='2', MESA_EXTENSION_MAX_YEAR='2003', CODCOOP_QA='1', CODCOOP_QA_NO_STEAM='1',
                       QT_QPA_PLATFORM='offscreen')
            env.pop('XAUTHORITY', None)
            stack.callback(stop_wine, env)
            with (evidence / (label + '-wineboot.log')).open('wb') as out:
                subprocess.run(['wineboot', '-u'], env=env, stdout=out, stderr=out, check=True, timeout=180)
            worker_args[label] = folder, env

        def launch(role, label, *extra):
            folder, env = worker_args[role]
            launcher = folder/'coop/launcher/CoD-Coop-Launcher'
            args = [str(launcher), '--internal-command', 'session', '--game', str(folder),
                    '--variant', 'uo', '--port', str(port), '--runner', str(runner), '--windowed', *extra]
            supervisor = Supervisor(folder, args, env, evidence / (label+'.jsonl'))
            stack.callback(supervisor.stop)
            return supervisor

        host, host_env = worker_args['host']
        guest, guest_env = worker_args['guest']
        host_worker = launch('host', 'host', '--hosting', '--map', 'training')
        wait_for(lambda: state(host).get('map') == 'training', [host_worker], 130, 'host reached Training')
        guest_worker = launch('guest', 'guest-first', '--host', f'127.0.0.1:{port}')
        peers = [host_worker, guest_worker]
        guest_state = wait_for(lambda: state(guest).get('joined') and state(guest).get('slot') and state(guest),
                               peers, 100, 'client joined')
        slot = guest_state['slot']
        command(host, 'coopqastart')
        wait_for(lambda: state(host).get('server_time', 0) > 1000, peers, 40, 'training began')
        command(host, f'cooplook {slot} 0 155')
        wait_for(lambda: math.dist(state(host)['players'][0]['position'], state(host)['players'][slot]['position']) > 100,
                 peers, 15, 'visible actors separated')
        command(host, f'cooplook 0 {slot} 155')
        wait_for(lambda: mask(host, 1 << slot) and mask(guest, 1), peers, 30, 'both labels drawn')
        save_samples('initial', host, guest)
        names = report['phases']['initial']['guest']['player_name_slots_hex']
        assert bytes.fromhex(names[0]).decode('latin-1') == 'Jäger'
        assert bytes.fromhex(names[slot]).decode('latin-1') == 'François'
        image(host_env, 'host-name')
        image(guest_env, 'guest-name')
        if geometry_check:
            report['geometry'] = check_geometry(host, host_env, slot, peers)
        command(guest, 'set coop_draw_names 0\nwriteconfig uoconfig.cfg', joiner=True)
        wait_for(lambda: mask(guest, 0) and mask(host, 1 << slot) and
                          b'seta coop_draw_names "0"' in (guest/'uo/uoconfig.cfg').read_bytes(),
                 peers, 20, 'guest preference saved and local')
        save_samples('local_toggle', host, guest)
        image(guest_env, 'guest-hidden')
        stop_worker(guest_worker, 'first_guest_exit')
        wait_for(lambda: mask(host, 0), [host_worker], 35, 'departed guest no longer drawn')
        (guest/'qa-state.json').unlink(missing_ok=True)
        guest_worker = launch('guest', 'guest-restart', '--host', f'127.0.0.1:{port}')
        peers = [host_worker, guest_worker]
        restarted = wait_for(lambda: state(guest).get('joined') and state(guest).get('slot') and state(guest),
                             peers, 100, 'guest joined after restart')
        slot = restarted['slot']
        command(host, f'cooplook {slot} 0 155')
        command(host, f'cooplook 0 {slot} 155')
        expected_names = ('Jäger'.encode('latin-1').hex(), 'François'.encode('latin-1').hex())

        def name_slots_synced():
            names = state(guest).get('player_name_slots_hex', ())
            return len(names) > slot and (names[0], names[slot]) == expected_names

        wait_for(lambda: name_slots_synced() and mask(guest, 0) and mask(host, 1 << slot),
                 peers, 45, 'name slots synchronized with local preference after real restart')
        save_samples('restart', host, guest)
        names = report['phases']['restart']['guest']['player_name_slots_hex']
        assert bytes.fromhex(names[0]).decode('latin-1') == 'Jäger'
        assert bytes.fromhex(names[slot]).decode('latin-1') == 'François'
        image(guest_env, 'guest-after-restart')
        command(guest, 'set coop_draw_names 1', joiner=True)
        wait_for(lambda: mask(guest, 1) and mask(host, 1 << slot), peers, 20, 'guest can restore name display')
        save_samples('restored', host, guest)
        if visual_check:
            image(guest_env, 'guest-restored')
        stop_worker(guest_worker, 'restarted_guest_exit')
        stop_worker(host_worker, 'host_exit')
        if geometry_check:
            geometry = report['geometry']
            assert geometry['range_observed'] and geometry['occlusion_observed'], (
                'The selected in-game placements did not cover both acceptance cases'
            )
        report['passed'] = True
except Exception as error:
    report['error'] = repr(error)
    raise
finally:
    report['temporary_removed'] = workspace is not None and not workspace.exists()
    (evidence/'result.json').write_text(json.dumps(report, indent=2)+'\n')
