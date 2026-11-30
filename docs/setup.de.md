# CoDCoop spielen

## Installation

Alle brauchen dieselbe CoDCoop-Version und eine **vollständige Call-of-Duty-Installation**. Wähle im Setup den Ordner, der `CoDSP.exe` und `Main` enthält. Falls du das Spiel schon über Steam oder AnkerGames startest, verwende den Spielordner dieser Installation.

### Windows 10/11 (64 Bit)

1. [Windows-Installationspaket herunterladen](https://github.com/benjarogit/CoDCoop/releases/latest/download/Install-CoD-Coop-Windows-x86_64.zip).
2. Das komplette ZIP entpacken. Im entpackten Ordner **`Install-CoD-Coop.exe`** öffnen. Der mitgelieferte Ordner `suite` bleibt neben der EXE.
3. Deinen Call-of-Duty-Spielordner auswählen und warten, bis das Setup die Installation geprüft hat.

![Windows-Setup mit Call of Duty als ausgewähltem Spielordner](screenshots/setup-windows-folder-de.png)

*Windows-Setup, Vorschau auf CoDCoop 0.6.4.*

<details>
<summary>Optionale Windows-Setup-Einstellungen anzeigen</summary>

![Windows-Setup mit Optionen für Sprache, Spielernamen und Anzeige](screenshots/setup-windows-settings-de.png)

*Windows-Setup, Vorschau auf CoDCoop 0.6.4.*

</details>

### Linux (x86_64)

1. [Linux-AppImage herunterladen](https://github.com/benjarogit/CoDCoop/releases/latest/download/Install-CoD-Coop-Linux-x86_64.AppImage).
2. In den Dateieigenschaften die Ausführung erlauben und das AppImage öffnen. Im Terminal kannst du im Download-Ordner Folgendes ausführen:

   ```sh
   chmod +x Install-CoD-Coop-Linux-x86_64.AppImage
   ./Install-CoD-Coop-Linux-x86_64.AppImage
   ```

3. Deinen Call-of-Duty-Spielordner auswählen und warten, bis das Setup die Installation geprüft hat.

![Linux-AppImage-Setup mit ausgewähltem Spielordner](screenshots/setup-linux-folder-de.png)

*Linux-AppImage-Setup, Vorschau auf CoDCoop 0.6.4.*

Zum Spielen brauchst du Wine oder Proton. Das grafische Setup benötigt glibc 2.35 oder neuer. [Installation mit `install.sh` im Terminal](linux.de.md#terminal-setup-mit-installsh) · [AppImage bei FUSE-Fehlern öffnen](linux.de.md#grafisches-appimage)

<details>
<summary>Zusätzliche Downloads, Sprache und vorhandene Spielstände</summary>

Das Setup lädt bei Bedarf fehlende United-Offensive-Daten oder das deutsche Sprachpaket. Es behält deine Spielstände und vorhandenen Einstellungen standardmäßig bei. Zum Wechseln der Spielsprache führst du das Setup erneut aus. Wenn du dort den Spielernamen oder die Anzeige ändern möchtest, aktiviere die Option zum Ändern vorhandener Einstellungen.

Wenn du im Setup von 0.6.4 einen neuen Spielernamen festlegst, nutze 1–31 Zeichen aus dem Zeichensatz des Spiels, beispielsweise **Jäger** oder **François**. Kann das Setup einen Namen nicht speichern, bittet es dich um eine Korrektur.

Ab 0.6.4 startet der Launcher auf einem deutsch eingestellten Desktop auf Deutsch, solange keine andere Launcher-Sprache gespeichert ist. Über **Sprache** oben rechts kannst du sie ändern. Die Sprache im Spiel stellst du im Setup ein.

</details>

## CoDCoop starten

Klicke am Ende der Installation auf **CoDCoop öffnen**. Beim nächsten Mal findest du **CoDCoop** im Windows-Startmenü oder im Linux-Anwendungsmenü.

![CoDCoop Launcher mit Spiel hosten und Kampagne starten](screenshots/coop-launcher-host-de.png)

*Launcher nach dem Setup, Vorschau auf CoDCoop 0.6.4.*

Fehlt der Menüeintrag, öffne unter Windows **CoDCoop** oder `Start-CoD-Coop.bat` im Spielordner. Unter Linux startest du dort `Start-CoD-Coop.sh`.

Der Launcher startet die gemeinsame CoDCoop-Kampagne mit bereits aktiven Verbesserungen. Ab 0.6.4 steht die Version unter dem Titel. **Installation prüfen** führt eine vollständige Prüfung aus. Beim Starten oder Beitreten setzt **Vorprüfung überspringen** den Start fort. CoDCoop nutzt eine gültige Prüfung erneut und prüft die Dateien bei Bedarf. Lass die Startmission leer, wenn du im Spielmenü eine Mission starten oder laden möchtest.

Mit **Erweiterte Startoptionen → Spiel im Fenster starten** wechselst du leichter zwischen Anwendungen. Die Auflösung kannst du in den Grafikeinstellungen des Spiels einstellen oder im Setup die Option zum Ändern einer vorhandenen Konfiguration aktivieren. Bei lokalem Mesa-Software-Rendering unter Windows passt CoDCoop die Fenstergröße an den Desktop an und merkt sich deine gewählte Auflösung für einen größeren Bildschirm.

<details>
<summary>CoDCoop mit Steam, AnkerGames oder Proton starten</summary>

Öffnet **CoDCoop** für die gemeinsame Kampagne. Beim Beitritt per IP-Adresse öffnet der Launcher ab 0.6.4 automatisch den Abschnitt des Hosts innerhalb der gemeinsamen CoDCoop-Kampagne. In 0.6.3 wählst du die Kampagne des Hosts unter **Erweiterte Startoptionen → Kampagnenvariante**. Unter Linux verwendet der Launcher standardmäßig `wine`. Unter **Wine-/Proton-Befehl** lässt sich ein anderer kompatibler Starter hinterlegen. [AnkerGames und Proton einrichten](linux.de.md#3-das-spiel-über-den-launcher-starten) · [Steam-Overlay einrichten](connect.de.md#steam)

</details>

## Gemeinsam spielen

1. Alle öffnen CoDCoop in derselben Release-Version.
2. Der Host wählt im Launcher **Spiel hosten → Kampagne starten**. Sobald das Spiel offen ist, könnt ihr euch im **Co-op**-Menü in der Lobby treffen oder einer bereits laufenden Mission beitreten.
3. Bei einer Verbindung per Adresse kopiert der Host die Adresse samt Port und schickt sie an die Mitspieler. Sie wählen **Spiel beitreten**, fügen sie unter **Host-Adresse** ein und klicken auf **Kampagne beitreten**. Für Einladungen folgt ihr der [Steam-Anleitung](connect.de.md#steam). Lasst den Launcher für automatische Kampagnenwechsel offen.

[Lobby eröffnen oder Mission beitreten](connect.de.md#hosten-und-beitreten) · [Heimnetz](connect.de.md#im-selben-heimnetz) · [Öffentliche IP](connect.de.md#über-das-internet-per-direkt-ip) · [Steam](connect.de.md#steam) · [Tailscale](connect.de.md#über-tailscale)

<details>
<summary>Kampagnenreihenfolge, Spielstände und alleine testen</summary>

CoDCoop spielt Call of Duty mit SP Improved und danach United Offensive. Nach dem UO-Abspann kann der Launcher die Gruppe nach United Fronts mitnehmen. Falls der Übergang hängt, wählt der Host **Weiter zu United Fronts**. Mit **Kampagne wechseln** kann der Host im laufenden Launcher auch eine andere Kampagne auswählen. Für die Gruppe gilt der Fortschritt des Hosts. Derselbe Host kann den Spielstand später laden.

Du kannst eine Mission alleine testen. Die Coop-Plätze sind für andere Spieler vorgesehen.

</details>

## CoDCoop aktualisieren oder reparieren

1. Schließe das Spiel und den CoDCoop-Launcher.
2. Lade für ein Update das neue Paket für dein System herunter. Unter Windows entpackst du das ganze ZIP und öffnest dessen Setup. Unter Linux öffnest du das neue AppImage. Für eine Reparatur öffnest du das Setup deiner aktuellen Version erneut.
3. Wähle denselben Call-of-Duty-Ordner wie zuvor. Lass die Option zum Anwenden neuer Einstellungen auf die vorhandene Konfiguration deaktiviert, damit deine Einstellungen erhalten bleiben. Gehe weiter zu **Installieren**. Deine Spielstände bleiben im Spielordner.
4. Klicke auf **CoDCoop öffnen** und prüfe die Version unter dem Launcher-Titel. Alle in derselben Spielrunde brauchen diese Version.

Wenn du die vorherige Installation wiederherstellen möchtest, schließe Spiel und Launcher erneut. Wähle im Setup von 0.6.4 denselben Spielordner. Klicke unter Windows auf **Rückgängig …** und prüfe den Pfad im Bestätigungsfenster. Prüfe unter Linux den ausgewählten Pfad im Setup und klicke dann auf **Zurücknehmen**.

## Probleme beheben

| Was du siehst | Erster Schritt |
| --- | --- |
| Das Windows-Setup findet die Suite nicht | Das ganze ZIP entpacken. Der entpackte Ordner sollte sowohl `Install-CoD-Coop.exe` als auch `suite/coop/variants.json` enthalten. |
| Das Setup kann das UO-Basispaket nicht laden | Prüfe die Internetverbindung und versuche es erneut. Kopiere unter Windows mit 0.6.4 die Archivadresse aus den Fehlerdetails des Setups in deinen Browser. Lege `Call-of-Duty-UO-Coop-Ready.zip` unverändert neben `Install-CoD-Coop.exe` und starte das Setup erneut. Wenn du das Archiv unter Linux bereits hast, entpacke es und wähle den Ordner im grafischen AppImage-Setup unter **Optionen für die Offline-Installation → Offline-Basis (optional)**. |
| Der Launcher meldet eine unvollständige Installation | Das passende Setup erneut ausführen und **Installation prüfen** wiederholen. |
| Im Spiel fehlt das **Co-op**-Menü | Über den CoDCoop Launcher starten. Unter Linux prüfen, ob Wine oder Proton die mitgelieferte `ddraw.dll` lädt. [Linux-Hilfe](linux.de.md#1-buffer-overrun-detected-direkt-nach-dem-intro) |
| Steam zeigt **Spacewar**, aber der Mitspieler bleibt im Menü | CoDCoop vor dem Annehmen der Einladung öffnen und auf beiden Rechnern die Kampagne prüfen. [Hilfe zum Beitritt](connect.de.md#probleme-beim-beitritt) |
| United Fronts schließt sich in Foy oder Noville | Diese Karten können das Modelllimit der Engine erreichen. [Bekannte Grenzen](campaign-compatibility.md) |

<details>
<summary>Installation zurücknehmen, getestete Kampagnen und Entwicklung</summary>

- **CoDCoop 0.6.3:** Wähle im Windows-Setup **Letzte Installation zuruecknehmen** oder im Linux-AppImage **Zurücknehmen**.
- **Wenn das Windows-Setup in 0.6.4 ein altes Sicherungsformat meldet:** Bewahre die alten Sicherungsdateien auf. Repariere die Installation mit dem aktuellen Setup, damit es eine neue Sicherung anlegt. Die Rücknahme stellt den Zustand vor dieser Reparatur wieder her. Für die manuelle Wiederherstellung älterer Änderungen brauchst du die ursprünglichen Sicherungen. Eine vollständige Deinstallation setzt einen Installationsverlauf voraus, mit dem das Setup die Originaldateien prüfen kann.
- **Alternative im Linux-Terminal:** Den Terminal-Installer mit `--game "/Pfad/zu/Call of Duty" --rollback latest` starten. [Terminal-Optionen](linux.de.md#terminal-setup-mit-installsh)
- **Vollständige Deinstallation ab 0.6.4:** In 0.6.3 nutzt du die Option zum Zurücknehmen der letzten Installation. Schließe Spiel und Launcher. Öffne das Setup, wähle deinen Spielordner und klicke auf **Deinstallieren …**. Bestätige den im Dialog angezeigten Ordner. Das Setup prüft die aufgezeichneten Installationen, bevor es Originaldateien wiederherstellt. Einstellungen, Spielstände und Sicherungen bleiben erhalten.
- **Deinstallation im Terminal vorab prüfen (ab 0.6.4):** Führe unter Windows in PowerShell `.\Install-CoD-Coop.exe --yes --game "C:\Games\Call of Duty" --uninstall --dry-run` mit deinem Spielpfad aus. Verwende unter Linux `--uninstall --dry-run` mit dem Terminal-Installer. Führe den Befehl nach erfolgreicher Vorschau ohne `--dry-run` aus.
- Vollständige Kampagnendurchläufe stehen noch aus. Die Unterstützung für Call of Duty 2 ist experimentell und liegt außerhalb der Standard-Installer.
- [Getestete Missionen und Kampagnengrenzen](campaign-compatibility.md) · [Änderungsprotokoll](../CHANGELOG.md) · [Build und Tests](development-0.6.md) · [Technische Übergabe](HANDOFF-0.6.md)

</details>

## Danksagung und Lizenzen

CoDCoop ist ein [MIT-lizenzierter](../LICENSE) Fork von [TheTiranix/CoDCoop](https://github.com/TheTiranix/CoDCoop). SP Improved und United Fronts nennen ihre jeweiligen Urheber. Für YAP gelten eine eigene [GPL-3.0-Lizenz](../third_party/yap/LICENSE) und [Hinweise zum Quellcode und zur Kompatibilität](yap-compatibility.md). Call of Duty gehört Activision, die Steam-Komponenten gehören Valve.
