"""Validate the complete file inventory shared by the release packagers."""

from pathlib import Path

from coop_suite import approved_localizations, localization_inventory, sha256


def staged_inventory(source, manifest, lock):
    """Return the file hashes for a staged suite, including approved locale files."""
    source = Path(source)
    allowed = approved_localizations(manifest)
    allowed.update({
        ('coop/languages/en/' + name).lower(): {item['sha256']}
        for name, item in localization_inventory(source).items()
    })
    locked = {name.lower(): digest for name, digest in lock['files'].items()}
    if len(locked) != len(lock['files']):
        raise ValueError('runtime lock contains case-ambiguous entries')
    allowed.update({name: {digest} for name, digest in locked.items()})
    allowed.setdefault('coop/variants.json', {lock['manifest_sha256']})

    entries = {}
    files = {}
    for path in source.rglob('*'):
        name = path.relative_to(source).as_posix()
        key = name.lower()
        if path.is_symlink() or not (path.is_dir() or path.is_file()):
            raise ValueError('staged suite must contain regular files and directories without symlinks: ' + name)
        if key in entries:
            raise ValueError('case-ambiguous staged entry: ' + name)
        entries[key] = name
        if path.is_dir():
            continue
        if key not in allowed and key != 'coop/runtime-lock.json':
            raise ValueError('unowned staged file: ' + name)
        files[key] = path

    missing = locked.keys() - files.keys()
    if missing:
        raise ValueError('staged locked file is missing: ' + sorted(missing)[0])

    report = {}
    for key, path in files.items():
        digest = sha256(path)
        if key in allowed and digest not in allowed[key]:
            raise ValueError('staged hash mismatch: ' + entries[key])
        report[entries[key]] = digest
    return report
