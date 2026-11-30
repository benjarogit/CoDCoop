import importlib.util
from importlib.metadata import PackageNotFoundError
from pathlib import Path, PurePosixPath
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('launcher_builder', Path(__file__).resolve().parents[1] / 'tools/build-launcher.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class LauncherPackagingTests(unittest.TestCase):
    def test_distribution_notices_exclude_python_bytecode(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'third_party/gui').mkdir(parents=True)
            files = {
                'packaging/licenses/LICENSE.txt': b'license text',
                'packaging.dist-info/licenses/COPYING': b'copying text',
                'packaging/licenses/__pycache__/_spdx.cpython-310.pyc': b'cache',
                'packaging/licenses/legacy.PYO': b'cache',
            }
            for name, content in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)

            def distribution(name):
                if name != 'packaging':
                    raise PackageNotFoundError(name)
                return SimpleNamespace(
                    files=list(map(PurePosixPath, files)), metadata={}, version='1',
                    locate_file=lambda relative: root / relative,
                )

            qt_core = SimpleNamespace(qVersion=lambda: 'fixture')
            bundle = root / 'bundle'
            with (
                patch.dict(sys.modules, {'PySide6.QtCore': qt_core}),
                patch.object(builder.importlib.metadata, 'distribution', distribution),
                patch.object(builder.shutil, 'which', return_value=None),
            ):
                builder.collect_notices(root, bundle)

            notices = bundle / 'licenses/python-distributions/packaging'
            collected = {path.relative_to(notices).as_posix(): path.read_bytes()
                         for path in notices.rglob('*') if path.is_file()}
            self.assertEqual(collected, {
                'packaging/licenses/LICENSE.txt': b'license text',
                'packaging.dist-info/licenses/COPYING': b'copying text',
            })

    def test_dpkg_owner_suffix_cannot_reach_installer_payload_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            bad = root / 'licenses/linux-packages/libbz2-1.0:amd64'
            # Windows cannot create the Linux path that the validator must reject.
            with patch.object(type(root), 'rglob', return_value=iter([bad])):
                with self.assertRaisesRegex(ValueError, 'unsafe installation path'):
                    builder.validate_bundle_paths(root)
            good = bad.with_name('libbz2-1.0_amd64')
            good.mkdir(parents=True)
            (good / 'copyright').write_text('fixture copyright')
            builder.validate_bundle_paths(root)
