"""Launcher behavior checks; no game process or personal settings are used."""
import importlib.util
from io import BytesIO
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest import mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
SPEC = importlib.util.spec_from_file_location("launch_gui", ROOT / "tools/launch-gui.py")
gui = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(gui)
try:
    from PySide6.QtCore import QLocale, QProcess, QTimer
    from PySide6.QtGui import QDesktopServices
    from PySide6.QtWidgets import QApplication, QInputDialog, QMessageBox
    HAS_QT = True
except ImportError:
    HAS_QT = False


class WorkerCommands(unittest.TestCase):
    def test_linux_steam_account_matches_only_selected_online_account(self):
        login_users = """
            "users"
            {
                "76561197960265729"
                {
                    "AccountName" "first"
                    "PersonaName" "name with { braces }"
                    "AutoLogin" "1"
                    "WantsOfflineMode" "0"
                }
                "76561197960265730"
                {
                    "AccountName" "second"
                    "AutoLogin" "1"
                    "WantsOfflineMode" "1"
                }
            }
        """
        self.assertEqual(gui.steam_id_for_linux_account(login_users, "first"), "76561197960265729")
        self.assertEqual(gui.steam_id_for_linux_account(login_users, "second"), "")
        self.assertEqual(gui.steam_id_for_linux_account(login_users, "missing"), "")

    def test_frozen_linux_public_address_lookup_uses_system_certificate_bundle(self):
        with (mock.patch.object(gui.sys, 'platform', 'linux'),
              mock.patch.object(gui.sys, 'frozen', True, create=True),
              mock.patch.dict(gui.os.environ, {}, clear=True),
              mock.patch.object(gui.Path, 'is_file', return_value=True),
              mock.patch.object(gui.ssl, 'create_default_context') as default_context,
              mock.patch.object(gui, 'urlopen', return_value=BytesIO(b'8.8.8.8')) as request):
            self.assertEqual(gui.internet_ipv4(), '8.8.8.8')
            context = default_context.return_value
            context.load_verify_locations.assert_called_once_with(cafile='/etc/ssl/certs/ca-certificates.crt')
            request.assert_called_once_with('https://api.ipify.org/', timeout=6, context=context)

    def test_public_address_lookup_rejects_private_ipv4_and_ipv6(self):
        for raw in (b'192.168.1.9', b'100.72.3.4', b'::1', b'1.2.3.4\ninvalid'):
            with self.subTest(raw=raw), mock.patch.object(gui, 'urlopen', return_value=BytesIO(raw)):
                with self.assertRaises(ValueError):
                    gui.internet_ipv4()
        with mock.patch.object(gui, 'urlopen', return_value=BytesIO(b'8.8.8.8\r\n')):
            self.assertEqual(gui.internet_ipv4(), '8.8.8.8')

    def test_source_worker_uses_registered_script_without_shell(self):
        command = gui.worker_command("session", ["--game", "a path with spaces", "--variant", "uo"])
        self.assertEqual(command[0], sys.executable)
        self.assertEqual(Path(command[1]).name, "coop_session.py")
        self.assertEqual(command[2:4], ["--game", "a path with spaces"])
        with self.assertRaises(ValueError):
            gui.worker_command("unknown", [])

    def test_frozen_worker_reenters_bundle_dispatch(self):
        with mock.patch.object(sys, "frozen", True, create=True):
            command = gui.worker_command("suite", ["check", "--game", "x"])
        self.assertEqual(command[1:], ["--internal-command", "suite", "check", "--game", "x"])


@unittest.skipUnless(HAS_QT, "PySide6 GUI dependency is not installed")
class LauncherBehavior(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication(["CoDCoop launcher tests"])

    def run_window(self, operation, complete=lambda window: True, preferences=None, *,
                   language="en", saved_language=None, variant=None):
        failures = []
        with tempfile.TemporaryDirectory() as directory:
            settings = Path(directory) / "settings.ini"
            if saved_language is not None:
                settings.write_text(f"[General]\nlanguage={saved_language}\n", encoding="utf-8")
            if preferences is not None:
                settings.with_name('equipment.json').write_text(preferences if isinstance(preferences,str) else json.dumps(preferences))
            started = time.monotonic()

            def finish(window):
                if window.process.state() != window.process.ProcessState.NotRunning:
                    window.process.kill()
                    window.process.waitForFinished(3000)
                window.set_busy(False)
                window.close()
                self.app.quit()

            def poll(window):
                try:
                    if complete(window):
                        finish(window)
                        return
                    if time.monotonic() - started > 8:
                        raise AssertionError("GUI operation timed out")
                    QTimer.singleShot(20, lambda: poll(window))
                except Exception as error:
                    failures.append(error)
                    finish(window)

            def begin():
                window = next(w for w in self.app.topLevelWidgets() if hasattr(w, "validate") and w.isVisible())
                try:
                    operation(window)
                    poll(window)
                except Exception as error:
                    failures.append(error)
                    finish(window)

            QTimer.singleShot(0, begin)
            args = ["--settings-file", str(settings)]
            if language is not None:
                args.extend(("--language", language))
            if variant is not None:
                args.extend(("--variant", variant))
            gui.main(args)
        if failures:
            raise failures[0]

    def test_default_desktop_language_and_explicit_launcher_preferences(self):
        with mock.patch.object(QLocale, "system", return_value=QLocale("de_DE")):
            self.run_window(lambda window: self.assertEqual(window.lang, "de"), language=None)
            self.run_window(lambda window: self.assertEqual(window.lang, "en"),
                            language=None, saved_language="en")
            self.run_window(lambda window: self.assertEqual(window.lang, "en"),
                            language="en", saved_language="de")

    def test_join_requires_host_before_starting_worker(self):
        def operation(window):
            window.folder.setText("/not-a-real-coop-installation")
            window.mode.setCurrentIndex(1)
            window.host.clear()
            window.validate(True)
            self.assertEqual(window.status_key, "need_host")
            self.assertFalse(window.busy)
            self.assertFalse(window.session)
        self.run_window(operation)

    def test_compact_launcher_fits_connection_controls_without_horizontal_scrolling(self):
        if sys.platform == "win32" and self.app.platformName() == "offscreen":
            self.skipTest("compact geometry on Windows requires native Qt fonts and metrics")

        def operation(window):
            # 1024 physical pixels at 200% leave 488 logical pixels after decoration margins.
            window.setMinimumWidth(0)
            window.resize(488, 352)
            scroll = window.content_scroll

            def check_fit():
                self.app.processEvents()
                self.assertEqual(window.width(), 488)
                self.assertEqual(scroll.horizontalScrollBar().maximum(), 0)
                self.assertLessEqual(scroll.widget().width(), scroll.viewport().width())
                self.assertTrue(window.start.isVisible())
                button = window.start
                for corner in (button.rect().topLeft(), button.rect().bottomRight()):
                    self.assertTrue(window.rect().contains(button.mapTo(window, corner)))

            for method in ("lan", "tailscale", "steam", "public"):
                with self.subTest(language=window.lang, method=method):
                    window.host_connection.setCurrentIndex(window.host_connection.findData(method))
                    self.assertTrue(window.address_rows[method].isVisible())
                    check_fit()
                    window.advanced_toggle.setChecked(True)
                    check_fit()
                    window.advanced_toggle.setChecked(False)
            window.mode.setCurrentIndex(window.mode.findData("joining"))
            window.tailscale_toggle.setChecked(True)
            window.advanced_toggle.setChecked(True)
            check_fit()

        with (mock.patch.object(gui, "tailscale_ipv4", return_value="100.64.10.20"),
              mock.patch.object(gui, "steam_join_address", return_value="steam:76561198012345678")):
            for language in ("en", "de"):
                self.run_window(operation, language=language)

    def test_host_address_rows_copy_address_with_port_and_hide_for_joiners(self):
        def operation(window):
            self.assertEqual(window.host_connection.currentData(), 'lan')
            self.assertTrue(window.lan_copy.isVisible())
            self.assertFalse(window.internet_lookup.isVisible())
            self.assertFalse(window.steam_copy.isVisible())
            self.assertEqual(window.lan_label.text(), 'Home network (LAN)')
            self.assertEqual(window.internet_label.text(), 'Internet (public IPv4)')
            self.assertEqual(window.internet_value.text(), '—')
            self.assertFalse(window.host.isVisible())
            self.assertTrue(window.difficulty.isVisible())
            window.lan_copy.click()
            self.assertEqual(self.app.clipboard().text(), '192.168.1.9:28960')
            window.host_connection.setCurrentIndex(window.host_connection.findData('public'))
            self.assertTrue(window.internet_lookup.isVisible())
            self.assertFalse(window.lan_copy.isVisible())
            with mock.patch.object(window.address_process, 'readAllStandardOutput', return_value=b'8.8.8.8\n'):
                window.public_address_finished(0, QProcess.ExitStatus.NormalExit)
            self.assertEqual(window.internet_value.text(), '8.8.8.8:28960')
            self.assertEqual(self.app.clipboard().text(), '8.8.8.8:28960')
            self.assertEqual(window.copy_feedback.text(), 'Copied')
            self.assertTrue(window.copy_feedback.isVisible())
            window.mode.setCurrentIndex(1)
            self.assertFalse(window.share_addresses.isVisible())
            self.assertTrue(window.tailscale_toggle.isVisible())
            self.assertTrue(window.host.isEnabled())
            self.assertTrue(window.host.isVisible())
            self.assertFalse(window.difficulty.isVisible())
        with mock.patch.object(gui, 'local_ipv4', return_value='192.168.1.9'):
            self.run_window(operation)

    def test_steam_host_address_copies_without_port_and_hides_for_joiners(self):
        with mock.patch.object(gui, 'steam_join_address', return_value='') as detect:
            def operation(window):
                window.host_connection.setCurrentIndex(window.host_connection.findData('steam'))
                self.assertTrue(window.steam_copy.isVisible())
                self.assertFalse(window.steam_copy.isEnabled())
                detect.return_value = 'steam:76561197960265729'
                window.refresh_steam_address()
                self.assertTrue(window.steam_copy.isEnabled())
                window.steam_copy.click()
                self.assertEqual(self.app.clipboard().text(), 'steam:76561197960265729')
                window.mode.setCurrentIndex(1)
                self.assertFalse(window.steam_value.isVisible())
                detect.return_value = ''
                window.mode.setCurrentIndex(0)
                self.assertFalse(window.steam_copy.isEnabled())
            self.run_window(operation)

    def test_tailscale_address_row_is_updated_and_copies_port(self):
        with (mock.patch.object(gui, 'tailscale_ipv4', return_value='') as detect,
              mock.patch.object(gui, 'tailscale_client', return_value=None) as client):
            def operation(window):
                self.assertFalse(window.tailscale_panel.isVisible())
                window.host_connection.setCurrentIndex(window.host_connection.findData('tailscale'))
                self.app.processEvents()
                viewport = window.content_scroll.viewport()
                corner = window.tailscale_action.rect().bottomRight()
                self.assertTrue(viewport.rect().contains(window.tailscale_action.mapTo(viewport, corner)))
                self.assertTrue(window.tailscale_label.isVisible())
                self.assertFalse(window.tailscale_toggle.isVisible())
                self.assertTrue(window.tailscale_panel.isVisible())
                self.assertEqual(window.tailscale_action.text(), 'Install Tailscale')
                self.assertFalse(window.tailscale_steps[1].isVisible())
                self.assertFalse(window.tailscale_copy.isVisible())
                with (mock.patch.object(gui.sys, 'platform', 'linux'),
                      mock.patch.object(QDesktopServices, 'openUrl', return_value=True) as open_url):
                    window.tailscale_action.click()
                    self.assertEqual(open_url.call_args.args[0].toString(), 'https://tailscale.com/download/linux')
                client.return_value = 'tailscale'
                window.refresh_tailscale_address()
                self.assertEqual(window.tailscale_action.text(), 'Connect Tailscale')
                self.assertFalse(window.tailscale_steps[1].isVisible())
                with (mock.patch.object(gui.sys, 'platform', 'win32'),
                      mock.patch.object(window.tailscale_process, 'start') as launch_client,
                      mock.patch.object(window.tailscale_process, 'readAllStandardOutput',
                                        return_value=b'https://login.tailscale.com/a/test-device\r\n'),
                      mock.patch.object(QDesktopServices, 'openUrl', return_value=True) as open_url):
                    window.tailscale_action.click()
                    launch_client.assert_called_once_with('tailscale', ['up', '--timeout=90s'])
                    window.read_tailscale_output()
                    self.assertEqual(open_url.call_args.args[0].toString(), 'https://login.tailscale.com/a/test-device')
                detect.return_value = '100.64.10.20'
                window.refresh_tailscale_address()
                self.assertEqual(window.tailscale_action.text(), 'Share device')
                self.assertTrue(window.tailscale_steps[1].isVisible())
                self.assertEqual(window.tailscale_value.text(), '100.64.10.20:28960')
                window.tailscale_copy.click()
                self.assertEqual(self.app.clipboard().text(), '100.64.10.20:28960')
                with mock.patch.object(QDesktopServices, 'openUrl', return_value=True) as open_url:
                    window.tailscale_action.click()
                    self.assertEqual(open_url.call_args.args[0].toString(), gui.TAILSCALE_MACHINES + '/100.64.10.20')
                    window.tailscale_action.click()
                    open_url.assert_called_once()
                detect.return_value = ''
                window.refresh_tailscale_address()
                self.assertFalse(window.tailscale_copy.isVisible())
            self.run_window(operation)

    def test_tailscale_guest_opens_only_device_invite_links(self):
        def operation(window):
            window.mode.setCurrentIndex(window.mode.findData('joining'))
            window.tailscale_toggle.click()
            self.assertGreater(window.host_help.width(), window.width() // 2)
            self.assertTrue(window.tailscale_accept.isVisible())
            self.assertFalse(window.tailscale_action.isVisible())
            invite = 'https://login.tailscale.com/admin/invite/test-device-link'
            with (mock.patch.object(QDesktopServices, 'openUrl', return_value=True) as open_url,
                  mock.patch.object(QInputDialog, 'getText', return_value=(invite, True)) as prompt,
                  mock.patch.object(QMessageBox, 'warning') as warning):
                window.tailscale_accept.click()
                self.assertEqual(open_url.call_args.args[0].toString(), invite)
                for bad_link in (
                    'http://login.tailscale.com/admin/invite/abc',
                    'https://login.tailscale.com.example/admin/invite/abc',
                    'https://login.tailscale.com/admin/machines',
                    'file:///admin/invite/abc',
                ):
                    prompt.return_value = (bad_link, True)
                    window.tailscale_accept.click()
                self.assertEqual(open_url.call_count, 1)
                self.assertEqual(warning.call_count, 4)
        with mock.patch.object(gui, 'tailscale_ipv4', return_value='100.64.10.20'):
            self.run_window(operation)

    def test_linux_tailscale_connect_runs_client_and_opens_complete_login_url(self):
        def operation(window):
            window.host_connection.setCurrentIndex(window.host_connection.findData('tailscale'))
            with (mock.patch.object(window.tailscale_process, 'start') as start,
                  mock.patch.object(QDesktopServices, 'openUrl', return_value=True) as open_url,
                  mock.patch.object(window.tailscale_process, 'readAllStandardOutput') as read,
                  mock.patch.object(gui, 'linux_tailscale_admin_program', return_value=None) as admin):
                window.tailscale_action.click()
                start.assert_called_once_with('/usr/bin/tailscale', ['up', '--timeout=90s'])
                open_url.assert_not_called()
                read.return_value = b'To authenticate, visit:\n  https://login.tailscale.com/a/dummy'
                window.read_tailscale_output()
                open_url.assert_not_called()
                read.return_value = b'-complete\n'
                window.read_tailscale_output()
                self.assertEqual(open_url.call_args.args[0].toString(), 'https://login.tailscale.com/a/dummy-complete')
                self.assertEqual(window.tailscale_message, 'tailscale_browser')
                window.tailscale_login_url = ''
                read.return_value = b'Access denied. Use sudo tailscale up.\n'
                window.tailscale_process_finished(1, QProcess.ExitStatus.NormalExit)
                self.assertEqual(window.tailscale_message, 'tailscale_up_permission')
                self.assertEqual(window.tailscale_output, '')
                admin.return_value = '/usr/bin/pkexec'
                window.tailscale_action.click()
                window.tailscale_process_finished(1, QProcess.ExitStatus.NormalExit)
                resolved_client = str(Path('/usr/bin/tailscale').resolve())
                start.assert_called_with('/usr/bin/pkexec', [resolved_client, 'up', '--timeout=90s'])
                self.assertTrue(window.tailscale_admin)
        with (mock.patch.object(gui.sys, 'platform', 'linux'),
              mock.patch.object(gui, 'tailscale_ipv4', return_value=''),
              mock.patch.object(gui, 'tailscale_client', return_value='/usr/bin/tailscale')):
            self.run_window(operation)

    def test_tailscale_uses_pending_login_from_status_and_allows_reopening(self):
        def operation(window):
            url = 'https://login.tailscale.com/a/pending-link'
            with (mock.patch.object(window.tailscale_process, 'start'),
                  mock.patch.object(window.tailscale_status_process, 'start') as poll,
                  mock.patch.object(window.tailscale_status_process, 'readAllStandardOutput',
                                    return_value=json.dumps({'AuthURL': url}).encode()),
                  mock.patch.object(QDesktopServices, 'openUrl', return_value=True) as browser):
                window.tailscale_action.click()
                poll.assert_called_once_with('tailscale', ['status', '--json'])
                window.tailscale_status_finished(0, QProcess.ExitStatus.NormalExit)
                window.tailscale_process_finished(1, QProcess.ExitStatus.NormalExit)
                browser.assert_called_once()
                self.assertEqual(window.tailscale_action.text(), 'Open sign-in')
                window.tailscale_action.click()
                browser.assert_called_once()
                window.last_tailscale_browser_open -= 3
                window.tailscale_action.click()
                self.assertEqual(browser.call_count, 2)
                self.assertEqual(browser.call_args.args[0].toString(), url)
        with (mock.patch.object(gui, 'tailscale_ipv4', return_value=''),
              mock.patch.object(gui, 'tailscale_client', return_value='tailscale')):
            self.run_window(operation)

    def test_tailscale_detection_uses_adapter_name_and_address_range(self):
        from PySide6.QtNetwork import QNetworkInterface

        def adapter(name, friendly_name, address):
            interface = mock.Mock()
            interface.name.return_value = name
            interface.humanReadableName.return_value = friendly_name
            interface.flags.return_value = QNetworkInterface.InterfaceFlag.IsUp
            entry = mock.Mock()
            entry.ip.return_value.toIPv4Address.return_value = int(gui.IPv4Address(address))
            interface.addressEntries.return_value = [entry]
            return interface

        with mock.patch.object(QNetworkInterface, 'allInterfaces', return_value=[
            adapter('eth0', 'eth0', '100.64.0.2'),
            adapter('tailscale0', 'tailscale0', '192.168.1.9'),
            adapter('{adapter-id}', 'Tailscale', '100.64.10.20'),
        ]):
            self.assertEqual(gui.tailscale_ipv4(), '100.64.10.20')

    def test_session_end_explains_windows_interruption_and_preserves_details(self):
        def operation(window):
            for game_code, helper_code, stopping, expected in (
                (gui.WINDOWS_CONTROL_C_EXIT, 1, False, 'interrupted'),
                (1, 1, False, 'failed'),
                (0, 0, False, 'ended'),
                (None, 0, True, 'ended'),
            ):
                window.session = True
                window.stopping = stopping
                event = json.dumps(dict(phase='exited', code=game_code)) + '\n'
                with mock.patch.object(window.process, 'readAllStandardOutput', return_value=event.encode()):
                    window.finished(helper_code, QProcess.ExitStatus.NormalExit)
                self.assertEqual(window.status_key, expected)
                self.assertIn(event.strip(), window.details.toPlainText())
        self.run_window(operation)

    def test_new_launcher_defaults_to_improved_main_campaign(self):
        def operation(window):
            self.assertEqual(window.campaigns.currentData(), "sp_improved")
            self.assertEqual(tuple(window.campaigns.itemData(i) for i in range(window.campaigns.count())),
                             ("sp_improved", "united_fronts"))
            self.assertIn("CoDCoop campaign", window.variant_label.text())
            self.assertIn("SP Improved 1.5", window.description.text())
            self.assertTrue(window.advanced.isHidden())
            window.advanced_toggle.setChecked(True)
            self.assertFalse(window.advanced.isHidden())
        self.run_window(operation)

    def test_launcher_fits_small_logical_work_area(self):
        from PySide6.QtCore import QRect
        from PySide6.QtWidgets import QMainWindow

        screen = mock.Mock()
        screen.availableGeometry.return_value = QRect(0, 0, 683, 384)

        def operation(window):
            self.assertLessEqual(window.width(), 659)
            self.assertLessEqual(window.height(), 352)
            self.assertTrue(window.start.isVisible())
            self.assertLess(window.start.mapTo(window, window.start.rect().bottomRight()).y(),
                            window.height())

        with mock.patch.object(QMainWindow, 'screen', return_value=screen):
            self.run_window(operation, language='de')

    def test_verified_summary_follows_variant_and_is_cleared_for_another_folder(self):
        def operation(window):
            window.folder.setText('/checked-game')
            window.verified_summary = {'suite_version': '0.6.0-test', 'local_saves': {
                'cod1': {'latest': {'name': 'cod-checkpoint.svg', 'modified': '2026-11-21T12:00:00+00:00'}},
                'sp_improved': {'latest': None}}}
            self.assertEqual(window.campaigns.currentData(), 'cod1')
            window.refresh_installation_info()
            self.assertIn('0.6.0-test', window.installation_info.text())
            self.assertIn('cod-checkpoint.svg', window.save_info.text())
            window.campaigns.setCurrentIndex(window.campaigns.findData('sp_improved'))
            self.assertNotIn('cod-checkpoint.svg', window.save_info.text())
            window.mode.setCurrentIndex(1)
            self.assertIn("host's progress", window.save_info.text())
            window.folder.setText('/different-game')
            self.assertIsNone(window.verified_summary)
            self.assertNotIn('0.6.0-test', window.installation_info.text())
            self.assertEqual(window.save_info.text(), '')
        self.run_window(operation, variant="cod1")

    def test_invalid_installation_cannot_launch_a_session(self):
        def operation(window):
            window.folder.setText("/not-a-real-coop-installation")
            window.validate(True)
            self.assertTrue(window.busy)
            self.assertFalse(window.start.isEnabled())

        def complete(window):
            if window.busy:
                return False
            self.assertEqual(window.status_key, "invalid")
            self.assertFalse(window.session)
            self.assertTrue(window.details.isVisible())
            self.assertTrue(window.start.isEnabled())
            result = json.loads(window.output)
            self.assertIs(result["ok"], False)
            self.assertTrue(result["errors"])
            return True
        self.run_window(operation, complete)

    def test_skip_forwards_to_the_required_session_check(self):
        worker_command = gui.worker_command
        session_commands = []

        def command(kind, arguments):
            if kind == "suite":
                self.assertIn("--quick", arguments)
                return [sys.executable, "-c", "import time; time.sleep(30)"]
            session_commands.append(arguments)
            return worker_command(kind, arguments)

        def operation(window):
            window.folder.setText("/not-a-real-coop-installation")
            window.process.started.connect(lambda: window.skip_check.click()
                                           if window.skip_check.isVisible() else None)
            window.validate(True)
            self.assertTrue(window.skip_check.isVisible())

        def complete(window):
            if window.busy:
                return False
            self.assertEqual(len(session_commands), 1)
            self.assertIn("--hosting", session_commands[0])
            self.assertEqual(window.status_key, "failed")
            self.assertIn("variants.json", window.details.toPlainText())
            self.assertFalse(window.skip_check.isVisible())
            return True

        with mock.patch.object(gui, "worker_command", side_effect=command):
            self.run_window(operation, complete)

    def test_manual_verification_only_offers_cancel(self):
        def operation(window):
            window.folder.setText("/not-a-real-coop-installation")
            window.validate(False)
            self.assertTrue(window.stop.isVisible())
            self.assertFalse(window.skip_check.isVisible())

        worker_command = gui.worker_command

        def command(kind, arguments):
            if kind == "suite":
                self.assertNotIn("--quick", arguments)
            return worker_command(kind, arguments)

        with mock.patch.object(gui, "worker_command", side_effect=command):
            self.run_window(operation, lambda window: not window.busy)

    def test_host_switch_is_explicit_and_uses_registered_variant_id(self):
        def operation(window):
            window.session = True
            window.active_variant = "sp_improved"
            window.set_busy(True)
            with mock.patch.object(window.process, "write", return_value=1) as write:
                window.campaigns.setCurrentIndex(window.campaigns.findData("united_fronts"))
                write.assert_not_called()  # selecting alone must not change the group
                with mock.patch.object(QMessageBox, "question", return_value=QMessageBox.StandardButton.No):
                    window.switch_campaign()
                write.assert_not_called()
                with mock.patch.object(QMessageBox, "question", return_value=QMessageBox.StandardButton.Yes):
                    window.switch_campaign()
                self.assertEqual(json.loads(bytes(write.call_args.args[0])), {"action": "switch", "variant": "united_fronts", "map": "", "difficulty": 1})
                self.assertTrue(window.switching)
                self.assertFalse(window.switch.isEnabled())
            window.set_busy(False)
        self.run_window(operation)

    def test_host_can_confirm_switch_for_connected_players_only(self):
        with tempfile.TemporaryDirectory() as folder:
            state = Path(folder) / "coop/runtime-state.json"
            state.parent.mkdir()
            state.write_text('{"reserved_members":true}')
            def operation(window):
                window.folder.setText(folder)
                window.session = True
                window.active_variant = "sp_improved"
                window.campaigns.setCurrentIndex(window.campaigns.findData("united_fronts"))
                window.set_busy(True)
                with mock.patch.object(window.process, "write", return_value=1) as write:
                    with mock.patch.object(QMessageBox, "question", side_effect=[
                            QMessageBox.StandardButton.Yes, QMessageBox.StandardButton.Cancel]):
                        window.switch_campaign()
                    write.assert_not_called()
                    with mock.patch.object(QMessageBox, "question", side_effect=[
                            QMessageBox.StandardButton.Yes, QMessageBox.StandardButton.No]):
                        window.switch_campaign()
                    self.assertEqual(json.loads(bytes(write.call_args.args[0])), {
                        "action": "switch", "variant": "united_fronts", "map": "", "difficulty": 1,
                        "connected_only": True,
                    })
                window.set_busy(False)
            self.run_window(operation)

    def test_host_start_passes_numeric_difficulty_to_supervisor(self):
        def operation(window):
            self.assertEqual(window.difficulty.currentData(), 1)
            window.folder.setText("/checked-test-installation")
            window.difficulty.setCurrentIndex(2)
            window.pending_launch = True
            window.output = '{"ok":true}'
            with mock.patch.object(window, "read_output"), mock.patch.object(window, "run_worker") as run:
                window.finished(0, QProcess.ExitStatus.NormalExit)
            kind, arguments = run.call_args.args
            self.assertEqual(kind, "session")
            self.assertEqual(arguments[arguments.index("--difficulty") + 1], "2")
            window.set_busy(False)
        self.run_window(operation)

    def test_switch_includes_target_mission_and_numeric_difficulty(self):
        def operation(window):
            window.session = True
            window.active_variant = "sp_improved"
            window.set_busy(True)
            self.assertTrue(window.difficulty.isEnabled())
            self.assertTrue(window.map.isEnabled())
            window.campaigns.setCurrentIndex(window.campaigns.findData("united_fronts"))
            window.map.setText("pathfinder")
            window.difficulty.setCurrentIndex(3)
            with mock.patch.object(window.process, "write", return_value=1) as write:
                with mock.patch.object(QMessageBox, "question", return_value=QMessageBox.StandardButton.Yes) as question:
                    window.switch_campaign()
                self.assertIn("pathfinder", question.call_args.args[2])
                self.assertIn("Veteran", question.call_args.args[2])
                self.assertEqual(json.loads(bytes(write.call_args.args[0])),
                                 {"action": "switch", "variant": "united_fronts", "map": "pathfinder", "difficulty": 3})
            window.set_busy(False)
        self.run_window(operation)

    def test_joiner_cannot_request_group_switch(self):
        def operation(window):
            window.mode.setCurrentIndex(1)
            window.session = True
            window.active_variant = "sp_improved"
            window.set_busy(True)
            window.campaigns.setCurrentIndex(window.campaigns.findData("united_fronts"))
            with mock.patch.object(window.process, "write", return_value=1) as write:
                window.switch_campaign()
                write.assert_not_called()
            self.assertFalse(window.campaigns.isEnabled())
            self.assertFalse(window.difficulty.isEnabled())
            self.assertFalse(window.map.isEnabled())
            self.assertFalse(window.switch.isVisible())
            window.set_busy(False)
        self.run_window(operation)

    def equipment_dialog(self, window, operation):
        failures=[]
        def inspect():
            dialog=window.equipment_dialog
            try: operation(dialog)
            except Exception as error: failures.append(error)
            finally:
                if dialog.isVisible(): dialog.reject()
        QTimer.singleShot(0,inspect)
        window.edit_equipment()
        if failures: raise failures[0]

    def test_equipment_dialog_saves_only_local_preferences_and_excludes_hidden_families(self):
        def operation(window):
            self.assertFalse(window.equipment_button.isVisible())
            window.campaigns.setCurrentIndex(window.campaigns.findData('united_fronts'))
            self.assertFalse(window.equipment_button.isVisible())
            window.advanced_toggle.setChecked(True)
            self.assertTrue(window.equipment_button.isVisible())
            self.assertIn('cannot apply',window.equipment_note.text())
            def select(dialog):
                self.assertEqual(dialog.mode.currentData(),'automatic')
                self.assertEqual(dialog.family.count(),5)
                self.assertEqual(dialog.family.findData('polish'),-1)
                dialog.mode.setCurrentIndex(1)
                for slot,value in {'primary':9,'secondary':9,'pistol':22,'grenade':34}.items():
                    dialog.slots[slot].setCurrentIndex(dialog.slots[slot].findData(value))
                self.assertTrue(dialog.duplicate_note.isVisible())
                dialog.save.click()
            with mock.patch.object(window,'run_worker') as run:
                self.equipment_dialog(window,select)
                run.assert_not_called()
            value=json.loads(window.equipment_path.read_text())
            self.assertEqual(value['manual']['slots'],{'primary':9,'secondary':9,'pistol':22,'grenade':34})
            self.assertEqual(value['mode'],'manual')
            self.assertIn('not applied',window.equipment_note.text())
        self.run_window(operation)

    def test_manual_equipment_preferences_are_not_forwarded_to_unsupported_session(self):
        def operation(window):
            window.campaigns.setCurrentIndex(window.campaigns.findData('united_fronts'))
            window.equipment_preferences['mode']='manual'
            window.equipment_preferences['manual']['slots']['primary']=9
            window.folder.setText('/checked-test-installation')
            window.pending_launch=True;window.output='{"ok":true}'
            with mock.patch.object(window,'read_output'),mock.patch.object(window,'run_worker') as run:
                window.finished(0,QProcess.ExitStatus.NormalExit)
            self.assertEqual(run.call_args.args[0],'session')
            self.assertNotIn('equipment',' '.join(run.call_args.args[1]))
            self.assertIn('cannot apply',window.equipment_note.text())
            self.assertFalse(window.equipment_button.isEnabled())
            window.set_busy(False)
        self.run_window(operation)

    def test_cancelled_equipment_changes_do_not_persist_and_automatic_keeps_manual_draft(self):
        def operation(window):
            window.campaigns.setCurrentIndex(window.campaigns.findData('united_fronts'))
            def cancel(dialog):
                dialog.mode.setCurrentIndex(1)
                dialog.slots['primary'].setCurrentIndex(dialog.slots['primary'].findData(9))
                dialog.reject()
            self.equipment_dialog(window,cancel)
            self.assertFalse(window.equipment_path.exists())
            self.assertEqual(window.equipment_preferences['mode'],'automatic')
            def save_automatic(dialog):
                dialog.mode.setCurrentIndex(1)
                dialog.slots['primary'].setCurrentIndex(dialog.slots['primary'].findData(9))
                dialog.mode.setCurrentIndex(0)
                dialog.save.click()
            self.equipment_dialog(window,save_automatic)
            value=json.loads(window.equipment_path.read_text())
            self.assertEqual(value['mode'],'automatic')
            self.assertEqual(value['manual']['slots']['primary'],9)
        self.run_window(operation)

    def test_missing_equipment_catalog_does_not_break_existing_launcher_flow(self):
        def operation(window):
            window.campaigns.setCurrentIndex(window.campaigns.findData('united_fronts'))
            self.assertFalse(window.equipment_button.isEnabled())
            self.assertIn('catalog unavailable',window.equipment_note.text())
            self.assertTrue(window.start.isEnabled())
        with mock.patch.object(gui,'load_equipment_catalog',side_effect=ValueError('bad catalog')):
            self.run_window(operation)

    def test_saved_personal_kit_is_loaded_on_launcher_start(self):
        value=gui.equipment.default_preferences(gui.load_equipment_catalog())
        value['mode']='manual';value['manual']['slots']['primary']=9
        def operation(window):
            self.assertEqual(window.equipment_preferences,value)
            window.campaigns.setCurrentIndex(window.campaigns.findData('united_fronts'))
            def inspect(dialog):
                self.assertEqual(dialog.mode.currentData(),'manual')
                self.assertEqual(dialog.slots['primary'].currentData(),9)
            self.equipment_dialog(window,inspect)
        self.run_window(operation,preferences=value)

    def test_corrupt_preferences_remain_untouched_until_explicit_save(self):
        def operation(window):
            self.assertEqual(window.equipment_error,'load_error')
            window.campaigns.setCurrentIndex(window.campaigns.findData('united_fronts'))
            self.assertIn('could not be loaded',window.equipment_note.text())
            self.equipment_dialog(window,lambda dialog:dialog.reject())
            self.assertEqual(window.equipment_path.read_text(),'{broken')
        self.run_window(operation,preferences='{broken')

    def test_future_roster_capability_displays_read_only_roles_and_world_change_clears_ready(self):
        from test_uf_equipment_roster_view import fixture
        import uf_equipment_roster as contract
        catalog,state,capability=fixture()
        snapshot=contract.public_snapshot(state,catalog)
        def operation(window):
            window.campaigns.setCurrentIndex(window.campaigns.findData('united_fronts'))
            self.assertFalse(window.roster_button.isVisible())
            self.assertTrue(window.present_authoritative_roster(snapshot,capability))
            self.assertIn('4/4',window.roster_button.text())
            failures=[]
            def inspect():
                try:
                    dialog=window.roster_dialog
                    self.assertEqual(len(dialog.rows),4)
                    self.assertIn('Host',dialog.rows[0].text())
                    self.assertIn('Teammate',dialog.rows[1].text())
                    self.assertIn('unavailable',dialog.summary.text())
                    changed=contract.update_world(state,catalog,0,{**state['world'],'map':'tropez'},state['revision'])
                    self.assertTrue(window.present_authoritative_roster(contract.public_snapshot(changed,catalog),capability))
                    self.assertTrue(all('Confirmation pending' in row.text() for row in dialog.rows))
                    self.assertIn('tropez',dialog.world.text())
                    self.assertIn('0/4',window.roster_button.text())
                except Exception as error:failures.append(error)
                finally:window.roster_dialog.reject()
            QTimer.singleShot(0,inspect)
            with mock.patch.object(window,'send_control') as control:
                window.show_authoritative_roster()
                control.assert_not_called()
            if failures:raise failures[0]
        self.run_window(operation)

    def test_stale_roster_is_not_reenabled_by_replaying_it_after_a_rejection(self):
        from test_uf_equipment_roster_view import fixture
        import uf_equipment_roster as contract
        catalog,state,capability=fixture();old=contract.public_snapshot(state,catalog)
        changed=contract.update_world(state,catalog,0,{**state['world'],'map':'tropez'},state['revision'])
        current=contract.public_snapshot(changed,catalog)
        def operation(window):
            window.campaigns.setCurrentIndex(window.campaigns.findData('united_fronts'))
            self.assertTrue(window.present_authoritative_roster(current,capability))
            self.assertFalse(window.present_authoritative_roster(old,capability))
            self.assertIsNone(window.authoritative_roster)
            self.assertFalse(window.roster_button.isVisible())
            self.assertFalse(window.present_authoritative_roster(old,capability))
            self.assertTrue(window.present_authoritative_roster(current,capability))
            window.folder.setText('/new-session-folder')
            self.assertIsNone(window.roster_checkpoint)
            self.assertIsNone(window.authoritative_roster)
        self.run_window(operation)

    def test_protocol8_metadata_and_unspecified_stdout_events_do_not_enable_roster(self):
        from test_uf_equipment_roster_view import fixture
        import uf_equipment_roster as contract
        catalog,state,capability=fixture();snapshot=contract.public_snapshot(state,catalog)
        def operation(window):
            window.campaigns.setCurrentIndex(window.campaigns.findData('united_fronts'))
            self.assertFalse(window.present_authoritative_roster(snapshot,{'protocol':8}))
            window.clear_authoritative_roster()
            window.session=True
            event={'phase':'uf_equipment_roster','snapshot':snapshot,'capability':capability}
            with mock.patch.object(window.process,'readAllStandardOutput',return_value=(json.dumps(event)+'\n').encode()):window.read_output()
            self.assertIsNone(window.authoritative_roster)
            self.assertFalse(window.roster_button.isVisible())
            self.assertIn('cannot apply',window.equipment_note.text())
            window.set_busy(False)
        self.run_window(operation)


    def test_joiner_waits_for_the_ready_event_before_showing_connected(self):
        def operation(window):
            window.mode.setCurrentIndex(window.mode.findData('joining'))
            window.session = True
            window.set_busy(True)

            def emit(phase, **details):
                event = json.dumps(dict(phase=phase, **details)) + '\n'
                with mock.patch.object(window.process, 'readAllStandardOutput', return_value=event.encode()):
                    window.read_output()

            emit('launch_check')
            self.assertEqual(window.status.text(), gui.TEXT['en']['launch_check'])
            self.assertTrue(window.progress.isVisible())
            self.assertTrue(window.stop.isEnabled())
            emit('launching')
            self.assertEqual(window.status.text(), gui.TEXT['en']['launching'])
            emit('running', variant='uo', pid=123, recovering=False)
            self.assertEqual(window.status_key, 'joining_host')
            self.assertTrue(window.progress.isVisible())
            self.assertFalse(window.status_icon.isVisible())
            self.assertTrue(window.stop.isEnabled())
            self.assertEqual(window.status.text(), gui.TEXT['en']['joining_host'])
            window.lang = 'de'
            window.translate()
            self.assertEqual(window.status.text(), gui.TEXT['de']['joining_host'])
            emit('joined', variant='uo')
            self.assertEqual(window.status.text(), gui.TEXT['de']['joined_host'])
            self.assertEqual(window.status.property('tone'), 'success')
            self.assertTrue(window.status_icon.isVisible())
            self.assertFalse(window.progress.isVisible())
            self.assertTrue(window.stop.isEnabled())
            emit('error', error='test')
            self.assertEqual(window.status.text(), gui.TEXT['de']['failed'])
            self.assertEqual(window.status.property('tone'), 'error')
            self.assertTrue(window.status_icon.isVisible())
            self.assertFalse(window.progress.isVisible())
            window.set_busy(False)

        self.run_window(operation)

    def test_delayed_join_confirmation_does_not_override_campaign_switch(self):
        def operation(window):
            window.mode.setCurrentIndex(window.mode.findData('joining'))
            window.session = True
            window.set_busy(True)

            def emit(phase, **details):
                event = json.dumps(dict(phase=phase, **details)) + '\n'
                with mock.patch.object(window.process, 'readAllStandardOutput', return_value=event.encode()):
                    window.read_output()

            emit('running', variant='uo', pid=123, recovering=False)
            emit('verifying', variant='united_fronts')
            emit('cancelled', variant='uo')
            self.assertEqual(window.status_key, 'joining_host')
            emit('verifying', variant='united_fronts')
            emit('joined', variant='uo')
            self.assertEqual(window.status_key, 'switching')
            self.assertTrue(window.switching)
            emit('cancelled', variant='uo')
            self.assertEqual(window.status_key, 'active')
            self.assertFalse(window.progress.isVisible())
            window.set_busy(False)

        self.run_window(operation)

    def test_reconnecting_joiner_is_not_active_and_controls_remain_translated(self):
        def operation(window):
            window.mode.setCurrentIndex(1)
            window.session=True
            window.active_variant='cod1'
            window.set_busy(True)
            def emit(phase,**details):
                with mock.patch.object(window.process,'readAllStandardOutput',return_value=(json.dumps(dict(phase=phase,**details))+'\n').encode()):
                    window.read_output()
            emit('running',variant='uo',pid=123,recovering=True)
            self.assertEqual(window.status_key,'reconnecting')
            self.assertTrue(window.recovering)
            self.assertTrue(window.switching)
            self.assertTrue(window.retry_session.isVisible())
            self.assertTrue(window.cancel_switch.isVisible())
            self.assertEqual(window.cancel_switch.text(),gui.TEXT['en']['stop'])
            self.assertFalse(window.switch.isEnabled())
            window.lang='de';window.translate()
            self.assertEqual(window.cancel_switch.text(),gui.TEXT['de']['stop'])
            emit('recovery_waiting',variant='uo',committed=True)
            self.assertEqual(window.status_key,'recovery_waiting')
            self.assertTrue(window.retry_session.isVisible())
            emit('resumed',variant='uo')
            self.assertEqual(window.status_key,'active')
            self.assertFalse(window.recovering)
            self.assertFalse(window.retry_session.isVisible())
            self.assertFalse(window.cancel_switch.isVisible())
            window.set_busy(False)
        self.run_window(operation)

    def test_cancel_changes_from_native_switch_abort_to_committed_session_leave(self):
        def operation(window):
            window.session=True;window.active_variant='cod1';window.set_busy(True)
            def emit(phase,**details):
                with mock.patch.object(window.process,'readAllStandardOutput',return_value=(json.dumps(dict(phase=phase,**details))+'\n').encode()):window.read_output()
            emit('verifying',variant='uo')
            self.assertFalse(window.recovering)
            self.assertEqual(window.cancel_switch.text(),gui.TEXT['en']['cancel_switch'])
            with mock.patch.object(window.process,'write',return_value=1) as write:
                window.cancel_switch.click()
                self.assertEqual(json.loads(bytes(write.call_args.args[0])),{'action':'cancel'})
            emit('restarting',variant='uo')
            self.assertTrue(window.recovering)
            self.assertEqual(window.cancel_switch.text(),gui.TEXT['en']['stop'])
            emit('error',recovering=True,error='target could not connect')
            self.assertEqual(window.status_key,'recovery_waiting')
            with mock.patch.object(window.process,'write',return_value=1) as write:
                window.retry_session.click()
                self.assertEqual(json.loads(bytes(write.call_args.args[0])),{'action':'retry'})
            emit('recovery_cancelled',committed=True)
            self.assertEqual(window.status_key,'stopping')
            self.assertTrue(window.stopping)
            self.assertFalse(window.retry_session.isVisible())
            self.assertFalse(window.cancel_switch.isVisible())
            self.assertFalse(window.stop.isEnabled())
            window.set_busy(False)
        self.run_window(operation)


if __name__ == "__main__":
    unittest.main()
