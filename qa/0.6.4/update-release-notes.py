import json
import os
from pathlib import Path
import subprocess
import tempfile

parent = '88e157c30703663e61dea74147d1c3755d43ede1'
ref = 'refs/heads/release/0.6.4-candidate31-release-notes'
notes = 'docs/release-0.6.4.md'
changelog = 'CHANGELOG.md'
paths = (notes, changelog)

def replace_once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)

def update(path, text):
    if path == notes:
        for anchor, paragraph in (
            ('- In setup, **Uninstall…**', '- To update, run the new setup on your existing game folder. Rolling back\n  restores the previous CoDCoop installation and keeps your saves and settings.\n'),
            ('- **Deinstallieren …**', '- Zum Aktualisieren wählst du im neuen Setup den vorhandenen Spielordner.\n  Beim Zurücknehmen stellt das Setup die vorige CoDCoop-Installation\n  wieder her. Deine Spielstände und Einstellungen bleiben erhalten.\n'),
            ('- Under Windows, campaigns', '- If a campaign using the United Offensive engine was interrupted, the\n  launcher shows a short notice and starts with your existing settings.\n'),
            ('- Unter Windows verarbeiten Kampagnen', '- Nach einem unterbrochenen Spiel mit der United-Offensive-Engine\n  zeigt der Launcher einen kurzen Hinweis und startet mit deinen\n  vorhandenen Einstellungen.\n'),
        ):
            text = replace_once(text, anchor, paragraph + anchor)
        for label, filename, anchor in (
            ('Update and rollback', 'setup.md', 'update-or-repair-codcoop'),
            ('Aktualisieren und Installation zurücknehmen', 'setup.de.md', 'codcoop-aktualisieren-oder-reparieren'),
        ):
            target = 'https://github.com/benjarogit/CoDCoop/blob/master/docs/' + filename
            text = replace_once(text, f'{target}) ·\n', f'{target}) ·\n[{label}]({target}#{anchor}) ·\n')
        return text
    for anchor, paragraph in (
        ('- **EN:** Windows setup explains', '- **EN:** Run setup on the existing game folder to update CoDCoop. Rollback\n  restores the previous installation and preserves your saves and settings.\n- **DE:** Wähle zum Aktualisieren den vorhandenen Spielordner im Setup.\n  Beim Zurücknehmen bleiben Spielstände und Einstellungen erhalten,\n  während die vorige CoDCoop-Installation wiederhergestellt wird.\n'),
        ('- **EN:** Starting a game through', '- **EN:** When a game using the United Offensive engine was interrupted,\n  the launcher shows a short notice and starts with your existing settings.\n- **DE:** Nach einem unterbrochenen Spiel mit der United-Offensive-Engine\n  zeigt der Launcher einen kurzen Hinweis und startet mit deinen\n  vorhandenen Einstellungen.\n'),
    ):
        text = replace_once(text, anchor, paragraph + anchor)
    return text

def git(*args, input=None, env=None):
    return subprocess.check_output(['git', *args], input=input, text=True, env=env).strip()

changed = {path: update(path, Path(path).read_text()) for path in paths}
with tempfile.TemporaryDirectory(prefix='codcoop-release-notes-') as directory:
    env = dict(os.environ, GIT_INDEX_FILE=str(Path(directory) / 'index'))
    git('read-tree', parent, env=env)
    for path in paths:
        before = subprocess.check_output(['git', 'show', f'{parent}:{path}'], text=True)
        blob = git('hash-object', '-w', '--stdin', input=update(path, before))
        git('update-index', '--cacheinfo', f'100644,{blob},{path}', env=env)
    git('diff', '--cached', '--check', parent, env=env)
    assert set(git('diff', '--cached', '--name-only', parent, env=env).splitlines()) == set(paths)
    commit = git('commit-tree', git('write-tree', env=env), '-p', parent, '-m',
                 'Document 0.6.4 update, rollback and startup recovery')
    git('update-ref', ref, commit, '0' * 40)
for path, contents in changed.items():
    Path(path).write_text(contents)
evidence = Path('run/qa-mainline064-run31/evidence/release-notes-source-commit.json')
evidence.write_text(json.dumps(dict(commit=commit, parent=parent, ref=ref, paths=paths), indent=2) + '\n')
print(commit)
