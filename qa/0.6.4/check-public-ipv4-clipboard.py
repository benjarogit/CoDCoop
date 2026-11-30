"""Check the exact packaged Linux launcher IPv4 copy control without retaining addresses."""
import csv
from hashlib import file_digest
from io import StringIO
from ipaddress import IPv4Address
import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import time

q=Path(__file__).resolve().parent
game=q/'suite-linux'
launcher=game/'coop/launcher/CoD-Coop-Launcher'
e=q/'evidence'
package=json.loads((e/'integrated-package-result.json').read_bytes())
with launcher.open('rb') as stream:
    digest=file_digest(stream,'sha256').hexdigest()
assert package['candidate']==31 and package['package_contents_verified']
assert digest==package['runtime']['linux']['launcher_sha256']
assert re.fullmatch(r':\d+',os.environ['DISPLAY'])


def cmd(*args, timeout=15):
    return subprocess.check_output(args, text=True, stderr=subprocess.DEVNULL,timeout=timeout)


def wait(label, predicate, timeout=30):
    deadline=time.monotonic()+timeout
    while time.monotonic()<deadline:
        try:
            result=predicate()
            if result:
                return result
        except subprocess.CalledProcessError:
            pass
        time.sleep(.35)
    raise TimeoutError(label)


with TemporaryDirectory(prefix='codcoop-public-ipv4-run31.') as temporary:
    root=Path(temporary)
    env=dict(os.environ, XDG_CONFIG_HOME=str(root/'config'), XDG_CACHE_HOME=str(root/'cache'),
             QT_QPA_PLATFORM='xcb', QT_SCALE_FACTOR='1')
    for key in ('SSL_CERT_FILE','SSL_CERT_DIR','QT_SCREEN_SCALE_FACTORS','WAYLAND_DISPLAY'):
        env.pop(key,None)
    with (root/'launcher.log').open('wb') as log:
        proc=subprocess.Popen([launcher,'--game',game,'--language','en','--settings-file',root/'launcher.ini'],
                              env=env,stdout=log,stderr=log)
        try:
            window=wait('packaged launcher window',
                        lambda: cmd('xdotool','search','--onlyvisible','--name','^Call of Duty Coop$').splitlines()[0])
            assert int(cmd('xdotool','getwindowpid',window))==proc.pid
            area=cmd('xdotool','getwindowgeometry','--shell',window)
            width=int(re.search(r'(?m)^WIDTH=(\d+)$',area)[1])
            cmd('xdotool','windowfocus',window)
            png=root/'window.png'

            def words():
                cmd('magick','import','-window',window,str(png))
                tsv=cmd('tesseract',str(png),'stdout','-l','eng','--psm','11','tsv')
                return [row for row in csv.DictReader(StringIO(tsv),delimiter='\t') if row['text']]

            def locate(term):
                return next((word for word in words() if word['text']==term),None)

            def click(row,x=None):
                center=int(row['top'])+int(row['height'])//2
                if x is None:
                    x=int(row['left'])+int(row['width'])//2
                cmd('xdotool','mousemove','--window',window,str(x),str(center),'click','1')

            label=wait('connection method selector',lambda:locate('Connection'))
            click(label,width-90)
            cmd('xdotool','key','End','Return')
            button=wait('Find and copy control after selecting public IPv4',lambda:locate('Find'))
            click(button)
            endpoint=wait('public IPv4 and port copied',lambda:cmd('xclip','-selection','clipboard','-o').strip(),18)
            address,sep,port=endpoint.rpartition(':')
            observed=IPv4Address(address)
            assert sep==':' and port=='28960' and observed.is_global and not observed.is_multicast
            independent=IPv4Address(cmd('curl','-4','-fsS','--max-time','8','https://api.ipify.org/').strip())
            assert observed==independent
        finally:
            if proc.poll() is None:
                proc.terminate()
                proc.wait(timeout=10)

result=dict(candidate=31,commit=package['commit'],launcher_sha256=digest,linux_appimage_sha256=
            package['artifacts']['Install-CoD-Coop-Linux-x86_64.AppImage']['sha256'],
            locale='en',lookup_action='Find and copy',port=28960,clipboard_matches_independent_client=True,
            uses_system_ca_default=True,address_retained=False,temporary_removed=not root.exists(),
            scope='Linux packaged launcher GUI with real HTTPS lookup on private Xvfb; no reachability or join test',
            passed=True)
(e/'packaged-linux-public-ipv4-clipboard31.json').write_text(json.dumps(result,indent=2)+'\n')
