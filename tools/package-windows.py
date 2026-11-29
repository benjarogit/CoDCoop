#!/usr/bin/env python3
"""Build the Windows release ZIP in the layout the installer discovers."""

import argparse
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from coop_suite import load_manifest, read_lock, sha256 as file_sha256
from package_inventory import staged_inventory


def write_member(archive, source, name, expected):
    member = ZipInfo(name, (2000, 1, 1, 0, 0, 0))
    member.create_system = 3
    member.external_attr = (0o100755 if name.lower().endswith('.exe') else 0o100644) << 16
    member.compress_type = ZIP_DEFLATED
    member.file_size = source.stat().st_size
    # Python 3.13 exposed the compression level on streaming ZIP entries.
    if hasattr(member, 'compress_level'):
        member.compress_level = 1
    else:
        member._compresslevel = 1

    digest = sha256()
    with source.open('rb') as payload, archive.open(member, 'w') as destination:
        for block in iter(lambda: payload.read(1024 * 1024), b''):
            destination.write(block)
            digest.update(block)
    if digest.hexdigest() != expected:
        raise ValueError('source changed during Windows packaging: ' + name)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--installer', type=Path, required=True)
    parser.add_argument('--suite', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args(argv)

    suite = args.suite.resolve()
    output = args.output.resolve()
    if not args.installer.is_file():
        parser.error('--installer must be a file')
    for required in ('coop/variants.json', 'coop/runtime-lock.json',
                     'coop/launcher/CoD-Coop-Launcher.exe'):
        if not (suite / required).is_file():
            parser.error(f'Windows suite is missing {required}')
    if output.is_relative_to(suite):
        parser.error('--output must be outside the staged suite')

    try:
        manifest, manifest_hash = load_manifest(suite)
        lock = read_lock(suite, manifest, manifest_hash)
        inventory = staged_inventory(suite, manifest, lock)
        installer_digest = file_sha256(args.installer)
    except (ValueError, OSError) as error:
        parser.error(str(error))

    destination = output.open('xb')
    try:
        with destination, ZipFile(destination, 'w') as archive:
            write_member(archive, args.installer, 'Install-CoD-Coop.exe', installer_digest)
            for entry, digest in sorted(inventory.items()):
                write_member(archive, suite / entry, 'suite/' + entry, digest)
    except BaseException:
        output.unlink()
        raise


if __name__ == '__main__':
    main()
