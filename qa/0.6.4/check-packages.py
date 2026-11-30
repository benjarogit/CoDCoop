import hashlib
import json
import sys
from pathlib import Path
from zipfile import ZipFile

qa = Path(__file__).resolve().parent
evidence = qa/'evidence'
baseline = qa.with_name('qa-mainline064-run22')/'evidence'
extraction = Path(sys.argv[1])
source_proof = json.loads((evidence/'yap-source-package.json').read_bytes())
installers = qa/'installers'


def read(name):
    return json.loads((evidence/name).read_text())


def digest(stream):
    return hashlib.file_digest(stream, 'sha256').hexdigest()


def shared(lock):
    return {key: value for key, value in lock['files'].items() if not key.startswith('coop/launcher/')}


linux = read('runtime-lock-linux.json')
windows = read('runtime-lock-windows.json')
assert linux['suite_version'] == windows['suite_version'] == '0.6.4'
assert linux['manifest_sha256'] == windows['manifest_sha256']
assert shared(linux) == shared(windows)
native = [row.split() for row in (baseline/'runtime-sha256.txt').read_text().splitlines()]
for sha, path in native:
    name = Path(path).name
    key = 'coop/suite-check.exe' if name == 'suite-check.exe' else name
    assert shared(windows)[key] == sha, key
app_content = extraction/'squashfs-root/usr/bin/CoDCoop-Setup/suite'
assert (app_content/'coop/runtime-lock.json').read_bytes() == (evidence/'runtime-lock-linux.json').read_bytes()
package_receipts = {'coop/variants.json', 'coop/runtime-lock.json'}
manifest_path = app_content/'coop/variants.json'
assert hashlib.sha256(manifest_path.read_bytes()).hexdigest() == linux['manifest_sha256']
manifest = json.loads(manifest_path.read_text())
assert all(not path.is_symlink() for path in app_content.rglob('*'))
actual = {path.relative_to(app_content).as_posix() for path in app_content.rglob('*') if path.is_file()}
approved_source = json.loads((extraction/'squashfs-root/bundled-suite.json').read_text())['source_files']
assert actual == approved_source.keys()
assert set(linux['files']) | package_receipts <= actual
additional = actual - set(linux['files']) - package_receipts
for path in additional:
    assert approved_source[path] in manifest['approved_localizations'].get(path, []), path
for path, sha in approved_source.items():
    with (app_content/path).open('rb') as f:
        assert digest(f) == sha, path
assert all(approved_source[path] == sha for path, sha in linux['files'].items())
setup = app_content.parent/'CoDCoop-Setup'
with setup.open('rb') as f:
    setup_matches_scaling = digest(f) == json.loads((baseline/'linux-setup-frozen-scaling.json').read_bytes())['setup_executable_sha256']

with ZipFile(installers/'Install-CoD-Coop-Windows-x86_64.zip') as archive:
    files = [member for member in archive.infolist() if not member.is_dir()]
    assert len({member.filename for member in files}) == len(files)
    expected_windows = {'Install-CoD-Coop.exe'} | {
        'suite/' + path for path in set(windows['files']) | package_receipts}
    actual_windows = {member.filename for member in files}
    assert expected_windows <= actual_windows
    additional_windows = actual_windows - expected_windows
    for member in additional_windows:
        assert member.startswith('suite/'), member
        with archive.open(member) as f:
            assert digest(f) in manifest['approved_localizations'].get(member[6:], []), member
    assert archive.read('suite/coop/runtime-lock.json') == (evidence/'runtime-lock-windows.json').read_bytes()
    assert hashlib.sha256(archive.read('suite/coop/variants.json')).hexdigest() == windows['manifest_sha256']
    for path, sha in windows['files'].items():
        with archive.open('suite/'+path) as f:
            assert digest(f) == sha, path
    with archive.open('Install-CoD-Coop.exe') as f:
        assert digest(f) == json.loads((installers/"Install-CoD-Coop.provenance.json").read_text())['setup_sha256']
report = {'suite_version': windows['suite_version'], 'linux_locked_files': len(linux['files']),
          'windows_locked_files': len(windows['files']), 'identical_shared_files': len(shared(windows)),
          'exact_runtime_digests_verified': True, 'archive_runtime_inventories_exact': True,
          'linux_approved_localizations_outside_lock': sorted(additional),
          'windows_approved_localizations_outside_lock': sorted(member[6:] for member in additional_windows),
          'linux_setup_matches_scaling_test': setup_matches_scaling}
def cache_file(name):
    path = Path(name)
    return '__pycache__' in path.parts or path.suffix.lower() in ('.pyc', '.pyo')

notice_paths = [
    path for directory in (app_content.parent/'licenses/python-distributions',
                           app_content/'coop/launcher/licenses/python-distributions')
    for path in directory.rglob('*')
]
assert notice_paths and not any(cache_file(path.relative_to(extraction)) for path in notice_paths)
assert not any('/licenses/python-distributions/' in name and cache_file(name)
               for name in actual_windows)
report['notice_collector_cache_files_absent'] = True
assert shared(windows)['plugins/yap/DDRAW.dll'] == source_proof['dll_sha256']
assert source_proof['archive_only_rebuild_verified']
with (installers/source_proof['archive']).open('rb') as f:
    assert digest(f) == source_proof['archive_sha256']
report.update(candidate=31, commit=read('source-commit.json')['commit'],
              yap_dll_sha256=source_proof['dll_sha256'],
              yap_source_archive_sha256=source_proof['archive_sha256'])
(evidence/'package-content.json').write_text(json.dumps(report, indent=2)+'\n')
