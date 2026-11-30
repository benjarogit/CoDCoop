import hashlib
import json
import os
from pathlib import Path
import struct
import subprocess
from tempfile import TemporaryDirectory

qa = Path(__file__).resolve().parent
evidence = qa / 'evidence/linux-launcher-scaling'
evidence.mkdir()
game = qa / 'suite-linux'
assert json.loads((game/'coop/runtime-lock.json').read_bytes()) == json.loads((qa/'evidence/runtime-lock-linux.json').read_bytes())
assert not (game / 'coop/session.lock').exists()
launcher = game / 'coop/launcher/CoD-Coop-Launcher'
graph = json.loads((qa / 'evidence/launcher-linux-build.json').read_bytes())
digest = hashlib.sha256(launcher.read_bytes()).hexdigest()
assert digest == graph['executable_sha256']
package = json.loads((qa / 'evidence/integrated-package-result.json').read_bytes())
assert package['candidate'] == 31 and package['runtime']['linux']['launcher_sha256'] == digest
cases = (
    (1024, 768, 2, 'de'), (1280, 720, 1.5, 'en'),
    (1366, 768, 1, 'en'), (1366, 768, 2, 'de'),
    (1920, 1080, 1, 'de'), (2560, 1440, 1.25, 'en'),
    (3840, 2160, 2, 'en'), (5120, 1440, 2, 'de'),
)
result = {'candidate':31, 'launcher_sha256':digest, 'source_graph_sha256':graph['source_graph_sha256'],
          'scope':'Exact packaged launcher window snapshot on private Xvfb at configured Qt scale', 'runs':[]}
with TemporaryDirectory(prefix='codcoop-launcher-scale31-') as directory:
    temp = Path(directory)
    for width, height, scale, language in cases:
        tag = f'{width}x{height}-{scale}-{language}'
        path = evidence / (tag + '.png')
        env = {key:value for key,value in os.environ.items()
               if key not in ('DISPLAY','WAYLAND_DISPLAY','XAUTHORITY','QT_QPA_PLATFORM','QT_SCREEN_SCALE_FACTORS')}
        env.update(QT_QPA_PLATFORM='xcb', QT_SCALE_FACTOR=str(scale),
                   XDG_CONFIG_HOME=str(temp/'config'), XDG_CACHE_HOME=str(temp/'cache'))
        with (evidence / (tag + '.log')).open('wb') as log:
            subprocess.run(['xvfb-run','-a','-s',f'-screen 0 {width}x{height}x24 -nolisten tcp',
                            str(launcher),'--game',str(game),'--language',language,
                            '--settings-file',str(temp/(tag+'.ini')),'--smoke-screenshot',str(path)],
                           env=env,stdout=log,stderr=log,check=True,timeout=35)
        raw = path.read_bytes()
        assert raw[:8] == b'\x89PNG\r\n\x1a\n' and raw[12:16] == b'IHDR'
        pixels = struct.unpack('>II', raw[16:24])
        assert 0 < pixels[0] <= width and 0 < pixels[1] <= height
        result['runs'].append({'display':[width,height],'qt_scale':scale,'locale':language,
                               'client_pixels':pixels,'screenshot':path.name,
                               'sha256':hashlib.sha256(raw).hexdigest()})
result['all_geometry_checks_passed'] = True
result['temporary_removed'] = not temp.exists()
(evidence/'result.json').write_text(json.dumps(result, indent=2)+'\n')
