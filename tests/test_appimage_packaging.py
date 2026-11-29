"""Staged online payload packaging must not weaken full-install validation."""
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock
from zipfile import ZipFile
import test_coop_suite as fixtures
import package_appimage_suite as package

class AppImageSuiteTests(unittest.TestCase):
    def setUp(self):
        self.f=fixtures.SuiteTest('test_complete_seal_and_prepare');self.f.setUp();self.addCleanup(self.f.doCleanups)
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.destination=Path(self.temp.name)/'suite'
        (self.f.game/'Main/config.cfg').unlink()
        (self.f.game/'Main/save/autosave.svg').unlink()
        self.f.write('coop/launcher/CoD-Coop-Launcher',b'fixture Linux launcher')
        self.f.write('coop/languages/en/Main/localized_english_pak0.pk3',b'English')
        self.f.write('coop/languages/en/manifest.json',fixtures.suite.canonical({'schema':1,'language':'en','files':{'Main/localized_english_pak0.pk3':{'sha256':fixtures.suite.sha256(self.f.game/'Main/localized_english_pak0.pk3')}}}))
        lock=json.loads((self.f.game/'coop/runtime-lock.json').read_text())
        for name in ['coop/launcher/CoD-Coop-Launcher','coop/languages/en/manifest.json']:
            lock['files'][name]=fixtures.suite.sha256(self.f.game/name)
        for item in self.f.manifest['required']:
            lock['files'][item['path']]=fixtures.suite.sha256(self.f.game/item['path'])
        self.f.write('coop/runtime-lock.json',fixtures.suite.canonical(lock))

    def test_online_payload_keeps_only_reviewed_missing_base_as_requirement(self):
        path=self.f.game/'Main/pak0.pk3';path.unlink()
        lock=json.loads((self.f.game/'coop/runtime-lock.json').read_text());lock['files'].pop('Main/pak0.pk3')
        self.f.write('coop/runtime-lock.json',fixtures.suite.canonical(lock))
        report=package.embed_suite(self.f.game,self.destination)
        self.assertIn('Main/pak0.pk3',report['missing_base_packages'])
        self.assertEqual((self.destination/'coop/launcher/CoD-Coop-Launcher').read_bytes(),b'fixture Linux launcher')
        self.assertFalse((self.destination/'coop/install.json').exists())
        with self.assertRaises(ValueError):fixtures.suite.seal_installation(self.destination)

    def test_corrupt_owned_runtime_cannot_be_embedded(self):
        self.f.write('ddraw.dll',b'wrong')
        with self.assertRaises(ValueError):package.embed_suite(self.f.game,self.destination)
        self.assertFalse(self.destination.exists())

    def test_missing_mod_cannot_be_relabelled_as_online_base_download(self):
        name='UnitedFronts/ZUnitedFronts_1.1_beta.pk3';(self.f.game/name).unlink()
        lock=json.loads((self.f.game/'coop/runtime-lock.json').read_text());lock['files'].pop(name)
        self.f.write('coop/runtime-lock.json',fixtures.suite.canonical(lock))
        with self.assertRaisesRegex(ValueError,'missing required suite content'):
            package.embed_suite(self.f.game,self.destination)
        self.assertFalse(self.destination.exists())

    def test_unknown_gameplay_pk3_is_not_hidden_by_packaging(self):
        self.f.write('uo/unowned.pk3',b'foreign rules')
        with self.assertRaisesRegex(ValueError,'unowned staged file'):
            package.embed_suite(self.f.game,self.destination)
        self.assertFalse(self.destination.exists())

    def test_reviewed_visual_patch_is_required_in_online_payload_too(self):
        name='Main/zzz_patch.pk3';(self.f.game/name).unlink()
        lock=json.loads((self.f.game/'coop/runtime-lock.json').read_text());lock['files'].pop(name)
        self.f.write('coop/runtime-lock.json',fixtures.suite.canonical(lock))
        with self.assertRaisesRegex(ValueError,'missing required suite content'):
            package.embed_suite(self.f.game,self.destination)
        self.assertFalse(self.destination.exists())

    def test_private_configuration_cannot_be_copied_into_either_package(self):
        self.f.write('Main/config.cfg', b'private player settings')
        with self.assertRaisesRegex(ValueError, 'unowned staged file'):
            package.embed_suite(self.f.game,self.destination)
        self.assertFalse(self.destination.exists())

        windows, _, output, args = self.windows_packager_fixture()
        error = io.StringIO()
        with contextlib.redirect_stderr(error), self.assertRaises(SystemExit):
            windows.main(args)
        self.assertIn('unowned staged file', error.getvalue())
        self.assertFalse(output.exists())

        (self.f.game/'Main/config.cfg').unlink()
        windows.main(args)
        with ZipFile(output) as archive:
            self.assertIn('suite/coop/runtime-lock.json', archive.namelist())
            self.assertIn('suite/Main/localized_english_pak0.pk3', archive.namelist())
            self.assertNotIn('suite/Main/config.cfg', archive.namelist())

    def windows_packager_fixture(self):
        spec = importlib.util.spec_from_file_location(
            'package_windows', fixtures.ROOT / 'tools/package-windows.py')
        windows = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(windows)
        installer = self.destination.with_name('installer.exe')
        installer.write_bytes(b'fixture installer')
        output = self.destination.with_suffix('.zip')
        launcher = 'coop/launcher/CoD-Coop-Launcher.exe'
        self.f.write(launcher, b'fixture Windows launcher')
        lock = json.loads((self.f.game/'coop/runtime-lock.json').read_text())
        lock['files'][launcher] = fixtures.suite.sha256(self.f.game/launcher)
        self.f.write('coop/runtime-lock.json', fixtures.suite.canonical(lock))
        args = ['--installer', str(installer), '--suite', str(self.f.game), '--output', str(output)]
        return windows, installer, output, args

    def test_windows_zip_bytes_do_not_depend_on_source_file_timestamps(self):
        windows, installer, output, args = self.windows_packager_fixture()
        windows.main(args)
        first = output.read_bytes()
        output.unlink()
        timestamp = (1700000000, 1700000000)
        os.utime(installer, timestamp)
        for path in self.f.game.rglob('*'):
            if path.is_file():
                os.utime(path, timestamp)
        windows.main(args)
        self.assertEqual(output.read_bytes(), first)

    def test_windows_zip_discards_changed_file_after_inventory_validation(self):
        windows, _, output, args = self.windows_packager_fixture()
        validate = windows.staged_inventory

        def mutate_after_validation(*params):
            inventory = validate(*params)
            self.f.write('ddraw.dll', b'changed runtime')
            return inventory

        with mock.patch.object(windows, 'staged_inventory', side_effect=mutate_after_validation):
            with self.assertRaisesRegex(ValueError, 'source changed during Windows packaging: suite/ddraw.dll'):
                windows.main(args)
        self.assertFalse(output.exists())

    def test_appimage_copies_only_files_seen_in_the_validated_inventory(self):
        validate = package.staged_inventory

        def stage_changes_after_validation(*args):
            inventory = validate(*args)
            self.f.write('Main/config.cfg', b'private player settings')
            return inventory

        with mock.patch.object(package, 'staged_inventory', side_effect=stage_changes_after_validation):
            report = package.embed_suite(self.f.game, self.destination)
        self.assertNotIn('Main/config.cfg', report['source_files'])
        self.assertFalse((self.destination/'Main/config.cfg').exists())

    def test_appimage_report_does_not_depend_on_inventory_order(self):
        first = self.destination.with_name('first.json')
        second = self.destination.with_name('second.json')
        args = ['--source', str(self.f.game)]
        package.main([*args, '--destination', str(self.destination), '--report', str(first)])
        inventory = package.staged_inventory

        def reverse_inventory(*params):
            return dict(reversed(tuple(inventory(*params).items())))

        second_suite = self.destination.with_name('second-suite')
        with mock.patch.object(package, 'staged_inventory', side_effect=reverse_inventory):
            package.main([*args, '--destination', str(second_suite), '--report', str(second)])
        self.assertEqual(first.read_bytes(), second.read_bytes())

    def test_unowned_symlink_cannot_copy_external_files_into_artifact(self):
        outside=Path(self.temp.name)/'private.txt';outside.write_text('outside source')
        (self.f.game/'unowned.txt').symlink_to(outside)
        with self.assertRaisesRegex(ValueError,'symlinks'):
            package.embed_suite(self.f.game,self.destination)
        self.assertFalse(self.destination.exists())

if __name__=='__main__':unittest.main()
