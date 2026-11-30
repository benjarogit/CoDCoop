"""Installer regression tests: payload preservation, rollback and pinned resume."""
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock
import zipfile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('installer', ROOT / 'tools/install-linux.py')
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)

LAUNCHER_NAME = 'CoD-Coop-Launcher.exe' if os.name == 'nt' else 'CoD-Coop-Launcher'


class WindowsSetupResourceTests(unittest.TestCase):
    def test_staged_resource_pin_is_verified_before_compiling(self):
        import sys
        from coop_suite import RUNTIME, sha256

        spec = importlib.util.spec_from_file_location('build_installer', ROOT / 'tools/build-installer.py')
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            game = root / 'staged'
            (game / 'coop').mkdir(parents=True)
            manifest = game / 'coop/variants.json'
            manifest.write_text(json.dumps({'schema': 1, 'suite_version': '0.6.4'}))
            exe = game / 'CoDSP.exe'
            exe.write_bytes(b'approved executable')
            resources = {name: '0' * 64 for name in RUNTIME}
            resources['CoDSP.exe'] = sha256(exe)
            lock = game / 'coop/runtime-lock.json'
            lock.write_text(json.dumps({'suite_version': '0.6.4', 'manifest_sha256': sha256(manifest),
                                        'files': resources}))
            self.assertEqual(builder.read_resource_pins(game, staged=True), (sha256(manifest), resources))
            with self.assertRaises(FileNotFoundError):
                builder.read_resource_pins(game, staged=False)

            exe.write_bytes(b'modified executable')
            args = ['build-installer.py', '--from-staged-suite', '--game-source', str(game)]
            with mock.patch.object(sys, 'argv', args), mock.patch.object(builder, 'ROOT', root), \
                    mock.patch.object(builder.subprocess, 'run') as compile_setup, \
                    mock.patch('sys.stderr', new_callable=io.StringIO) as errors:
                with self.assertRaises(SystemExit) as failure:
                    builder.main()
                self.assertEqual(failure.exception.code, 1)
                self.assertIn('resource does not match its source record: CoDSP.exe', errors.getvalue())
                compile_setup.assert_not_called()
            self.assertFalse((root / 'build').exists())

    def test_installed_resource_record_accepts_an_older_protocol(self):
        from coop_suite import sha256

        spec = importlib.util.spec_from_file_location('build_installer', ROOT / 'tools/build-installer.py')
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        with tempfile.TemporaryDirectory() as temp:
            game = Path(temp)
            (game / 'coop').mkdir()
            manifest = game / 'coop/variants.json'
            manifest.write_text(json.dumps({'schema': 1, 'suite_version': '0.6.3', 'protocol': 1}))
            receipt = game / 'coop/install.json'
            files = {'CoDSP.exe': 'a' * 64}
            receipt.write_text(json.dumps({'suite_version': '0.6.3', 'manifest_sha256': sha256(manifest),
                                           'files': files}))
            self.assertEqual(builder.read_resource_pins(game, staged=False), (sha256(manifest), files))


class Response(io.BytesIO):
    def __init__(self, content, status=200, headers=None):
        super().__init__(content)
        self.status = status
        self.headers = headers or {}


class DiscoveryTests(unittest.TestCase):
    @staticmethod
    def make_game(path, executable='CoDSP.exe'):
        main = path / 'mAiN'
        main.mkdir(parents=True)
        (path / executable).write_bytes(b'fixture')
        (main / 'PAK0.PK3').write_bytes(b'base data')
        return path

    def test_configure_applies_resolution_to_all_uo_campaign_profiles(self):
        with tempfile.TemporaryDirectory() as temp:
            game = self.make_game(Path(temp))
            for folder in ('uo', 'sp_improved', 'UnitedFronts'):
                profile = game / folder / 'uoconfig.cfg'
                profile.parent.mkdir()
                profile.write_text('seta r_mode_auto "1"\nseta coop_mesa_resolution "1920x1080:1280x720"\nseta sensitivity "3"\n')
            installer.write_settings(str(game), {
                'name': 'Player', 'resolution': '3440x1440', 'fullscreen': True,
                'fov': 112, 'quality': 'hoch',
            }, False)
            for folder in ('uo', 'sp_improved', 'UnitedFronts'):
                with self.subTest(folder=folder):
                    profile = (game / folder / 'uoconfig.cfg').read_text()
                    self.assertIn('seta r_customwidth "3440"', profile)
                    self.assertIn('seta r_customheight "1440"', profile)
                    self.assertIn('seta r_mode_auto "0"', profile)
                    self.assertIn('seta coop_mesa_resolution "0"', profile)
                    self.assertIn('seta sensitivity "3"', profile)

    def test_setup_validates_the_legacy_player_name_before_writing(self):
        for name in ('Jäger', 'Müller', 'François', 'a' * 31):
            with self.subTest(name=name):
                self.assertTrue(installer.valid_config_player_name(name))
        for name in ('', ' \xa0 ', 'Łukasz', 'Алексей', '山田太郎', '김민수',
                     'a' * 32, 'bad\nname', 'bad\x7fname', 'bad;name',
                     'bad"name', 'bad\\name', 'bad^name'):
            with self.subTest(name=name):
                self.assertFalse(installer.valid_config_player_name(name))
        with mock.patch.dict(os.environ, {'USER': '山田太郎'}):
            self.assertEqual(installer.default_config_player_name(), 'Player')

    def test_config_encoding_failure_leaves_existing_bytes_and_legacy_punctuation(self):
        with tempfile.TemporaryDirectory() as temp:
            config = Path(temp) / 'config.cfg'
            original = b'seta name "M\xfcller"\r\nseta alias "word\x85more"\r\n'
            config.write_bytes(original)
            with self.assertRaises(UnicodeEncodeError):
                installer.set_cvars(config, {'name': '山田太郎'}, False)
            self.assertEqual(config.read_bytes(), original)
            installer.set_cvars(config, {'name': 'François'}, False)
            self.assertEqual(config.read_bytes(), b'seta name "Fran\xe7ois"\r\nseta alias "word\x85more"\r\n')

    def test_discovery_labels_valid_games_by_source(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            home = root / 'home'
            steam_apps = home / '.local/share/Steam/steamapps'
            steam_apps.mkdir(parents=True)
            library = root / 'External Steam Library'
            (steam_apps / 'libraryfolders.vdf').write_text(f'"path" "{library}"\n')
            library_apps = library / 'steamapps'
            steam = self.make_game(library_apps / 'common' / 'Owned CoD')
            (library_apps / 'appmanifest_2620.acf').write_text('"installdir" "Owned CoD"\n')

            config = root / 'config/net.ankergames.launcher'
            config.mkdir(parents=True)
            custom = root / 'Another Disk'
            anker = self.make_game(custom / 'AnkerGames/Games/Call of Duty (2003)-3278/Call of Duty')
            downloads = root / 'Downloads Disk'
            recent = self.make_game(downloads / 'AnkerGames/Games/Call of Duty (2003)-3278')
            earlier = root / 'Old Downloads Disk'
            moved = self.make_game(earlier / 'AnkerGames/Games/Call of Duty (2003)-3278')
            (config / 'preferences.json').write_text(json.dumps({
                'library_root': str(custom), 'downloads_root': str(downloads),
                'earlier_downloads_roots': [str(earlier), 'invalid-relative-root'],
            }))
            registered = self.make_game(root / 'Registered CoD')
            (config / 'library.json').write_text(json.dumps({'games': {
                'registered': {'root': str(registered)},
                'duplicate': {'root': str(anker.parent)},
            }}))
            standalone = self.make_game(home / 'Games/Call of Duty')
            with mock.patch.object(Path, 'home', return_value=home), \
                    mock.patch.object(Path, 'cwd', return_value=root), \
                    mock.patch.dict(os.environ, {'XDG_DATA_HOME': str(home / '.local/share'),
                                                 'XDG_CONFIG_HOME': str(config.parent)}):
                detected = installer.discover_installations()
                self.assertTrue(detected['Steam'])
                self.assertTrue(detected['AnkerGames'])
                self.assertEqual({item['path']: item['kind'] for item in detected['games']},
                                 {str(steam): 'Steam', str(anker): 'AnkerGames',
                                  str(recent): 'AnkerGames', str(moved): 'AnkerGames',
                                  str(registered): 'AnkerGames', str(standalone): 'portable'})
                self.assertEqual(installer.installation_info(anker)['kind'], 'AnkerGames')

    def test_manual_selection_requires_original_game_data(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            multiplayer_only = self.make_game(root / 'mp', 'CoDMP.exe')
            self.assertIsNone(installer.resolve_game_folder(multiplayer_only))
            (multiplayer_only / 'CoDSP.exe').mkdir()
            self.assertIsNone(installer.resolve_game_folder(multiplayer_only))
            game = self.make_game(root / 'Wrapper/Call of Duty', 'codsp.EXE')
            self.assertEqual(installer.resolve_game_folder(game.parent), game)
            self.assertEqual(installer.resolve_game_folder(game), game)
            (game / 'mAiN/PAK0.PK3').unlink()
            self.assertIsNone(installer.resolve_game_folder(game))


class InstallerTests(unittest.TestCase):
    def test_same_size_file_is_replaced_and_rollback_restores_original(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            game = root / 'game'
            game.mkdir()
            (game / 'ddraw.dll').write_bytes(b'OLD!')
            source = root / 'new.dll'
            source.write_bytes(b'NEW!')
            tx = installer.InstallTransaction(game)
            tx.copy(source, 'ddraw.dll')
            self.assertEqual((game / 'ddraw.dll').read_bytes(), b'NEW!')
            tx.copy(source, 'new.dll')
            tx.rollback()
            self.assertEqual((game / 'ddraw.dll').read_bytes(), b'OLD!')
            self.assertFalse((game / 'new.dll').exists())
            self.assertEqual(json.loads((tx.root / 'journal.json').read_text())['state'], 'rolled-back')

    def test_completed_transaction_can_be_rolled_back_later(self):
        for legacy in (False, True):
            with self.subTest(legacy=legacy), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                (root / 'ddraw.dll').write_bytes(b'OLD')
                source = root / 'payload'
                source.write_bytes(b'NEW')
                tx = installer.InstallTransaction(root)
                tx.copy(source, 'ddraw.dll')
                tx.complete()
                if legacy:
                    journal = tx.root / 'journal.json'
                    journal.write_text(json.dumps({'entries': tx.entries, 'state': 'complete'}))
                installer.rollback_installation(root)
                self.assertEqual((root / 'ddraw.dll').read_bytes(), b'OLD')

    def test_each_completed_transaction_records_before_and_after_digests(self):
        with tempfile.TemporaryDirectory() as tmp:
            game = Path(tmp)
            name = 'managed.dll'
            personal = 'Main/config.cfg'
            (game / name).write_bytes(b'original')
            (game / 'Main').mkdir()
            (game / personal).write_bytes(b'player config')

            first = installer.InstallTransaction(game)
            first.remember(name).write_bytes(b'installed')
            first.remember(personal).write_bytes(b'configured player')
            first.complete()
            second = installer.InstallTransaction(game)
            second.remember(name).unlink()
            second.remember('new.dll').write_bytes(b'new runtime')
            second.complete()

            self.assertNotEqual(first.root, second.root)
            receipts = [json.loads((tx.root / 'journal.json').read_text()) for tx in (first, second)]
            self.assertLess(receipts[0]['started_ns'], receipts[1]['started_ns'])
            self.assertEqual(receipts[0]['before_sha256'], {name: hashlib.sha256(b'original').hexdigest()})
            self.assertEqual(receipts[0]['applied_sha256'], {name: hashlib.sha256(b'installed').hexdigest()})
            self.assertEqual(receipts[1]['before_sha256'],
                             {name: receipts[0]['applied_sha256'][name], 'new.dll': None})
            self.assertEqual(receipts[1]['applied_sha256'],
                             {name: None, 'new.dll': hashlib.sha256(b'new runtime').hexdigest()})

    def test_uninstall_checks_both_updates_and_restores_original_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            game = root / 'game'
            (game / 'Main/save').mkdir(parents=True)
            (game / 'CoDSP.exe').write_bytes(b'original game')
            runtime = game / 'runtime.dll'
            runtime.write_bytes(b'original runtime')
            config = game / 'Main/config.cfg'
            save = game / 'Main/save/recent.svg'
            config.write_bytes(b'original config')
            save.write_bytes(b'save')

            first = installer.InstallTransaction(game)
            first.remember('runtime.dll').write_bytes(b'first runtime')
            first.remember('first.dll').write_bytes(b'first only')
            first.remember('Main/config.cfg').write_bytes(b'configured player')
            first.remember('Start-CoD-Coop.sh').write_text('#!/bin/sh\n')
            first.complete()
            second = installer.InstallTransaction(game)
            second.remember('runtime.dll').write_bytes(b'updated runtime')
            second.remember('first.dll').unlink()
            second.remember('second.dll').write_bytes(b'second only')
            second.complete()
            config.write_bytes(b'latest personal config')

            data = root / 'data'
            with mock.patch.dict(os.environ, {'XDG_DATA_HOME': str(data)}):
                installer.update_application_menu(game)
                args = ['--game', str(game), '--uninstall']
                self.assertEqual(installer.suite_main(args + ['--dry-run']), 0)
                self.assertEqual(runtime.read_bytes(), b'updated runtime')
                self.assertEqual(installer.suite_main(args), 0)

            self.assertEqual(runtime.read_bytes(), b'original runtime')
            self.assertEqual(config.read_bytes(), b'latest personal config')
            self.assertEqual(save.read_bytes(), b'save')
            self.assertEqual((game / 'CoDSP.exe').read_bytes(), b'original game')
            for name in ('first.dll', 'second.dll', 'Start-CoD-Coop.sh'):
                self.assertFalse((game / name).exists())
            self.assertFalse((data / 'applications/codcoop.desktop').exists())
            self.assertFalse((data / 'icons/hicolor/256x256/apps/codcoop.png').exists())
            for tx in (first, second):
                self.assertEqual(json.loads((tx.root / 'journal.json').read_text())['state'], 'uninstalled')

    def test_uninstall_rejects_edits_between_updates_before_removing_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            game = Path(tmp)
            first = installer.InstallTransaction(game)
            runtime = first.remember('runtime.dll')
            runtime.write_bytes(b'first runtime')
            first.complete()
            runtime.write_bytes(b'player edit')
            second = installer.InstallTransaction(game)
            second.remember('runtime.dll').write_bytes(b'updated runtime')
            other = second.remember('other.dll')
            other.write_bytes(b'other overlay')
            second.complete()

            with self.assertRaisesRegex(ValueError, 'file changed between installations'):
                installer.uninstall_installation(game)

            self.assertEqual(runtime.read_bytes(), b'updated runtime')
            self.assertEqual(other.read_bytes(), b'other overlay')

    def test_uninstall_recovers_files_after_a_restore_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            game = Path(tmp).resolve()
            runtime = game / 'runtime.dll'
            runtime.write_bytes(b'original runtime')
            tx = installer.InstallTransaction(game)
            overlay = tx.remember('overlay.dll')
            overlay.write_bytes(b'overlay')
            tx.remember('runtime.dll').write_bytes(b'installed runtime')
            tx.complete()
            saved = tx.root / 'files/runtime.dll'
            copy_file = installer.shutil.copy2

            def fail_original_copy(source, destination):
                if source == saved:
                    Path(destination).write_bytes(b'partially restored')
                    raise OSError('restore media failure')
                return copy_file(source, destination)

            with mock.patch.object(installer.shutil, 'copy2', side_effect=fail_original_copy):
                with self.assertRaisesRegex(OSError, 'restore media failure'):
                    installer.uninstall_installation(game)

            self.assertEqual(overlay.read_bytes(), b'overlay')
            self.assertEqual(runtime.read_bytes(), b'installed runtime')
            self.assertEqual(list((game / 'coop/backups').iterdir()), [tx.root])
            self.assertEqual(json.loads((tx.root / 'journal.json').read_text())['state'], 'complete')

    def test_public_rollback_preserves_later_personal_settings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/'Main').mkdir()
            config=root/'Main/config.cfg'
            config.write_bytes(b'ORIGINAL')
            tx=installer.InstallTransaction(root)
            tx.remember('Main/config.cfg')
            config.write_bytes(b'INSTALLER_SETTING')
            tx.complete()
            config.write_bytes(b'PLAYER_LATER_SETTING')
            installer.rollback_installation(root)
            self.assertEqual(config.read_bytes(),b'PLAYER_LATER_SETTING')

    def test_public_rollback_rejects_duplicate_destinations_before_restoring(self):
        with tempfile.TemporaryDirectory() as tmp:
            game = Path(tmp)
            original = game / 'runtime.dll'
            original.write_bytes(b'original')
            tx = installer.InstallTransaction(game)
            tx.remember('runtime.dll').write_bytes(b'installed')
            tx.complete()
            journal = tx.root / 'journal.json'
            saved = json.loads(journal.read_text())
            saved['entries']['RUNTIME.dll'] = False
            saved['before_sha256']['RUNTIME.dll'] = None
            saved['applied_sha256']['RUNTIME.dll'] = saved['applied_sha256']['runtime.dll']
            journal.write_text(json.dumps(saved))

            with self.assertRaisesRegex(ValueError, 'duplicate backup destination'):
                installer.rollback_installation(game)

            self.assertEqual(original.read_bytes(), b'installed')
            self.assertEqual(json.loads(journal.read_text())['state'], 'complete')

    def test_public_rollback_refuses_changed_files_and_backups(self):
        for changed in ('original backup', 'installed file'):
            with self.subTest(changed=changed), tempfile.TemporaryDirectory() as tmp:
                game = Path(tmp)
                runtime = game / 'runtime.dll'
                runtime.write_bytes(b'original')
                tx = installer.InstallTransaction(game)
                tx.remember('runtime.dll').write_bytes(b'installed')
                other = tx.remember('overlay.dll')
                other.write_bytes(b'overlay')
                tx.complete()
                if changed == 'original backup':
                    (tx.root / 'files/runtime.dll').write_bytes(b'edited backup')
                else:
                    runtime.write_bytes(b'player edit')

                with self.assertRaisesRegex(ValueError, 'file changed'):
                    installer.rollback_installation(game)

                self.assertEqual(other.read_bytes(), b'overlay')
                self.assertEqual(runtime.read_bytes(), b'installed' if changed == 'original backup' else b'player edit')

    def test_public_rollback_allows_normal_launcher_cache_and_profile_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            game = Path(tmp)
            (game / 'coop').mkdir()
            tx = installer.InstallTransaction(game)
            profile = tx.remember('coop/profile.ini')
            cache = tx.remember('coop/verification-cache.json')
            profile.write_bytes(b'initial profile')
            cache.write_bytes(b'initial cache')
            tx.complete()
            profile.write_bytes(b'generated profile after gameplay')
            cache.write_bytes(b'generated cache after verification')

            installer.rollback_installation(game)

            self.assertFalse(profile.exists())
            self.assertFalse(cache.exists())

    @unittest.skipIf(os.name == 'nt', 'Windows may require privileges to create symlinks')
    def test_public_rollback_does_not_follow_a_changed_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            game = Path(tmp)
            runtime = game / 'runtime.dll'
            runtime.write_bytes(b'original runtime')
            player_file = game / 'personal.txt'
            player_file.write_bytes(b'personal file')
            tx = installer.InstallTransaction(game)
            tx.remember('runtime.dll').write_bytes(b'installed runtime')
            preserved = tx.remember('new.dll')
            preserved.write_bytes(b'new runtime')
            tx.complete()
            runtime.unlink()
            runtime.symlink_to(player_file)

            with self.assertRaisesRegex(ValueError, 'backup destination uses a symbolic link'):
                installer.rollback_installation(game)

            self.assertTrue(runtime.is_symlink())
            self.assertEqual(player_file.read_bytes(), b'personal file')
            self.assertEqual(preserved.read_bytes(), b'new runtime')

    def test_rollback_removes_only_the_managed_application_icon(self):
        for icon_kind in ('managed', 'custom', 'symlink'):
            with self.subTest(icon_kind=icon_kind), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                game = root / 'game'
                game.mkdir()
                data = root / 'data'
                with mock.patch.dict(os.environ, {'XDG_DATA_HOME': str(data)}):
                    tx = installer.InstallTransaction(game)
                    tx.remember('Start-CoD-Coop.sh').write_text('#!/bin/sh\n')
                    tx.complete()
                    installer.update_application_menu(game)
                    menu = data / 'applications/codcoop.desktop'
                    icon = data / 'icons/hicolor/256x256/apps/codcoop.png'
                    self.assertTrue(menu.is_file())
                    self.assertTrue(icon.is_file())
                    if icon_kind == 'custom':
                        icon.write_bytes(b'custom icon')
                    elif icon_kind == 'symlink':
                        if os.name == 'nt':
                            continue  # Creating a symlink may require Windows developer mode.
                        original = root / 'original.png'
                        icon.replace(original)
                        icon.symlink_to(original)
                    installer.rollback_installation(game)
                    self.assertFalse(menu.exists())
                    self.assertEqual(icon.exists(), icon_kind != 'managed')
                    self.assertEqual(icon.is_symlink(), icon_kind == 'symlink')
                    if icon_kind == 'custom':
                        self.assertEqual(icon.read_bytes(), b'custom icon')

    def test_upgrade_retires_only_unchanged_publisher_owned_overlays(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);game=root/'game';payload=root/'payload'
            (game/'sp_improved').mkdir(parents=True);(game/'coop').mkdir();(payload/'coop').mkdir(parents=True)
            old=game/'sp_improved/pakzz_codcoop.pk3';old.write_bytes(b'OLD_PATCH')
            custom=game/'sp_improved/my_codcoop_texture.pk3';custom.write_bytes(b'USER_EDIT')
            files={'sp_improved/pakzz_codcoop.pk3':hashlib.sha256(b'OLD_PATCH').hexdigest(),
                   'sp_improved/my_codcoop_texture.pk3':hashlib.sha256(b'PUBLISHED_OLD').hexdigest()}
            (game/'coop/runtime-lock.json').write_text(json.dumps({'files':files}))
            (payload/'coop/runtime-lock.json').write_text(json.dumps({'files':{}}))
            tx=installer.InstallTransaction(game)
            installer.remove_obsolete_owned_files(game,payload,tx)
            self.assertFalse(old.exists());self.assertTrue(custom.exists())
            tx.rollback();self.assertEqual(old.read_bytes(),b'OLD_PATCH')

    def test_existing_personal_files_are_preserved(self):
        for rel in ('Main/config.cfg', 'uo/config_mp.cfg', 'sp_improved/uoconfig.cfg', 'uo/save/test.svg'):
            with self.subTest(rel=rel), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                dst = root / rel
                dst.parent.mkdir(parents=True)
                dst.write_bytes(b'PERSONAL')
                source = root / 'payload.cfg'
                source.write_bytes(b'PACKAGE')
                tx = installer.InstallTransaction(root)
                tx.copy(source, rel)
                self.assertEqual(dst.read_bytes(), b'PERSONAL')
                self.assertFalse(tx.entries)

    def test_package_does_not_import_foreign_saves_or_configs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            source=root/'payload'
            source.write_bytes(b'FOREIGN')
            tx=installer.InstallTransaction(root)
            for rel in ('Main/config.cfg','uo/save/autosave.svg'):
                tx.copy(source,rel)
                self.assertFalse((root/rel).exists())
            self.assertFalse(tx.entries)

    def test_lowercase_main_reuses_existing_settings(self):
        with tempfile.TemporaryDirectory() as tmp:
            game = Path(tmp)
            (game/'main').mkdir()
            (game/'main/config.cfg').write_bytes(b'PERSONAL')
            source=game/'payload.cfg'
            source.write_bytes(b'PACKAGE')
            tx=installer.InstallTransaction(game)
            tx.copy(source,'Main/config.cfg')
            self.assertEqual((game/'main/config.cfg').read_bytes(),b'PERSONAL')
            self.assertEqual([entry.name for entry in game.iterdir() if entry.is_dir()], ['main'])

    def test_path_traversal_and_external_symlink_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            game = root / 'game'
            game.mkdir()
            (game / 'escape').symlink_to(root, target_is_directory=True)
            tx = installer.InstallTransaction(game)
            for rel in ('../outside', '/outside', 'C:/outside', 'escape/outside'):
                with self.subTest(rel=rel), self.assertRaises(ValueError):
                    tx.remember(rel)

    def test_backup_directory_cannot_escape_game(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            game=root/'game'
            outside=root/'outside'
            game.mkdir();outside.mkdir()
            (game/'coop').symlink_to(outside,target_is_directory=True)
            with self.assertRaises(ValueError):
                installer.InstallTransaction(game)
            self.assertFalse(list(outside.iterdir()))

    def test_resume_appends_only_at_verified_offset(self):
        data = b'prefix-and-the-rest'
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'asset.zip'
            Path(str(dest) + '.part').write_bytes(data[:7])
            response = Response(data[7:], 206, {'Content-Range': 'bytes 7-18/19'})
            with mock.patch.object(installer.urllib.request, 'urlopen', return_value=response) as urlopen:
                installer.download('https://example.test/asset', str(dest), hashlib.sha256(data).hexdigest(), len(data))
            self.assertEqual(urlopen.call_args.args[0].get_header('Range'), 'bytes=7-')
            self.assertEqual(dest.read_bytes(), data)

    def test_server_ignoring_range_replaces_partial(self):
        data = b'complete-content'
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'asset.zip'
            Path(str(dest) + '.part').write_bytes(b'stale')
            with mock.patch.object(installer.urllib.request, 'urlopen', return_value=Response(data)):
                installer.download('https://example.test/asset', str(dest), hashlib.sha256(data).hexdigest(), len(data))
            self.assertEqual(dest.read_bytes(), data)

    def test_wrong_hash_never_replaces_verified_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'asset.zip'
            dest.write_bytes(b'old')
            with mock.patch.object(installer.urllib.request, 'urlopen', return_value=Response(b'BAD')):
                with self.assertRaises(ValueError):
                    installer.download('https://example.test/asset', str(dest), hashlib.sha256(b'new').hexdigest(), 3)
            self.assertEqual(dest.read_bytes(), b'old')
            self.assertFalse(Path(str(dest) + '.part').exists())

    def test_archive_cannot_escape_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / 'bad.zip'
            with zipfile.ZipFile(archive, 'w') as z:
                z.writestr('../outside', 'bad')
            with self.assertRaises(ValueError):
                installer.safe_extract(archive)
            self.assertFalse((Path(tmp) / 'outside').exists())

    def test_incomplete_install_rolls_back_and_reports_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            game, payload = root/'game', root/'payload'
            for p in (game, payload/'coop', game/'sp_improved', game/'UnitedFronts'):
                p.mkdir(parents=True, exist_ok=True)
            for rel in ('CoDSP.exe','CoDUOSP.exe','sp_improved/sp_improved_1.5.pk3','UnitedFronts/ZUnitedFronts_1.1_beta.pk3'):
                (game/rel).write_bytes(b'existing')
            (game/'ddraw.dll').write_bytes(b'original')
            (payload/'coop/variants.json').write_text('{}')
            (payload/'coop/launcher').mkdir()
            (payload/'coop/launcher'/LAUNCHER_NAME).write_bytes(b'test-placeholder-not-executed')
            (payload/'ddraw.dll').write_bytes(b'replacement')
            with mock.patch.object(installer, 'run_suite_validator', return_value=1):
                result=installer.suite_main(['--game',str(game),'--suite-source',str(payload),'--yes','--repair'])
            self.assertEqual(result,2)
            self.assertEqual((game/'ddraw.dll').read_bytes(),b'original')
            self.assertFalse((game/'coop/install.json').exists())


class LocalizationTests(unittest.TestCase):
    def test_canonical_english_inventory_rejects_changed_source(self):
        with tempfile.TemporaryDirectory() as folder:
            game=Path(folder);base=game/'coop/languages/en';(base/'Main').mkdir(parents=True)
            source=base/'Main/localized_english_pak1.pk3';source.write_bytes(b'English source')
            (base/'manifest.json').write_text(json.dumps({'schema':1,'language':'en','files':{
                'Main/localized_english_pak1.pk3':{'sha256':hashlib.sha256(source.read_bytes()).hexdigest()}}}))
            self.assertEqual(installer.canonical_english_files(game),[(source,'Main/localized_english_pak1.pk3')])
            source.write_bytes(b'German replacement')
            with self.assertRaises(ValueError): installer.canonical_english_files(game)

    def test_language_cleanup_preserves_personal_files_and_rolls_back(self):
        with tempfile.TemporaryDirectory() as folder:
            game=Path(folder);(game/'main/save').mkdir(parents=True);(game/'uo').mkdir()
            files={'main/localized_english_pak2.pk3':b'German overlay','main/localized_english_pak6.PK3':b'German voice fix',
                   'main/config.cfg':b'personal settings','main/save/a.svg':b'personal progress','main/pak0.pk3':b'gameplay'}
            for name,value in files.items(): (game/name).write_bytes(value)
            tx=installer.InstallTransaction(game);installer.remove_active_localizations(game,tx)
            self.assertFalse((game/'main/localized_english_pak2.pk3').exists())
            self.assertFalse((game/'main/localized_english_pak6.PK3').exists())
            self.assertEqual((game/'main/config.cfg').read_bytes(),b'personal settings')
            self.assertEqual((game/'main/save/a.svg').read_bytes(),b'personal progress')
            self.assertEqual((game/'main/pak0.pk3').read_bytes(),b'gameplay')
            tx.rollback()
            for name,value in files.items(): self.assertEqual((game/name).read_bytes(),value)


class BaseCompletenessTests(unittest.TestCase):
    def test_embedded_campaigns_cannot_skip_missing_required_suite_patches(self):
        for location in ('game','payload'):
            with self.subTest(location=location), tempfile.TemporaryDirectory() as folder:
                root=Path(folder);game=root/'game';overlay=root/'payload'
                game.mkdir();(overlay/'coop/launcher').mkdir(parents=True)
                (game/'CoDSP.exe').write_bytes(b'owned game');(game/'ddraw.dll').write_bytes(b'old intact module')
                (overlay/'coop/launcher'/LAUNCHER_NAME).write_bytes(b'not executed')
                for name in ('sp_improved/sp_improved_1.5.pk3','UnitedFronts/ZUnitedFronts_1.1_beta.pk3'):
                    path=(game if location=='game' else overlay)/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b'campaign already present')
                (overlay/'coop/variants.json').write_text(json.dumps({'required':[{'path':'Main/zzz_patch.pk3','sha256':hashlib.sha256(b'reviewed').hexdigest(),'size':8,'install_source':'suite'}]}))
                with mock.patch.object(installer,'download') as download, \
                     mock.patch.object(installer,'InstallTransaction') as transaction, \
                     mock.patch.object(installer,'run_suite_validator') as validator:
                    result=installer.suite_main(['--game',str(game),'--suite-source',str(overlay),'--yes'])
                self.assertEqual(result,2);download.assert_not_called();transaction.assert_not_called();validator.assert_not_called()
                self.assertEqual((game/'ddraw.dll').read_bytes(),b'old intact module')
                self.assertFalse((game/'coop/backups').exists())

    def test_suite_patch_preflight_checks_actual_pin_even_when_file_exists(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);(root/'coop').mkdir();(root/'Main').mkdir()
            patch=root/'Main/zzz_patch.pk3';patch.write_bytes(b'reviewed')
            (root/'coop/variants.json').write_text(json.dumps({'required':[{'path':'Main/zzz_patch.pk3','sha256':hashlib.sha256(b'reviewed').hexdigest(),'size':8,'install_source':'suite'}]}))
            installer.require_suite_owned_patches(root)
            patch.write_bytes(b'changed!')
            with self.assertRaisesRegex(ValueError,'missing or changed'):
                installer.require_suite_owned_patches(root)

    def test_missing_original_mission_data_aborts_before_any_mutation(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);game=root/'game';overlay=root/'payload'
            game.mkdir();(overlay/'coop/launcher').mkdir(parents=True)
            (game/'CoDSP.exe').write_bytes(b'owned game')
            (game/'ddraw.dll').write_bytes(b'previous mod')
            (overlay/'coop/launcher'/LAUNCHER_NAME).write_bytes(b'not executed')
            (overlay/'coop/variants.json').write_text(json.dumps({'required':[{'path':'Main/pak4.pk3','kind':'base_content','engine':'cod1'}]}))
            with mock.patch.object(installer,'run_suite_validator') as validate:
                result=installer.suite_main(['--game',str(game),'--suite-source',str(overlay),'--yes'])
            self.assertEqual(result,2);validate.assert_not_called()
            self.assertEqual((game/'ddraw.dll').read_bytes(),b'previous mod')
            self.assertFalse((game/'coop/backups').exists())
            (overlay/'Main').mkdir();(overlay/'Main/pak4.pk3').write_bytes(b'verified full payload supplies the base')
            installer.require_original_campaign_source(game,overlay)

    def test_only_known_invalid_placeholder_is_removed_and_backed_up(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);game=root/'game';overlay=root/'payload';(game/'Main').mkdir(parents=True);(overlay/'coop').mkdir(parents=True)
            path=game/'Main/pakb.pk3';path.write_bytes(b' ')
            (overlay/'coop/variants.json').write_text(json.dumps({'ignored_placeholder':{'path':'Main/pakb.pk3','size':1,'sha256':hashlib.sha256(b' ').hexdigest()}}))
            tx=installer.InstallTransaction(game);installer.remove_known_invalid_placeholder(game,overlay,tx)
            self.assertFalse(path.exists());tx.rollback();self.assertEqual(path.read_bytes(),b' ')
            path.write_bytes(b'valid custom archive bytes are preserved')
            tx=installer.InstallTransaction(game);installer.remove_known_invalid_placeholder(game,overlay,tx)
            self.assertEqual(path.read_bytes(),b'valid custom archive bytes are preserved')


if __name__ == '__main__':
    unittest.main()
