"""Start a packaged Linux/Wine session after skipping the preliminary check.

The quick pre-start check is paused in place (SIGSTOP) so the launcher's
"Skip preliminary check" control stays available. After the click the
session worker must perform its own required verification and start the
game on Pathfinder.
"""
from contextlib import ExitStack
import csv
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import select
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from io import StringIO

run = Path(__file__).resolve().parent
repo = run.parents[1]
evidence = run / 'evidence/skip-preliminary-linux31'
evidence.mkdir()
sys.path.insert(0, str(run / 'source/tools'))

game_source = Path('/mnt/daten/.codcoop-mainline064-guest-run2')
lease = repo / 'run/qa-release064-run4/linux-game-fixture.lock'
expected_lock = (run / 'evidence/runtime-lock-linux.json').read_bytes()
report = {'candidate': 31, 'passed': False,
          'scope': 'Installed Linux/Wine launcher, preliminary check skipped, Pathfinder session start'}


def xvfb(stack):
    read_fd, write_fd = os.pipe()
    with (evidence / 'xvfb.log').open('wb') as log:
        display = subprocess.Popen(
            ['Xvfb', '-displayfd', str(write_fd), '-screen', '0', '1440x950x24', '-nolisten', 'tcp'],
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


def cli(env, *args):
    return subprocess.check_output(args, env=env, text=True, stderr=subprocess.DEVNULL, timeout=20)


def wait(label, seconds, predicate, processes=()):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if any(p.poll() is not None for p in processes):
            raise RuntimeError(label + ': launcher exited')
        try:
            value = predicate()
            if value:
                return value
        except (subprocess.CalledProcessError, FileNotFoundError, json.JSONDecodeError):
            pass
        time.sleep(.4)
    raise TimeoutError(label)


def runtime(folder):
    return json.loads((folder / 'coop/runtime-state.json').read_bytes())


def close(process):
    if process.poll() is None:
        process.terminate()
        process.wait(timeout=15)


def children(pid):
    found = []
    for entry in os.listdir('/proc'):
        if not entry.isdigit():
            continue
        try:
            stat = Path('/proc', entry, 'stat').read_text()
        except OSError:
            continue
        fields = stat.rsplit(')', 1)[1].split()
        if int(fields[1]) != pid:
            continue
        try:
            cmdline = Path('/proc', entry, 'cmdline').read_bytes().decode('utf-8', 'replace')
        except OSError:
            cmdline = ''
        found.append((int(entry), cmdline.replace('\0', ' ').strip()))
    return found


class Launcher:
    def __init__(self, folder, env, stack, runner):
        self.folder = folder
        self.env = env
        settings = folder.parent / 'skip.ini'
        settings.write_text('[General]\nrunner=' + str(runner) + '\nwindowed=true\n')
        self.log = stack.enter_context((evidence / 'launcher.log').open('wb'))
        exe = folder / 'coop/launcher/CoD-Coop-Launcher'
        self.process = subprocess.Popen(
            [exe, '--game', folder, '--language', 'en', '--settings-file', settings],
            env=env, cwd=folder, stdout=self.log, stderr=self.log)
        stack.callback(close, self.process)
        self.window = wait('launcher window', 30,
            lambda: cli(env, 'xdotool', 'search', '--onlyvisible', '--name', '^Call of Duty Coop$').splitlines()[0],
            [self.process])
        assert int(cli(env, 'xdotool', 'getwindowpid', self.window)) == self.process.pid
        cli(env, 'xdotool', 'windowfocus', self.window)
        self.refresh_geometry()

    def refresh_geometry(self):
        area = cli(self.env, 'xdotool', 'getwindowgeometry', '--shell', self.window)
        self.width = int(re.search(r'(?m)^WIDTH=(\d+)$', area)[1])
        self.height = int(re.search(r'(?m)^HEIGHT=(\d+)$', area)[1])

    def resize(self, width, height):
        cli(self.env, 'xdotool', 'windowsize', self.window, str(width), str(height))
        time.sleep(0.8)
        self.refresh_geometry()

    def raise_window(self):
        cli(self.env, 'xdotool', 'windowraise', self.window)

    def ocr(self, name):
        image = self.folder.parent / 'probe.png'
        self.raise_window()
        cli(self.env, 'magick', 'import', '-window', self.window, str(image))
        tsv = cli(self.env, 'tesseract', str(image), 'stdout', '-l', 'eng', '--psm', '11', 'tsv')
        (evidence / (name + '.tsv')).write_text(tsv)
        shutil.copy2(image, evidence / (name + '.png'))
        return [w for w in csv.DictReader(StringIO(tsv), delimiter='\t') if w['text']]

    def text(self, term, other=None, footer=False):
        for w, n in zip(self.words(), self.words()[1:] + [{'text': ''}]):
            if w['text'] != term or (footer and int(w['top']) < self.height * 0.8):
                continue
            if other is None or (n['text'] == other and abs(int(n['top']) - int(w['top'])) < 11):
                return w

    def words(self):
        image = self.folder.parent / 'probe.png'
        self.raise_window()
        cli(self.env, 'magick', 'import', '-window', self.window, str(image))
        tsv = cli(self.env, 'tesseract', str(image), 'stdout', '-l', 'eng', '--psm', '11', 'tsv')
        return [w for w in csv.DictReader(StringIO(tsv), delimiter='\t') if w['text']]

    def enter(self, value):
        cli(self.env, 'xdotool', 'type', '--clearmodifiers', '--', value)

    def click_row(self, term, other=None, footer=False, right=False, seconds=24):
        self.raise_window()
        row = wait(term + ' control', seconds, lambda: self.text(term, other, footer), [self.process])
        x = self.width - 90 if right else int(row['left']) + int(row['width']) // 2
        y = int(row['top']) + int(row['height']) // 2
        cli(self.env, 'xdotool', 'windowfocus', self.window)
        cli(self.env, 'xdotool', 'mousemove', '--window', self.window, str(x), str(y), 'click', '1')

    def click_primary(self, seconds=24):
        self.raise_window()
        row = wait('footer row', seconds, lambda: self.text('Check', None, True), [self.process])
        x = self.width - 90
        y = int(row['top']) + int(row['height']) // 2
        cli(self.env, 'xdotool', 'windowfocus', self.window)
        cli(self.env, 'xdotool', 'mousemove', '--window', self.window, str(x), str(y), 'click', '1')

    def scroll_down(self, clicks=4):
        cli(self.env, 'xdotool', 'windowfocus', self.window)
        for _ in range(clicks):
            cli(self.env, 'xdotool', 'mousemove', '--window', self.window,
                str(self.width // 2), str(self.height // 2), 'click', '5')
        time.sleep(0.6)

    def open_advanced_map(self):
        self.click_row('Advanced', 'launch')
        self.resize(1400, 900)
        self.ocr('advanced-open')
        last = None
        for attempt in range(4):
            try:
                return self.click_row('Starting', 'mission', right=True)
            except TimeoutError as error:
                last = error
                self.scroll_down(4)
                self.ocr('advanced-scroll-%d' % attempt)
        raise last


workspace = None
checks = []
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

        workspace = Path(stack.enter_context(tempfile.TemporaryDirectory(
            prefix='.codcoop-skip-check31.', dir='/mnt/daten')))
        (workspace / '.codcoop-qa-owned').write_text('CoDCoop candidate 31 skip preliminary check')
        fixture = workspace / 'game'
        runner = workspace / 'runner.sh'
        runner.write_text('#!/bin/sh\nexec wine "$@" +set logfile 2 +set com_maxfps 20\n')
        runner.chmod(0o700)
        receipt = json.loads((game_source / 'coop/install.json').read_bytes())
        original_audio = {'mss32.dll'} | {
            path.relative_to(game_source).as_posix() for path in (game_source / 'miles').iterdir() if path.is_file()}
        files = (receipt['files'].keys() | original_audio | changed | {'coop/variants.json'}) - {
            'coop/install.json', 'coop/runtime-lock.json'}
        for relative in files:
            source = (run / 'suite-linux' if relative in changed else game_source) / relative
            assert source.is_file() and not source.is_symlink()
            target = fixture / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            if relative in changed:
                assert hashlib.sha256(source.read_bytes()).hexdigest() == pins[relative]
                shutil.copy2(source, target)
            else:
                os.link(source, target)
        (fixture / 'coop/runtime-lock.json').write_bytes(expected_lock)
        launcher = fixture / 'coop/launcher/CoD-Coop-Launcher'
        with (evidence / 'seal.log').open('wb') as log:
            subprocess.run([str(launcher), '--internal-command', 'suite', 'seal', '--game', str(fixture),
                            '--variant', 'sp_improved'], stdout=log, stderr=log, check=True, timeout=360)
        sealed = json.loads((fixture / 'coop/install.json').read_bytes())
        assert sealed['runtime_lock_sha256'] == hashlib.sha256(expected_lock).hexdigest()
        config = fixture / 'sp_improved/uoconfig.cfg'
        assert not config.exists()
        config.write_bytes((f'seta name "Jäger"\n'
                            'seta r_mode "-1"\nseta r_mode_auto "0"\nseta r_fullscreen "0"\n'
                            'seta r_customwidth "1280"\nseta r_customheight "720"\n').encode('latin-1'))
        env = dict(os.environ, DISPLAY=xvfb(stack), WINEPREFIX=str(workspace / 'prefix'),
                   WINEDEBUG='-all', WINEDLLOVERRIDES='ddraw=n,b;mscoree=;mshtml=',
                   LIBGL_ALWAYS_SOFTWARE='1', LP_NUM_THREADS='2', MESA_EXTENSION_MAX_YEAR='2003',
                   CODCOOP_QA='1', CODCOOP_QA_NO_STEAM='1', QT_QPA_PLATFORM='xcb', QT_SCALE_FACTOR='1',
                   XDG_CONFIG_HOME=str(workspace / 'config'), XDG_CACHE_HOME=str(workspace / 'cache'))
        env.pop('XAUTHORITY', None)
        stack.callback(stop_wine, env)
        with (evidence / 'wineboot.log').open('wb') as out:
            subprocess.run(['wineboot', '-u'], env=env, stdout=out, stderr=out, check=True, timeout=180)

        ui = Launcher(fixture, env, stack, runner)
        ui.open_advanced_map()
        ui.enter('pathfinder')
        ui.click_primary()

        checker = None
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            found = [item for item in children(ui.process.pid) if '--quick' in item[1]]
            if found:
                checker = found[0]
                os.kill(checker[0], signal.SIGSTOP)
                break
            time.sleep(.01)
        assert checker, 'quick checker process not observed'
        checker_pid, checker_cmd = checker
        stopped_state = Path('/proc', str(checker_pid), 'stat').read_text().rsplit(')', 1)[1].split()[0]
        checks.append({'phase': 'checker_paused', 'pid': checker_pid, 'state': stopped_state})
        report['preliminary_checker'] = {'pid': checker_pid, 'command': checker_cmd,
                                         'state': stopped_state}

        row = None
        for attempt in range(12):
            words = ui.ocr('skip-wait-%d' % attempt)
            footer = [w for w in words if int(w['top']) >= ui.height * 0.8]
            row = next((w for w in footer if w['text'].lower() == 'skip'), None)
            if row is not None:
                break
            if attempt == 0:
                checks.append({'phase': 'footer_words', 'words': [w['text'] for w in footer]})
            time.sleep(2)
        assert row is not None, 'skip control not visible'
        ui.ocr('skip-visible')
        checks.append({'phase': 'skip_visible', 'left': int(row['left']), 'top': int(row['top'])})
        x = int(row['left']) + int(row['width']) // 2
        y = int(row['top']) + int(row['height']) // 2
        cli(env, 'xdotool', 'windowfocus', ui.window)
        cli(env, 'xdotool', 'mousemove', '--window', ui.window, str(x), str(y), 'click', '1')
        checks.append({'phase': 'skip_clicked'})
        report['ui_actions'] = ['Starting mission', 'Start campaign', 'Skip preliminary check']

        verified = None
        for attempt in range(24):
            name = 'launch-check-%02d' % attempt
            texts = [w['text'] for w in ui.ocr(name)]
            if 'required' in texts or ('Checking' in texts and 'files' in texts):
                report['session_check_frame'] = name
                verified = 'launch_check_status'
                break
        report['session_check_observed'] = verified
        report['state'] = wait('Pathfinder session running', 240,
                               lambda: (lambda s: s if s.get('map') == 'pathfinder' and s.get('render_ready')
                                        else None)(runtime(fixture)), [ui.process])
        ui.ocr('session-running')

        ui.click_row('Leave', 'session', footer=True)
        report['session_lock_removed'] = wait(
            'game stopped', 90, lambda: not (fixture / 'coop/session.lock').exists(), [ui.process])
        try:
            report['stopped'] = wait('runtime stopped', 60,
                                     lambda: runtime(fixture).get('live_players') == 0 and
                                     runtime(fixture).get('mainline_finished') is False, [ui.process])
        except (TimeoutError, RuntimeError):
            pass
        report['passed'] = True
except Exception as error:
    report['error'] = repr(error)
    raise
finally:
    report['checks'] = checks
    report['temporary_removed'] = workspace is not None and not workspace.exists()
    (evidence / 'result.json').write_text(json.dumps(report, indent=2) + '\n')
