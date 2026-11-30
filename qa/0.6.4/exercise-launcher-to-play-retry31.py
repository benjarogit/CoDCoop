"""Exercise host and join buttons through packaged GUI to Pathfinder over local UDP."""
from contextlib import ExitStack
import csv
import fcntl
from io import StringIO
import hashlib
import json
import os
from pathlib import Path
import re
import select
import shutil
import subprocess
import sys
import tempfile
import time

run = Path(__file__).resolve().parent
repo = run.parents[1]
evidence = run / 'evidence/launcher-to-play-retry31'
evidence.mkdir()
sys.path.insert(0, str(run / 'source/tools'))
from qa_coop import command

game_source = Path('/mnt/daten/.codcoop-mainline064-guest-run2')
lease = repo / 'run/qa-release064-run4/linux-game-fixture.lock'
expected_lock = (run / 'evidence/runtime-lock-linux.json').read_bytes()
report = {'candidate':31, 'passed':False, 'scope':'Two installed Linux/Wine launcher windows on private Xvfb displays, same-namespace loopback UDP Pathfinder'}


def xvfb(label, stack):
    read_fd, write_fd = os.pipe()
    with (evidence / (label + '-xvfb.log')).open('wb') as log:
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



def cli(env,*args):
    return subprocess.check_output(args,env=env,text=True,stderr=subprocess.DEVNULL,timeout=20)


def wait(label, seconds, predicate, processes=()):
    end=time.monotonic()+seconds
    while time.monotonic()<end:
        if any(p.poll() is not None for p in processes):
            raise RuntimeError(label+': launcher exited')
        try:
            value=predicate()
            if value:
                return value
        except (subprocess.CalledProcessError, FileNotFoundError, json.JSONDecodeError):
            pass
        time.sleep(.6)
    raise TimeoutError(label)


def runtime(folder):
    return json.loads((folder/'coop/runtime-state.json').read_bytes())


def close(process):
    if process.poll() is None:
        process.terminate()
        process.wait(timeout=15)


class LauncherUI:
    def __init__(self, role, folder, env, stack, runner):
        self.role=role
        self.folder=folder
        self.env=env
        tmp=folder.parent
        settings=tmp/(role+'.ini')
        settings.write_text('[General]\nrunner='+str(runner)+'\nwindowed=true\n')
        file=stack.enter_context((evidence/(role+'-launcher.log')).open('wb'))
        exe=folder/'coop/launcher/CoD-Coop-Launcher'
        self.process=subprocess.Popen([exe,'--game',folder,'--language','en','--settings-file',settings],
                                      env=env,cwd=folder,stdout=file,stderr=file)
        stack.callback(close,self.process)
        self.window=wait('launcher window',30,
            lambda:cli(env,'xdotool','search','--onlyvisible','--name','^Call of Duty Coop$').splitlines()[0],
            [self.process])
        assert int(cli(env,'xdotool','getwindowpid',self.window))==self.process.pid
        cli(env,'xdotool','windowfocus',self.window)
        area=cli(env,'xdotool','getwindowgeometry','--shell',self.window)
        self.width=int(re.search(r'(?m)^WIDTH=(\d+)$',area)[1])
        self.height=int(re.search(r'(?m)^HEIGHT=(\d+)$',area)[1])

    def raise_window(self):
        cli(self.env,'xdotool','windowraise',self.window)

    def text(self, term, other=None, footer=False):
        image=self.folder.parent/(self.role+'-probe.png')
        self.raise_window()
        cli(self.env,'magick','import','-window',self.window,str(image))
        tsv=cli(self.env,'tesseract',str(image),'stdout','-l','eng','--psm','11','tsv')
        words=[w for w in csv.DictReader(StringIO(tsv),delimiter='\t') if w['text']]
        for w,n in zip(words,words[1:]+[{'text':''}]):
            if w['text']!=term or (footer and int(w['top'])<self.height*0.8):
                continue
            if other is None or (n['text']==other and abs(int(n['top'])-int(w['top']))<11):
                return w

    def click(self, term, other=None, right=False, footer=False):
        self.raise_window()
        row=wait(term+' control',24,lambda:self.text(term,other,footer),[self.process])
        x=self.width-90 if right else int(row['left'])+int(row['width'])//2
        y=int(row['top'])+int(row['height'])//2
        cli(self.env,'xdotool','windowfocus',self.window)
        cli(self.env,'xdotool','mousemove','--window',self.window,str(x),str(y),'click','1')

    def key(self,*keys):
        cli(self.env,'xdotool','key',*keys)

    def enter(self,value):
        cli(self.env,'xdotool','type','--clearmodifiers','--',value)

    def capture(self,name):
        self.raise_window()
        cli(self.env,'magick','import','-window',self.window,str(evidence/name))

    def refresh_geometry(self):
        area=cli(self.env,'xdotool','getwindowgeometry','--shell',self.window)
        self.width=int(re.search(r'(?m)^WIDTH=(\d+)$',area)[1])
        self.height=int(re.search(r'(?m)^HEIGHT=(\d+)$',area)[1])

    def resize(self,width,height):
        cli(self.env,'xdotool','windowsize',self.window,str(width),str(height))
        time.sleep(0.8)
        self.refresh_geometry()

    def scroll_down(self,clicks=4):
        cli(self.env,'xdotool','windowfocus',self.window)
        for _ in range(clicks):
            cli(self.env,'xdotool','mousemove','--window',self.window,
                str(self.width//2),str(self.height//2),'click','5')
        time.sleep(0.6)

    def dump_ocr(self,name):
        image=self.folder.parent/(self.role+'-probe.png')
        self.raise_window()
        cli(self.env,'magick','import','-window',self.window,str(image))
        tsv=cli(self.env,'tesseract',str(image),'stdout','-l','eng','--psm','11','tsv')
        (evidence/(name+'.tsv')).write_text(tsv)
        self.capture(name+'.png')

    def click_footer_primary(self):
        # The primary footer button is white-on-green; Tesseract misses it.
        # The adjacent "Check installation" row gives the footer row position.
        self.raise_window()
        row=wait('footer row',24,lambda:self.text('Check',None,True),[self.process])
        x=self.width-90
        y=int(row['top'])+int(row['height'])//2
        cli(self.env,'xdotool','windowfocus',self.window)
        cli(self.env,'xdotool','mousemove','--window',self.window,str(x),str(y),'click','1')

    def open_advanced_map(self):
        self.click('Advanced','launch')
        self.resize(1400,900)
        self.dump_ocr('advanced-open')
        last=None
        for attempt in range(4):
            try:
                return self.click('Starting','mission',right=True)
            except TimeoutError as error:
                last=error
                self.scroll_down(4)
                self.dump_ocr('advanced-scroll-%d'%attempt)
        raise last


workspace=None
try:
    with lease.open('a') as lock, ExitStack() as stack:
        fcntl.flock(lock,fcntl.LOCK_EX)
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
            prefix='.codcoop-launcher-to-play-run31-retry.', dir='/mnt/daten')))
        (workspace / '.codcoop-qa-owned').write_text('CoDCoop candidate 31 launcher-to-play retry')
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
                                '--variant', 'sp_improved'], stdout=log, stderr=log, check=True, timeout=360)
            sealed = json.loads((folder / 'coop/install.json').read_bytes())
            assert sealed['runtime_lock_sha256'] == hashlib.sha256(expected_lock).hexdigest()
            config = folder / 'sp_improved/uoconfig.cfg'
            assert not config.exists()
            config.write_bytes((f'seta name "{name}"\n'
                                'seta r_mode "-1"\nseta r_mode_auto "0"\nseta r_fullscreen "0"\n'
                                'seta r_customwidth "1280"\nseta r_customheight "720"\n').encode('latin-1'))
            env = dict(os.environ, DISPLAY=xvfb(label, stack), WINEPREFIX=str(workspace/(label+'-prefix')),
                       WINEDEBUG='-all', WINEDLLOVERRIDES='ddraw=n,b;mscoree=;mshtml=', LIBGL_ALWAYS_SOFTWARE='1',
                       LP_NUM_THREADS='2', MESA_EXTENSION_MAX_YEAR='2003', CODCOOP_QA='1', CODCOOP_QA_NO_STEAM='1',
                       QT_QPA_PLATFORM='xcb', QT_SCALE_FACTOR='1')
            env.pop('XAUTHORITY', None)
            stack.callback(stop_wine, env)
            with (evidence / (label + '-wineboot.log')).open('wb') as out:
                subprocess.run(['wineboot', '-u'], env=env, stdout=out, stderr=out, check=True, timeout=180)
            env['XDG_CONFIG_HOME'] = str(workspace / (label+'-config'))
            env['XDG_CACHE_HOME'] = str(workspace / (label+'-cache'))
            worker_args[label] = folder, env


        host=LauncherUI('host',*worker_args['host'],stack,runner)
        guest=LauncherUI('guest',*worker_args['guest'],stack,runner)
        processes=[host.process,guest.process]
        host.open_advanced_map()
        host.enter('pathfinder')
        host.click_footer_primary()
        wait('host Pathfinder loaded',200,lambda:runtime(host.folder).get('map')=='pathfinder'
             and runtime(host.folder).get('render_ready'),processes)
        command(host.folder,'coopqastart')
        guest.click('Play','as',right=True)
        guest.key('End','Return')
        guest.click('Host','address',right=True)
        guest.enter('127.0.0.1:28960')
        guest.click_footer_primary()

        def joined():
            h,g=runtime(host.folder),runtime(guest.folder)
            if (h.get('map')==g.get('map')=='pathfinder' and h.get('live_players')==2
                    and g.get('joined') and all(r.get('render_ready') for r in (h,g))):
                return [h,g]

        report['session']=wait('guest joins Pathfinder',200,joined,processes)
        report['ui_actions']=['Starting mission','Start campaign','Join a game','Host address','Join campaign']
        for ui in (host,guest):
            ui.dump_ocr(ui.role+'-session')
        guest.click('Leave','session',footer=True)
        wait('guest stop removed session lock',45,lambda:not (guest.folder/'coop/session.lock').exists(),processes)
        host.click('Leave','session',footer=True)
        wait('host stop removed session lock',45,lambda:not (host.folder/'coop/session.lock').exists(),processes)
        report['gui_session_stop_verified']=True
        report['passed']=True
except Exception as error:
    report['error']=repr(error)
    raise
finally:
    report['temporary_removed']=workspace is not None and not workspace.exists()
    (evidence/'result.json').write_text(json.dumps(report,indent=2)+'\n')
