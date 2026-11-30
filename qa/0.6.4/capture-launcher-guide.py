from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import os
import struct
import subprocess

qa=Path(__file__).resolve().parent
evidence=qa/'evidence/launcher-guide-run2'
evidence.mkdir()
fixture=qa/'suite-linux'
launcher=fixture/'coop/launcher/CoD-Coop-Launcher'
digest=lambda data: hashlib.sha256(data).hexdigest()
graph=json.loads((qa/'evidence/launcher-linux-build.json').read_bytes())
assert graph['executable_sha256']==digest(launcher.read_bytes())
package=json.loads((qa/'evidence/integrated-package-result.json').read_bytes())
assert package['candidate']==31 and package['runtime']['linux']
lock=json.loads((qa/'evidence/runtime-lock-linux.json').read_bytes())
assert lock['files']['coop/launcher/CoD-Coop-Launcher']==graph['executable_sha256']
capture=r"""
set -eu
"$1" --game '/home/player/Games/Call of Duty' --language "$2" --settings-file "$3" &
launcher=$!
trap 'kill "$launcher" 2>/dev/null || true; wait "$launcher" 2>/dev/null || true' EXIT
for attempt in $(seq 1 60); do
    win=$(xdotool search --onlyvisible --name '^Call of Duty Coop$' 2>/dev/null | head -1)
    if test -n "$win"; then break; fi
    kill -0 "$launcher"
    sleep .3
done
test -n "$win"
sleep .7
xdotool getwindowgeometry "$win"
import -window "$win" "$4/coop-launcher-host-$2.png"
xdotool mousemove --window "$win" 703 342 click 1 key Home Down Return
xdotool windowsize "$win" 740 710
sleep .7
import -window "$win" "$4/coop-launcher-tailscale-$2.png"
xdotool windowsize "$win" 740 650
xdotool mousemove --window "$win" 703 342 click 1 key Home Return
sleep .3
xdotool mousemove --window "$win" 703 245 click 1 key End Return
sleep .7
import -window "$win" "$4/coop-launcher-join-$2.png"
"""
isolate=r"""
set -eu
ip link set lo up
ip address add 192.0.2.10/32 dev lo
ip route add default dev lo src 192.0.2.10
exec xvfb-run -a -s '-screen 0 1366x768x24 -nolisten tcp' bash -c "$@"
"""
report={'candidate':31,'scope':'Archive-verified Linux launcher host, join and Tailscale views on private Xvfb in an isolated network namespace',
        'launcher_sha256':graph['executable_sha256'],'source_graph_sha256':graph['source_graph_sha256'],'captures':{}}
with TemporaryDirectory(prefix='codcoop-launcher-guide31.') as directory:
    env=dict(os.environ,HOME=directory,XDG_CONFIG_HOME=directory+'/config',XDG_CACHE_HOME=directory+'/cache',
             QT_QPA_PLATFORM='xcb',QT_SCALE_FACTOR='1')
    for name in ('DISPLAY','WAYLAND_DISPLAY','XAUTHORITY','QT_SCREEN_SCALE_FACTORS'):
        env.pop(name,None)
    for locale in ('en','de'):
        settings=Path(directory)/f'{locale}.ini'
        settings.write_text('[General]\nhost=192.0.2.10:28960\n')
        test=subprocess.run(['unshare','-Urn','bash','-c',isolate,'launcher-isolation',
                             capture,'launcher-guide',str(launcher),locale,str(settings),str(evidence)],
                            cwd=directory,env=env,capture_output=True,text=True,timeout=45)
        (evidence/f'{locale}.log').write_text(test.stdout+test.stderr)
        test.check_returncode()
        for role in ('host','join','tailscale'):
            name=f'coop-launcher-{role}-{locale}.png'
            image=(evidence/name).read_bytes()
            assert image[:8]==b'\x89PNG\r\n\x1a\n' and image[12:16]==b'IHDR'
            size=struct.unpack('>II',image[16:24])
            assert size == (740, 710 if role == 'tailscale' else 650)
            report['captures'][name]={'sha256':digest(image),'pixels':size}
report['temporary_removed']=not Path(directory).exists()
(evidence/'result.json').write_text(json.dumps(report,indent=2)+'\n')
