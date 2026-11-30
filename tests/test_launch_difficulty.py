"""Preserve the original native menu preset, including health, before map load."""
import unittest
from unittest import mock
import test_coop_suite as fixtures

class DifficultyLaunchTests(unittest.TestCase):
    def setUp(self):
        self.fixture=fixtures.SuiteTest('test_complete_seal_and_prepare')
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        fixtures.suite.seal_installation(self.fixture.game)

    def test_original_presets_precede_map_for_every_engine_profile(self):
        health_values=(1200,600,300,200)
        for variant in ('cod1','uo','sp_improved','united_fronts'):
            for skill,health in enumerate(health_values):
                with self.subTest(variant=variant,skill=skill):
                    args,_=fixtures.suite.launch_arguments(self.fixture.game,variant,map_name='training',difficulty=skill)
                    self.assertEqual(args[args.index('g_gameskill')+1],str(skill))
                    self.assertEqual(args[args.index('g_player_maxhealth')+1],str(health))
                    self.assertLess(args.index('g_gameskill'),args.index('+spmap'))
                    self.assertLess(args.index('g_player_maxhealth'),args.index('+spmap'))
                    self.assertFalse(any(v.startswith('+difficulty') for v in args))
                    self.assertNotIn('+difficultyGimp',args)

    def test_default_menu_launch_matches_medium_native_values(self):
        args,_=fixtures.suite.launch_arguments(self.fixture.game,'uo')
        self.assertEqual(args[args.index('g_gameskill')+1],'1')
        self.assertEqual(args[args.index('g_player_maxhealth')+1],'600')
        self.assertNotIn('+spmap',args)
        self.assertNotIn('r_fullscreen', args)

    def test_windowed_join_sets_renderer_mode_before_join(self):
        args, _ = fixtures.suite.launch_arguments(self.fixture.game, 'sp_improved',
                                                  host='192.0.2.10:28960', windowed=True)
        option = args.index('r_fullscreen')
        self.assertEqual(args[option - 1:option + 2], ['+set', 'r_fullscreen', '0'])
        self.assertLess(option, args.index('+coopjoin'))

    def test_linux_uo_passes_saved_window_size_to_early_renderer(self):
        suite = fixtures.suite
        self.fixture.write('sp_improved/uoconfig.cfg',
                           b'seta r_mode "-1"\nseta r_mode_auto "0"\nseta r_fullscreen "0"\n'
                           b'seta r_customwidth "800"\nseta r_customheight "600"\n')
        with mock.patch.object(suite, 'os', mock.Mock(wraps=suite.os)) as launch_os:
            launch_os.name = 'posix'
            args, _ = suite.launch_arguments(self.fixture.game, 'sp_improved', map_name='pathfinder')
        start = args.index('r_fullscreen') - 1
        self.assertEqual(args[start:start + 15],
                         ['+set', 'r_fullscreen', '0', '+set', 'r_mode', '-1', '+set', 'r_mode_auto', '0',
                          '+set', 'r_customwidth', '800', '+set', 'r_customheight', '600'])
        self.assertLess(start + 14, args.index('+spmap'))

    def test_linux_uo_preserves_fullscreen_and_automatic_display_preferences(self):
        suite = fixtures.suite
        path = 'sp_improved/uoconfig.cfg'
        custom = b'seta r_mode "-1"\nseta r_customwidth "800"\nseta r_customheight "600"\n'
        for auto, windowed in [(False, False), (False, True), (True, False), (True, True)]:
            with self.subTest(auto=auto, windowed=windowed):
                auto_cvar = b'1' if auto else b'0'
                self.fixture.write(path, custom + b'seta r_mode_auto "' + auto_cvar + b'"\nseta r_fullscreen "1"\n')
                with mock.patch.object(suite, 'os', mock.Mock(wraps=suite.os)) as launch_os:
                    launch_os.name = 'posix'
                    args, _ = suite.launch_arguments(self.fixture.game, 'sp_improved', windowed=windowed)
                if auto:
                    self.assertNotIn('r_mode', args)
                    self.assertEqual('r_fullscreen' in args, windowed)
                else:
                    self.assertEqual(args[args.index('r_mode') + 1], '-1')
                    self.assertEqual(args[args.index('r_customwidth') + 1], '800')
                    self.assertEqual(args[args.index('r_customheight') + 1], '600')
                    self.assertEqual(args[args.index('r_fullscreen') + 1], '0' if windowed else '1')

    def test_linux_uo_does_not_use_other_campaigns_display_settings(self):
        suite = fixtures.suite
        values = (b'seta r_mode "-1"\nseta r_mode_auto "0"\nseta r_fullscreen "0"\n'
                  b'seta r_customwidth "800"\nseta r_customheight "600"\n')
        self.fixture.write('Main/config.cfg', values)
        self.fixture.write('uo/uoconfig.cfg', values)
        with mock.patch.object(suite, 'os', mock.Mock(wraps=suite.os)) as launch_os:
            launch_os.name = 'posix'
            args, _ = suite.launch_arguments(self.fixture.game, 'sp_improved', windowed=True)
        self.assertNotIn('r_mode', args)
        self.assertNotIn('r_customwidth', args)

    def test_no_extra_gimp_level_or_untrusted_difficulty_command(self):
        for difficulty in (-1,4,'difficultyGimp','2;quit',None):
            with self.subTest(difficulty=difficulty):
                with self.assertRaisesRegex(ValueError,'invalid difficulty'):
                    fixtures.suite.launch_arguments(self.fixture.game,'uo',difficulty=difficulty)

    def test_windows_mesa_settings_require_both_local_driver_files(self):
        with mock.patch.object(fixtures.suite, 'os', mock.Mock()) as platform, \
             mock.patch.object(fixtures.suite, 'external_environment', return_value={}) as environment:
            platform.name = 'nt'
            self.assertEqual(fixtures.suite.launch_environment(self.fixture.game), {})
            (self.fixture.game / 'opengl32.dll').touch()
            (self.fixture.game / 'libgallium_wgl.dll').touch()
            self.assertEqual(fixtures.suite.launch_environment(self.fixture.game),
                             {'MESA_EXTENSION_MAX_YEAR': '2005', 'GALLIUM_DRIVER': 'llvmpipe'})
            environment.return_value = {'MESA_EXTENSION_MAX_YEAR': '2007'}
            self.assertEqual(fixtures.suite.launch_environment(self.fixture.game)['MESA_EXTENSION_MAX_YEAR'], '2007')

    def test_software_gl_launch_uses_known_video_mode_before_map_load(self):
        suite = fixtures.suite
        with (mock.patch.object(suite, 'windows_software_gl', return_value=True),
              mock.patch.object(suite, 'windows_software_resolution', return_value=((1920, 1080), (1920, 1080)))):
            command, _ = suite.launch_arguments(self.fixture.game, 'united_fronts', map_name='training')
        expected = {'r_fullscreen': '0', 'r_mode_auto': '0', 'r_mode': '-1',
                    'r_customwidth': '1920', 'r_customheight': '1080', 'com_hunkmegs': '512',
                    'coop_mesa_resolution': '0'}
        for key, value in expected.items():
            self.assertEqual(command[command.index(key) + 1], value)
            self.assertLess(command.index(key), command.index('+spmap'))

    def test_united_fronts_uses_larger_memory_pool_without_software_gl(self):
        suite = fixtures.suite
        with mock.patch.object(suite, 'windows_software_gl', return_value=False):
            for variant in ('united_fronts', 'sp_improved'):
                with self.subTest(variant=variant):
                    command, _ = suite.launch_arguments(self.fixture.game, variant, host='192.0.2.10')
                    if variant == 'united_fronts':
                        setting = command.index('com_hunkmegs')
                        self.assertEqual(command[setting - 1:setting + 2], ['+set', 'com_hunkmegs', '512'])
                        self.assertLess(setting, command.index('+coopjoin'))
                    else:
                        self.assertNotIn('com_hunkmegs', command)

    def test_software_gl_resolution_honors_config_and_fits_small_display(self):
        import ctypes
        suite = fixtures.suite
        self.fixture.write('uo/config.cfg', b'seta r_customwidth "2560"\nseta r_customheight "1440"\n')
        variant = {'engine': 'uo', 'fs_game': 'UnitedFronts'}
        with mock.patch.object(ctypes, 'windll', create=True) as win:
            win.user32.GetSystemMetrics.side_effect = lambda index: {16: 3840, 17: 2120}[index]
            self.assertEqual(suite.windows_software_resolution(self.fixture.game, variant), ((2560, 1440), (2560, 1440)))
            win.user32.GetSystemMetrics.side_effect = lambda index: {16: 1280, 17: 720}[index]
            self.assertEqual(suite.windows_software_resolution(self.fixture.game, variant), ((2560, 1440), (1280, 720)))

    def test_software_gl_respects_legacy_mode_over_stale_custom_size(self):
        import ctypes
        suite = fixtures.suite
        self.fixture.write('UnitedFronts/uoconfig.cfg',
                           b'seta r_mode "12"\nseta r_customwidth "640"\nseta r_customheight "480"\n')
        variant = {'engine': 'uo', 'fs_game': 'UnitedFronts'}
        with mock.patch.object(ctypes, 'windll', create=True) as win:
            win.user32.GetSystemMetrics.side_effect = lambda index: {16: 2560, 17: 1400}[index]
            self.assertEqual(suite.windows_software_resolution(self.fixture.game, variant), ((1920, 1200), (1920, 1200)))

    def test_software_gl_restores_requested_size_and_honors_later_changes(self):
        import ctypes
        suite = fixtures.suite
        profile = self.fixture.game / 'UnitedFronts/uoconfig.cfg'
        saved = 'seta r_mode "-1"\nseta r_customwidth "1280"\nseta r_customheight "720"\n'
        self.fixture.write('UnitedFronts/uoconfig.cfg', saved.encode())
        with (mock.patch.object(suite, 'windows_software_gl', return_value=True),
              mock.patch.object(ctypes, 'windll', create=True) as win):
            win.user32.GetSystemMetrics.side_effect = lambda index: {16: 1280, 17: 720}[index]
            profile.write_text(saved.replace('"1280"', '"2560"').replace('"720"', '"1440"'))
            cmd, _ = suite.launch_arguments(self.fixture.game, 'united_fronts')
            marker = cmd[cmd.index('coop_mesa_resolution') + 1]
            self.assertEqual(marker, '2560x1440:1280x720')
            self.assertEqual(cmd[cmd.index('coop_mesa_resolution') - 1], '+seta')

            persisted = saved + f'seta coop_mesa_resolution "{marker}"\n'
            profile.write_text(persisted)
            win.user32.GetSystemMetrics.side_effect = lambda index: {16: 3000, 17: 1500}[index]
            cmd, _ = suite.launch_arguments(self.fixture.game, 'united_fronts')
            self.assertEqual(cmd[cmd.index('r_customwidth') + 1], '2560')
            self.assertEqual(cmd[cmd.index('r_customheight') + 1], '1440')
            self.assertEqual(cmd[cmd.index('coop_mesa_resolution') + 1], '0')

            profile.write_text(persisted.replace('r_customwidth "1280"', 'r_customwidth "1152"'))
            cmd, _ = suite.launch_arguments(self.fixture.game, 'united_fronts')
            self.assertEqual(cmd[cmd.index('r_customwidth') + 1], '1152')

if __name__=='__main__':unittest.main()
