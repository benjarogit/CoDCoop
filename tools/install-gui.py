#!/usr/bin/env python3
"""Linux graphical full-suite setup. Shares the exact command-line backend."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys


def resource(name):
    return Path(getattr(sys, '_MEIPASS', Path(__file__).parent)) / name


def backend():
    spec = importlib.util.spec_from_file_location('coop_installer', resource('install-linux.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def bundled_suite():
    """The suite shipped inside this bundle, if any (AppImage / frozen setup)."""
    for candidate in (Path(sys.executable).parent / 'suite', resource('suite')):
        if (candidate / 'coop/variants.json').is_file():
            return candidate
    return None


def main(argv=None):
    # A frozen AppImage uses its own executable for the worker, so Python never
    # has to be installed on the player's machine.
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--backend', action='store_true')
    parser.add_argument('--launch', action='store_true')
    parser.add_argument('--ui-language', choices=('en', 'de'))
    options, remaining = parser.parse_known_args(argv)
    if options.backend:
        # A frozen AppImage carries the complete suite next to its worker. The
        # terminal one-liner calls `--backend` directly, so supply the bundled
        # payload unless the caller named one (--check/--rollback ignore it).
        if not any(arg == '--suite-source' or arg.startswith('--suite-source=')
                   for arg in remaining):
            suite = bundled_suite()
            if suite is not None:
                remaining = ['--suite-source', str(suite)] + remaining
        return backend().suite_main(remaining)
    if options.launch:
        spec = importlib.util.spec_from_file_location('coop_launcher', resource('coop_suite.py'))
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.main(['launch'] + remaining)
    from PySide6.QtCore import QLocale, QProcess, QProcessEnvironment, QTimer, Qt
    from PySide6.QtGui import QIcon
    from PySide6.QtWidgets import (
        QApplication, QCheckBox, QComboBox, QFileDialog, QFormLayout,
        QHBoxLayout, QLabel, QLineEdit, QMessageBox, QPlainTextEdit, QProgressBar,
        QPushButton, QSpinBox, QStackedWidget, QStyle, QToolButton, QVBoxLayout, QWidget,
    )

    app = QApplication(sys.argv)
    german = options.ui_language == 'de' or (options.ui_language is None and
                                              QLocale.system().language() == QLocale.German)

    def tr(en, de):
        return de if german else en

    installer = backend()
    discovery = installer.discover_installations()
    detected = {entry['path']: entry['kind'] for entry in discovery['games']}
    found = bundled_suite()
    window = QWidget()
    window.setWindowTitle(tr('CoDCoop Setup', 'CoDCoop installieren'))
    window.resize(720, 580)
    icon = QIcon(str(resource('codcoop-icon.png')))
    app.setWindowIcon(icon)
    window.setWindowIcon(icon)
    window.setStyleSheet("""
        QWidget { background: #f1f4f0; color: #23332b; }
        QLabel#title { font-size: 24px; font-weight: 700; }
        QLabel#secondary { color: #43574e; }
        QLineEdit, QPlainTextEdit, QComboBox, QSpinBox {
            background: #fcfdfb; border: 1px solid #a9b8ad;
            border-radius: 4px; padding: 7px 8px; selection-background-color: #315e4e;
        }
        QPushButton, QToolButton {
            background: #e5ece5; border: 1px solid #b4c1b8;
            border-radius: 4px; padding: 8px 12px;
        }
        QPushButton:hover, QToolButton:hover { background: #dce7de; }
        QPushButton:pressed, QToolButton:pressed { background: #c9dacf; }
        QPushButton:disabled { background: #e8ede8; color: #586b60; }
        QPushButton#primary { background: #315e4e; color: #f7faf7; border-color: #315e4e; }
        QPushButton#primary:hover { background: #274e41; }
        QPushButton#primary:pressed { background: #204034; }
        QPushButton#primary:disabled { background: #e5ece5; color: #586b60; border-color: #b4c1b8; }
        QPushButton:focus, QToolButton:focus, QLineEdit:focus, QComboBox:focus, QSpinBox:focus {
            border: 2px solid #826126;
        }
        QProgressBar {
            border: 1px solid #b4c1b8; border-radius: 4px;
            background: #e5ece5; min-height: 16px; text-align: center;
        }
        QProgressBar::chunk { background: #b5cebd; }
    """)
    outer = QVBoxLayout(window)
    outer.setContentsMargins(24, 20, 24, 20)
    outer.setSpacing(12)

    def label(text='', secondary=False):
        widget = QLabel(text)
        widget.setTextFormat(Qt.PlainText)
        widget.setWordWrap(True)
        if secondary:
            widget.setObjectName('secondary')
        return widget

    heading = QHBoxLayout()
    if not icon.isNull():
        mark = QLabel()
        mark.setPixmap(icon.pixmap(40, 40))
        heading.addWidget(mark)
    title = label(tr('CoDCoop Setup', 'CoDCoop installieren'))
    title.setObjectName('title')
    heading.addWidget(title, 1)
    outer.addLayout(heading)

    step = label(secondary=True)
    outer.addWidget(step)
    pages = QStackedWidget()
    outer.addWidget(pages, 1)

    def new_page():
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 8, 0, 8)
        layout.setSpacing(12)
        pages.addWidget(page)
        return layout

    def secondary_button(text, standard_icon):
        button = QPushButton(text)
        button.setIcon(window.style().standardIcon(standard_icon))
        return button

    def set_folder(path, value):
        path.setText(value)
        path.setCursorPosition(0)

    def folder_row(form, title_text):
        path = QLineEdit()
        title_label = QLabel(title_text)
        title_label.setBuddy(path)
        row = QHBoxLayout()
        row.addWidget(path, 1)
        browse = secondary_button(tr('Browse…', 'Durchsuchen…'), QStyle.SP_DirOpenIcon)
        row.addWidget(browse)

        def choose():
            selected = QFileDialog.getExistingDirectory(window, title_text, path.text() or str(Path.home()))
            if selected:
                set_folder(path, selected)

        browse.clicked.connect(choose)
        form.addRow(title_label, row)
        return path

    def toggle_panel(text, widget):
        toggle = QToolButton()
        toggle.setText(text)
        toggle.setCheckable(True)
        toggle.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        toggle.setArrowType(Qt.RightArrow)
        widget.hide()

        def show(visible):
            widget.setVisible(visible)
            toggle.setArrowType(Qt.DownArrow if visible else Qt.RightArrow)

        toggle.toggled.connect(show)
        return toggle

    selection = new_page()
    clients = ', '.join(client for client in ('AnkerGames', 'Steam') if discovery[client])
    if clients:
        selection.addWidget(label(tr('Detected launchers: ', 'Erkannte Launcher: ') + clients, secondary=True))
    choices = None
    if detected:
        choices = QComboBox()
        choices.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
        choices.setMinimumContentsLength(28)
        choices.addItem(tr('Choose a detected installation', 'Erkannte Installation auswählen'))
        select_label = label(tr('Call of Duty installations', 'Call-of-Duty-Installationen'))
        select_label.setBuddy(choices)
        selection.addWidget(select_label)
        selection.addWidget(choices)
        for path, source in detected.items():
            source = tr('Standalone', 'Eigenständig') if source == 'portable' else source
            choices.addItem(f'{source} · {path}', path)
            choices.setItemData(choices.count() - 1, path, Qt.ToolTipRole)
    else:
        selection.addWidget(label(tr('No Call of Duty installation was found. Choose its game folder below.',
                                     'Keine Call-of-Duty-Installation gefunden. Wähle unten ihren Spielordner.')))
    folders = QFormLayout()
    selection.addLayout(folders)
    game = folder_row(folders, tr('Game folder', 'Spielordner'))
    signature = label(secondary=True)
    selection.addWidget(signature)
    if detected:
        choices.currentIndexChanged.connect(lambda _: set_folder(game, choices.currentData() or ''))
        if len(detected) == 1:
            choices.setCurrentIndex(1)
    suite = None if found else folder_row(folders, tr('Suite payload', 'Paketordner'))
    advanced = QWidget()
    advanced_form = QFormLayout(advanced)
    advanced_form.setContentsMargins(0, 0, 0, 0)
    base = folder_row(advanced_form, tr('Offline base (optional)', 'Offline-Basis (optional)'))
    selection.addWidget(toggle_panel(tr('Offline installation options', 'Optionen für die Offline-Installation'), advanced),
                        alignment=Qt.AlignLeft)
    selection.addWidget(advanced)
    selection.addStretch(1)

    settings = new_page()
    destination = label(secondary=True)
    settings.addWidget(destination)
    form = QFormLayout()
    settings.addLayout(form)
    language = QComboBox()
    language.addItem('English', 'en')
    language.addItem('Deutsch', 'de')
    form.addRow(tr('Game language', 'Spielsprache'), language)
    name = QLineEdit(os.environ.get('USER') or 'Player')
    form.addRow(tr('Player name', 'Spielername'), name)
    resolution = QComboBox()
    resolution.setEditable(True)
    resolution.addItems(['1920x1080', '1280x720', '2560x1440', '3840x2160'])
    screen = app.primaryScreen()
    if screen:
        size = screen.size()
        resolution.setCurrentText(f'{size.width()}x{size.height()}')
    form.addRow(tr('Resolution', 'Auflösung'), resolution)
    fov = QSpinBox()
    fov.setRange(60, 130)
    fov.setValue(96)
    form.addRow(tr('Field of view (FOV)', 'Sichtfeld (FOV)'), fov)
    quality = QComboBox()
    for en, de, value in [('High', 'Hoch', 'hoch'), ('Medium', 'Mittel', 'mittel'), ('Low', 'Niedrig', 'niedrig')]:
        quality.addItem(tr(en, de), value)
    form.addRow(tr('Graphics quality', 'Grafikqualität'), quality)
    fullscreen = QCheckBox(tr('Fullscreen', 'Vollbild'))
    fullscreen.setChecked(True)
    form.addRow('', fullscreen)
    configure = QCheckBox(tr('Apply these settings to an existing configuration',
                             'Diese Einstellungen auf eine vorhandene Konfiguration anwenden'))
    form.addRow('', configure)
    settings.addWidget(label(tr(
        'Includes Call of Duty, United Offensive, SP Improved and United Fronts for Coop. The official UO map pack is for multiplayer.',
        'Enthält Call of Duty, United Offensive, SP Improved und United Fronts für Coop. Das offizielle UO-Kartenpaket ist für den Mehrspielermodus.'
    )))
    downloads = label(secondary=True)
    settings.addWidget(downloads)
    settings.addStretch(1)

    result = new_page()
    status_label = label()
    result.addWidget(status_label)
    progress = QProgressBar()
    result.addWidget(progress)
    guidance = label(secondary=True)
    result.addWidget(guidance)
    output = QPlainTextEdit(readOnly=True)
    output.setAccessibleName(tr('Setup log', 'Installationsprotokoll'))
    details = toggle_panel(tr('Installation details', 'Installationsdetails'), output)
    result.addWidget(details, alignment=Qt.AlignLeft)
    result.addWidget(output, 1)
    result.addStretch(1)

    actions = QHBoxLayout()
    verify = QPushButton(tr('Check installation', 'Installation prüfen'))
    rollback = QPushButton(tr('Roll back', 'Zurücknehmen'))
    back = QPushButton(tr('Back', 'Zurück'))
    game_folder = secondary_button(tr('Open game folder', 'Spielordner öffnen'), QStyle.SP_DirOpenIcon)
    primary = QPushButton()
    primary.setObjectName('primary')
    for button in (verify, rollback, back, game_folder):
        actions.addWidget(button)
    actions.addStretch(1)
    actions.addWidget(primary)
    outer.addLayout(actions)

    process = QProcess(window)
    process.setProcessChannelMode(QProcess.MergedChannels)
    environment = QProcessEnvironment.systemEnvironment()
    environment.insert('CODCOOP_INSTALL_PROGRESS', '1')
    process.setProcessEnvironment(environment)
    operation, target, succeeded = '', None, False
    resolved_game = None
    check_target = None
    target_kind = 'portable'

    def update_actions():
        page = pages.currentIndex()
        active = process.state() != QProcess.NotRunning
        installed = page == 2 and succeeded and operation == 'install'
        verify.setVisible(page == 0)
        rollback.setVisible(page == 0)
        verify.setEnabled(check_target is not None)
        rollback.setEnabled(check_target is not None)
        back.setVisible(page != 0 and not active)
        game_folder.setVisible(installed)
        primary.setVisible(page != 2 or installed)
        primary.setEnabled(page != 0 or resolved_game is not None)
        primary.setText((tr('Continue', 'Weiter'), tr('Install', 'Installieren'),
                         tr('Open CoDCoop', 'CoDCoop öffnen'))[page])
        step.setText((tr('1 of 3 · Choose a game folder', '1 von 3 · Spielordner wählen'),
                      tr('2 of 3 · Set up your game', '2 von 3 · Spiel einrichten'),
                      tr('3 of 3 · Installation', '3 von 3 · Installation'))[page])

    def update_folder():
        nonlocal resolved_game, check_target
        resolved_game = check_target = None
        try:
            if game.text().strip():
                selected = Path(game.text().strip()).expanduser().resolve()
                resolved_game = installer.resolve_game_folder(selected)
                check_target = resolved_game
                if check_target is None and Path(installer.find(selected, 'CoDSP.exe') or '').is_file():
                    check_target = selected
        except (OSError, RuntimeError, ValueError):
            pass
        if choices is not None:
            index = choices.findData(str(resolved_game))
            choices.blockSignals(True)
            choices.setCurrentIndex(max(index, 0))
            choices.blockSignals(False)
        if resolved_game is not None:
            signature.setText(str(resolved_game) if game.text().strip() != str(resolved_game) else
                              tr('Call of Duty game files found.', 'Call-of-Duty-Spieldateien gefunden.'))
        else:
            signature.setText(tr('Choose the folder with CoDSP.exe and Main/pak0.pk3.',
                                 'Wähle den Ordner mit CoDSP.exe und Main/pak0.pk3.'))
        update_actions()

    def show_progress(en, de, percent=-1):
        status_label.setText(tr(en, de))
        progress.setRange(0, 0 if percent < 0 else 100)
        if percent >= 0:
            progress.setValue(percent)
        progress.show()

    def read_output():
        while process.canReadLine():
            line = bytes(process.readLine()).decode('utf-8', 'replace').rstrip('\r\n')
            if line.startswith('CODCOOP_PROGRESS '):
                try:
                    show_progress(*json.loads(line.removeprefix('CODCOOP_PROGRESS ')))
                    continue
                except (TypeError, ValueError):
                    pass
            output.appendPlainText(line)

    process.readyReadStandardOutput.connect(read_output)

    def update_downloads():
        missing = []
        if resolved_game and not base.text().strip() and not installer.find(resolved_game, 'CoDUOSP.exe'):
            missing.append(tr('United Offensive base (1.04 GB)', 'United-Offensive-Basis (1,04 GB)'))
        payload = found or (Path(suite.text().strip()).expanduser() if suite.text().strip() else None)
        campaign_files = ('sp_improved/sp_improved_1.5.pk3', 'UnitedFronts/ZUnitedFronts_1.1_beta.pk3')
        if resolved_game and not all((resolved_game / path).is_file() or
                                     (payload is not None and (payload / path).is_file())
                                     for path in campaign_files):
            missing.append(tr('campaign files (0.92 GB)', 'Kampagnendateien (0,92 GB)'))
        if language.currentData() == 'de':
            missing.append(tr('German language pack (0.66 GB)', 'deutsches Sprachpaket (0,66 GB)'))
        estimate = tr('Downloads when needed: ', 'Downloads bei Bedarf: ') + ', '.join(missing) + '. ' if missing else ''
        downloads.setText(estimate + tr('Setup keeps your saved games and existing settings by default.',
                                        'Das Setup behält Spielstände und vorhandene Einstellungen standardmäßig bei.'))

    def start(mode):
        nonlocal operation, target, succeeded, target_kind
        selected = resolved_game if mode == 'install' else check_target
        if selected is None:
            return
        payload = str(found) if found else suite.text().strip()
        args = ['--game', str(selected)]
        if mode == 'check':
            args.append('--check')
        elif mode == 'rollback':
            answer = QMessageBox.question(window, tr('Roll back CoDCoop', 'CoDCoop zurücknehmen'), tr(
                'Restore the files from the last completed installation?',
                'Dateien der zuletzt abgeschlossenen Installation wiederherstellen?'))
            if answer != QMessageBox.Yes:
                return
            args.append('--rollback')
        else:
            args += ['--yes', '--suite-source', payload, '--language', language.currentData(),
                     '--name', name.text(), '--resolution', resolution.currentText(), '--fov', str(fov.value()),
                     '--quality', quality.currentData(), '--fullscreen' if fullscreen.isChecked() else '--windowed']
            if base.text().strip():
                args += ['--source', base.text().strip()]
            if configure.isChecked():
                args.append('--configure')
        output.clear()
        details.setChecked(False)
        guidance.clear()
        operation, target, succeeded = mode, selected, False
        target_kind = detected.get(str(target), 'portable')
        pages.setCurrentIndex(2)
        progress_labels = {
            'check': ('Verifying the installation', 'Installation wird geprüft'),
            'rollback': ('Restoring the previous installation', 'Vorherige Installation wird wiederhergestellt'),
            'install': ('Preparing the installation', 'Installation wird vorbereitet'),
        }
        show_progress(*progress_labels[mode])
        if getattr(sys, 'frozen', False):
            process.start(sys.executable, ['--backend'] + args)
        else:
            process.start(sys.executable, [str(resource('install-linux.py'))] + args)
        update_actions()

    def ended(code, status):
        nonlocal succeeded
        read_output()
        rest = bytes(process.readAllStandardOutput()).decode('utf-8', 'replace').strip()
        if rest:
            output.appendPlainText(rest)
        if status == QProcess.NormalExit and code == 0:
            succeeded = True
            show_progress('Finished', 'Fertig', 100)
            if operation == 'install':
                guidance.setText(tr(
                    'Use Open CoDCoop for the combined campaign and Coop setup. Start-CoD-Coop.sh is in your game folder.',
                    'Nutze CoDCoop öffnen für die kombinierte Kampagne und die Coop-Einrichtung. Start-CoD-Coop.sh liegt im Spielordner.'
                ))
                if target_kind in ('AnkerGames', 'Steam'):
                    guidance.setText(guidance.text() + '\n\n' + tr(
                        f'For the original campaign through {target_kind}, use its Play button after setting up the documented Wine/Proton options.',
                        f'Für die Originalkampagne über {target_kind} nutze dort Spielen, nachdem du die dokumentierten Wine-/Proton-Optionen eingerichtet hast.'
                    ))
        else:
            show_progress('Setup failed. See the installation details.', 'Setup fehlgeschlagen. Die Installationsdetails zeigen mehr.', 0)
            progress.hide()
            details.setChecked(True)
        update_actions()

    process.finished.connect(ended)
    process.errorOccurred.connect(lambda error: ended(-1, QProcess.CrashExit) if error == QProcess.FailedToStart else None)

    def open_installed(command):
        try:
            opened = subprocess.Popen(command, env=installer.external_environment(), start_new_session=True)
        except OSError as error:
            QMessageBox.warning(window, 'CoDCoop', str(error))
            return
        for button in (primary, game_folder, back):
            button.setEnabled(False)

        def finish_open():
            code = opened.poll()
            if code is None or code == 0:
                window.close()
                return
            for button in (primary, game_folder, back):
                button.setEnabled(True)
            QMessageBox.warning(window, 'CoDCoop', tr(
                'Could not open the selected item.', 'Das ausgewählte Ziel konnte nicht geöffnet werden.'))

        QTimer.singleShot(400, finish_open)

    def next_step():
        page = pages.currentIndex()
        if page == 0:
            if not found and not (suite.text().strip() and
                                  (Path(suite.text().strip()).expanduser() / 'coop/variants.json').is_file()):
                QMessageBox.warning(window, tr('Suite payload missing', 'Paketordner fehlt'), tr(
                    'Choose the complete CoDCoop package directory.',
                    'Wähle den vollständigen CoDCoop-Paketordner.'))
                return
            destination.setText(str(resolved_game))
            update_downloads()
            pages.setCurrentIndex(1)
            language.setFocus()
        elif page == 1:
            start('install')
        else:
            open_installed([str(target / 'Start-CoD-Coop.sh')])

    def previous_step():
        pages.setCurrentIndex(1 if pages.currentIndex() == 2 and operation == 'install' else 0)

    game.textChanged.connect(update_folder)
    language.currentIndexChanged.connect(update_downloads)
    pages.currentChanged.connect(update_actions)
    primary.clicked.connect(next_step)
    back.clicked.connect(previous_step)
    game_folder.clicked.connect(lambda: open_installed(['xdg-open', str(target)]))
    verify.clicked.connect(lambda: start('check'))
    rollback.clicked.connect(lambda: start('rollback'))

    def close_event(event):
        if process.state() != QProcess.NotRunning:
            QMessageBox.warning(window, tr('Setup running', 'Setup läuft'), tr(
                'Wait for the current step to finish.', 'Warte, bis der aktuelle Schritt abgeschlossen ist.'))
            event.ignore()
        else:
            event.accept()

    window.closeEvent = close_event
    update_folder()
    window.show()
    return app.exec()


if __name__ == '__main__':
    raise SystemExit(main())
