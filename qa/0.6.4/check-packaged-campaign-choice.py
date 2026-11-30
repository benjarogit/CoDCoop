"""Verify the candidate's first-launch campaign UI in both languages."""
from hashlib import file_digest
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

qa = Path(__file__).resolve().parent
evidence = qa / 'evidence' / 'packaged-campaign-choice-run3'
evidence.mkdir()
game = qa / 'suite-linux'
launcher = game / 'coop/launcher/CoD-Coop-Launcher'
package = json.loads((qa / 'evidence/integrated-package-result.json').read_bytes())
with launcher.open('rb') as handle:
    digest = file_digest(handle, 'sha256').hexdigest()
assert package['candidate'] == 31 and package['runtime']['linux']['launcher_sha256'] == digest

capture = r'''
set -eu
"$1" --game '/home/player/Games/Call of Duty' --language "$2" --settings-file "$3" &
pid=$!
trap 'kill "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true' EXIT
win=$(timeout 14 xdotool search --sync --onlyvisible --name '^Call of Duty Coop$' | head -1)
test -n "$win"
sleep .5
import -window "$win" "$4/initial-$2.png"
xdotool windowsize "$win" 740 732
xdotool mousemove --window "$win" 110 458 click 1
sleep .4
import -window "$win" "$4/advanced-$2.png"
xdotool mousemove --window "$win" 703 508 click 1
sleep .4
import -window root "$4/choices-$2.png"
xdotool key Escape
'''
isolate = r'''
set -eu
ip link set lo up
ip address add 192.0.2.10/32 dev lo
ip route add default dev lo src 192.0.2.10
exec xvfb-run -a -s '-screen 0 1366x768x24 -nolisten tcp' bash -c "$@"
'''
report = {'commit': package['commit'], 'launcher_sha256': digest,
          'scope': 'Exact Linux launcher started without a variant, private Xvfb, fresh preferences',
          'checks': {}, 'passed': False}
try:
    with TemporaryDirectory(prefix='codcoop-campaign-choice-') as directory:
        env = dict(os.environ, HOME=directory, XDG_CONFIG_HOME=directory+'/config',
                   XDG_CACHE_HOME=directory+'/cache', QT_QPA_PLATFORM='xcb', QT_SCALE_FACTOR='1')
        for name in ('DISPLAY', 'WAYLAND_DISPLAY', 'XAUTHORITY', 'QT_SCREEN_SCALE_FACTORS'):
            env.pop(name, None)
        for locale, language, chapter, campaign in (
            ('en', 'eng', 'Campaign chapter', 'CoDCoop campaign'),
            ('de', 'deu', 'Kampagnenabschnitt', 'CoDCoop-Kampagne'),
        ):
            command = ['unshare', '-Urn', 'bash', '-c', isolate, 'launcher-isolation', capture,
                       'campaign-choice', str(launcher), locale, str(Path(directory)/f'{locale}.ini'), str(evidence)]
            with (evidence / f'{locale}.log').open('wb') as log:
                subprocess.run(command, cwd=directory, env=env, stdout=log, stderr=log, check=True, timeout=27)
            visible = {}
            for name in ('initial', 'advanced', 'choices'):
                image = evidence / f'{name}-{locale}.png'
                layout = '11'
                if name == 'choices':
                    image = evidence / f'popup-{locale}.png'
                    left = 175 if locale == 'de' else 200
                    subprocess.run(['magick', str(evidence / f'choices-{locale}.png'),
                                    '-crop', f'500x42+{left}+530', '+repage', '-resize', '200%', str(image)], check=True)
                    layout = '6'
                output = subprocess.check_output(['tesseract', str(image), 'stdout',
                                                  '-l', language, '--psm', layout],
                                                 text=True, stderr=subprocess.DEVNULL)
                visible[name] = ' '.join(output.split())
                (evidence / f'{name}-{locale}.txt').write_text(output)
            assert campaign in visible['initial']
            assert 'SP Improved 1.5' in visible['initial'] and 'United Offensive' in visible['initial']
            assert chapter not in visible['initial'] and chapter in visible['advanced']
            assert visible['choices'] == campaign + ' United Fronts', visible['choices']
            report['checks'][locale] = {'default_campaign': campaign, 'fallback_entry': 'United Fronts',
                                        'chapter_visible_only_after_expanding': True}
    report['passed'] = True
finally:
    (evidence/'result.json').write_text(json.dumps(report, indent=2) + '\n')
