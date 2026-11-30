CALL OF DUTY COOP — INSTALLATION
English | Deutsch below

CoD 2 is experimental and is not installed by the full CoD 1/UO setup.

The combined CoDCoop campaign starts with Call of Duty and SP Improved,
continues through United Offensive and takes the group into United Fronts.
YAP and the additional campaign packages are required. The UO Map Pack remains
an optional classic multiplayer addition; it is not a cooperative campaign.
An owned, complete CoD 1 installation is required. The legacy Ready ZIP supplies
UO content and cannot replace missing original CoD campaign packages. A reviewed
local full payload can repair them. Modified or unknown language/extra PK3 files
are compared as gameplay content unless their exact hashes are approved.

Windows 10/11:
  Download and extract Install-CoD-Coop-Windows-x86_64.zip. Run
  Install-CoD-Coop.exe from the extracted folder and select your existing
  Call of Duty game folder. The matching suite is already beside the installer.
  Existing settings and saves are kept unless you choose to change settings.

Linux:
  Make Install-CoD-Coop-Linux-x86_64.AppImage executable, run it and select
  the game folder. The suite is bundled. For terminal setup, see the release notes.

Open CoDCoop from the application menu or Start-CoD-Coop in the game folder.
Choose Host a game or Join a game in the launcher. Keep the launcher open
as the group moves between campaign chapters.
All players must have the same complete suite. German and English localization
can differ. Steam joining requires Steam and separate signed-in accounts.
Full installation and connection guide: https://benjarogit.github.io/CoDCoop/guide/

Installers verify pinned content and runtime files before reporting success.
Missing files, an incorrect version or the wrong platform launcher must be
repaired first. Successful installation does not certify campaign playthroughs.
See the bilingual project README and acceptance notes for observed tests.

Rollback on Linux: install-linux.py --game PATH --rollback
Windows: use "Roll back last install" in the current setup, or:
Install-CoD-Coop.exe --rollback --yes --game "GAME_FOLDER"
Keep setup backups. Only the latest guarded (schema2) completed setup backup
is supported. Legacy backups require manual recovery; the old low-level
suite-check rollback command is not an approved public recovery route.
Current settings and saves are retained, including edits made after setup.
Changed runtime files or backups are refused before any rollback changes.

--------------------------------------------------------------------------
DEUTSCH

CoD 2 bleibt experimentell und wird vom CoD-1/UO-Komplettsetup nicht installiert.

Die gemeinsame CoDCoop-Kampagne beginnt mit Call of Duty und SP Improved,
fuehrt durch United Offensive und bringt die Gruppe danach zu United Fronts.
YAP und die zusaetzlichen Kampagnenpakete sind erforderlich. Das UO Map Pack bleibt ein
optionaler klassischer Multiplayer-Zusatz und ist keine Coop-Kampagne.
Eine eigene vollstaendige CoD-1-Installation wird vorausgesetzt. Das bisherige
Ready-ZIP liefert UO-Inhalte und ersetzt keine fehlenden Originalkampagnenpakete.
Ein geprueftes lokales Komplettpaket kann sie reparieren. Unbekannte oder geaenderte
Sprach-/Zusatz-PK3s werden ohne ausdruecklich freigegebenen Hash als Spielinhalt
zwischen den Teilnehmern verglichen.

Windows 10/11:
  Install-CoD-Coop-Windows-x86_64.zip herunterladen und entpacken.
  Install-CoD-Coop.exe im entpackten Ordner starten und den vorhandenen
  Call-of-Duty-Spielordner waehlen. Die passende Suite liegt neben der EXE.
  Vorhandene Einstellungen und Spielstaende werden standardmaessig behalten.

Linux:
  Install-CoD-Coop-Linux-x86_64.AppImage ausfuehrbar machen, starten und den
  Spielordner waehlen. Die Suite ist enthalten. Das Terminal-Setup steht im Release.

CoDCoop im Anwendungsmenue oder Start-CoD-Coop im Spielordner oeffnen.
Im Launcher Spiel hosten oder Spiel beitreten waehlen. Den Launcher fuer die
gemeinsamen Kampagnenwechsel offen lassen.
Alle benoetigen denselben vollstaendigen Coop-Stand. Deutsche und englische
Spielsprache duerfen sich unterscheiden. Steam-Beitritt braucht Steam und
getrennte angemeldete Konten.
Vollstaendige Installations- und Verbindungsanleitung: https://benjarogit.github.io/CoDCoop/de/guide/

Der Installer prueft Inhalt und Laufzeitdateien vor einer Erfolgsmeldung.
Fehlende Dateien, falsche Versionen oder ein Launcher fuer das falsche System
muessen zuerst repariert werden. Eine erfolgreiche Installation ist kein
Nachweis eines vollstaendigen Kampagnendurchlaufs. Getestete Faelle stehen in
der zweisprachigen Projektanleitung und den Abnahmenotizen.

Ruecknahme unter Linux: install-linux.py --game PFAD --rollback
Windows: "Letzte Installation zuruecknehmen" im aktuellen Setup, oder:
Install-CoD-Coop.exe --rollback --yes --game "SPIELORDNER"
Sicherungen behalten. Nur die letzte abgeschlossene, gepruefte Schema2-Sicherung
wird unterstuetzt. Alte Sicherungen erfordern manuelle Wiederherstellung; der
alte suite-check-rollback-Befehl ist kein freigegebener oeffentlicher Weg.
Aktuelle Einstellungen/Spielstaende bleiben samt spaeteren Aenderungen erhalten.
Veraenderte Laufzeitdateien/Sicherungen verhindern die Ruecknahme vorab.
