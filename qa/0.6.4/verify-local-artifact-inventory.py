"""Verify the candidate files and their corresponding source without publishing."""
from hashlib import file_digest
from pathlib import Path
from subprocess import check_output
from zipfile import ZipFile
import json

q=Path(__file__).resolve().parent
e=q/'evidence'
d=q/'installers'
load=lambda path:json.loads((e/path).read_bytes())
package=load('integrated-package-result.json')
version=load('version-consistency.json')
source=load('yap-source-package.json')
rebuild=load('installer-rebuild.json')
assert package['candidate']==31 and package['package_contents_verified']
assert version['candidate_commit']==package['commit']==rebuild['commit'] and version['version']=='0.6.4'
assert {version['platforms'][p]['build'] for p in ('windows','linux')}=={'6822d3fc'}
assert rebuild['passed'] and rebuild['temporary_removed']
checks=dict(tuple(reversed(line.split())) for line in (d/'SHA256SUMS').read_text().splitlines())
names={
    'Install-CoD-Coop-Windows-x86_64.zip':'windows_player_package',
    'Install-CoD-Coop-Linux-x86_64.AppImage':'linux_player_package',
    'CoDUO-YAP-633d5517-source.zip':'corresponding_source',
    'Install-CoD-Coop.exe':'member_of_windows_package',
}
assert names.keys()==checks.keys()==package['artifacts'].keys()


def digest(path):
    with path.open('rb') as stream:
        return file_digest(stream,'sha256').hexdigest()


items={}
for filename, role in names.items():
    path=d/filename
    recorded=package['artifacts'][filename]
    assert path.is_file() and not path.is_symlink() and path.stat().st_size==recorded['bytes']
    value=digest(path)
    assert value==checks[filename]==recorded['sha256']
    items[filename]=dict(role=role,sha256=value,bytes=recorded['bytes'])

with ZipFile(d/'Install-CoD-Coop-Windows-x86_64.zip') as archive:
    assert archive.namelist().count('Install-CoD-Coop.exe')==1
    with archive.open('Install-CoD-Coop.exe') as member:
        assert file_digest(member,'sha256').hexdigest()==items['Install-CoD-Coop.exe']['sha256']
assert source['archive_sha256']==items['CoDUO-YAP-633d5517-source.zip']['sha256']
assert source['archive_only_rebuild_verified']
for os in ('windows','linux'):
    lock=load(f'runtime-lock-{os}.json')['files']
    assert lock['plugins/yap/DDRAW.dll']==source['dll_sha256']
    for filename, artifact in rebuild['platforms'][os]['artifacts'].items():
        assert artifact['byte_identical'] and artifact['repeat_sha256']==items[filename]['sha256']

guide=load('nameplate-guide-source-commit.json')['commit']
candidate=check_output(['git','merge-base',guide,package['commit']],text=True).strip()
assert candidate==package['commit'] and candidate!=guide
result=dict(candidate=31,version='0.6.4',source_commit=candidate,launcher_build='6822d3fc',
            tested_documentation_revision=guide,verification_file_sha256=digest(d/'SHA256SUMS'),
            artifacts=items,private_workdir_files=sorted(path.name for path in d.iterdir()
                                                       if path.name not in names and path.name!='SHA256SUMS'),
            scope='Internal inventory. The four recorded artifacts and SHA256SUMS were hashed. The standalone setup hash also matches the member of the Windows ZIP. No upload was attempted.',
            release_approval_pending=True)
(e/'candidate-artifact-inventory31.json').write_text(json.dumps(result,indent=2)+'\n')
print(result['source_commit'],len(items),result['private_workdir_files'])
