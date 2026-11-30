# CoDCoop 0.6.4

[English](#english) · [Deutsch](#deutsch)

## English

CoDCoop lets two to four players play the Call of Duty (2003) and United
Offensive campaigns together. Start with SP Improved in the combined
CoDCoop campaign, continue through United Offensive, and keep the launcher
open as the group moves into United Fronts.

### Play and connect

- The launcher shows the controls for hosting or joining and the setup steps
  for LAN, Tailscale, Steam, or direct public IPv4. Copied IP addresses
  include the game port. Steam copies the host's Steam address.
- When you join the combined campaign through the launcher using an IP
  address, it opens the chapter the host is already playing.
- The Co-op menu and common connection messages follow your game's English
  or German language setting. The waiting message appears inside the Co-op
  menu and returns to the main menu when you close it. The lobby identifies
  the host. The names of visible teammates appear above their
  characters during missions and can be turned off in the Co-op menu.

### Setup and stability

- Both installers guide you through choosing the existing game folder,
  reviewing settings, and installing. After setup, open **CoDCoop** from
  the completion screen or the system application menu.
- To update, run the new setup on your existing game folder. Rolling back
  restores the previous CoDCoop installation and keeps your saves and settings.
- In setup, **Uninstall…** uses the recorded installation history to verify
  and restore original files while keeping your settings and saves.
- On Windows, setup keeps legacy backup records when you repair an older
  installation. You can roll back the repair. Full uninstall requires
  a verifiable original installation.
- **Skip preliminary check** continues to game startup. CoDCoop reuses a
  successful check when the files are unchanged and checks the required
  files when needed. The launcher version appears below the title.
- The launcher keeps the start and installation check buttons visible on
  smaller displays at high scaling. On Linux, United Offensive profiles can
  start with their saved custom window size.
- On Linux, scrolling the setup form leaves closed lists and number fields unchanged.
- If a campaign using the United Offensive engine was interrupted, the
  launcher shows a short notice and starts with your existing settings.
- Under Windows, campaigns using the United Offensive engine handle
  absolute mouse coordinates from virtual tablets without sudden camera
  jumps. Regular mice retain relative input.
- Fixes a join failure on model paths used in Beyond Rostov and Market Garden.
  United Fronts gets a larger game memory pool on both platforms so larger
  missions have room to load.

### Downloads and guides

- **Windows 10/11 (64-bit).** Extract `Install-CoD-Coop-Windows-x86_64.zip`
  and run `Install-CoD-Coop.exe` from the extracted folder.
- **Linux (x86-64).** Make `Install-CoD-Coop-Linux-x86_64.AppImage`
  executable and open it. Use Wine or a compatible Proton runner for the game.
- Everyone needs a complete Call of Duty installation and the same CoDCoop
  version. For Steam play, sign in to Steam with a separate account on each
  machine. The game shows your configured name if none of your Steam
  display name can be shown in its character set.

The corresponding source for the bundled CoDUO-YAP plugin is supplied as
`CoDUO-YAP-633d5517-source.zip`. The installation folder contains the license
and notice files of every bundled component; the
[license and distribution record](https://github.com/benjarogit/CoDCoop/blob/master/docs/provenance-0.6.4.md)
lists them with their SHA-256 values.

[Installation guide](https://github.com/benjarogit/CoDCoop/blob/master/docs/setup.md) ·
[Update and rollback](https://github.com/benjarogit/CoDCoop/blob/master/docs/setup.md#update-or-repair-codcoop) ·
[Connection guide](https://github.com/benjarogit/CoDCoop/blob/master/docs/connect.md) ·
[Full changelog](https://github.com/benjarogit/CoDCoop/blob/master/CHANGELOG.md) ·
[Campaign compatibility and known limits](https://github.com/benjarogit/CoDCoop/blob/master/docs/campaign-compatibility.md)

## Deutsch

Mit CoDCoop können zwei bis vier Personen die Kampagnen von Call of Duty
(2003) und United Offensive gemeinsam spielen. Die CoDCoop-Kampagne beginnt
mit SP Improved, führt durch United Offensive und bringt die Gruppe
anschließend zu United Fronts. Lasst den Launcher für den Wechsel offen.

### Spielen und verbinden

- Der Launcher zeigt die Bedienelemente zum Hosten oder Beitreten und die
  Einrichtung für Heimnetz, Tailscale, Steam oder direkte öffentliche IPv4.
  Kopierte IP-Adressen enthalten den Spielport. Bei Steam kopiert der
  Launcher die Steam-Adresse des Hosts.
- Beim Beitritt zur gemeinsamen Kampagne per IP-Adresse öffnet der Launcher
  den Abschnitt, den der Host bereits spielt.
- Das Koop-Menü und häufige Verbindungsmeldungen folgen der deutschen oder
  englischen Spielsprache. Der Wartehinweis steht im Koop-Menü. Wenn du es
  schließt, erscheint er wieder im Hauptmenü. Die Lobby kennzeichnet den
  Host. In Missionen stehen die Namen sichtbarer
  Mitspieler über ihren Figuren und lassen sich im Coop-Menü abschalten.

### Installation und Stabilität

- Beide Installer führen durch die Wahl des vorhandenen Spielordners, die
  Einstellungen und die Installation. Öffnet **CoDCoop** danach auf der
  Abschlussseite oder im Anwendungsmenü des Systems.
- Zum Aktualisieren wählst du im neuen Setup den vorhandenen Spielordner.
  Beim Zurücknehmen stellt das Setup die vorige CoDCoop-Installation
  wieder her. Deine Spielstände und Einstellungen bleiben erhalten.
- **Deinstallieren …** prüft den aufgezeichneten Installationsverlauf und
  stellt die Originaldateien wieder her. Eure Einstellungen und Spielstände
  bleiben erhalten.
- Unter Windows bewahrt das Setup bei der Reparatur einer älteren Installation
  die alten Sicherungsprotokolle auf. Die Reparatur lässt sich zurücknehmen.
  Eine vollständige Deinstallation setzt einen prüfbaren Originalzustand voraus.
- **Vorprüfung überspringen** setzt den Spielstart fort. CoDCoop nutzt eine
  erfolgreiche Prüfung erneut, solange die Dateien unverändert sind, und
  prüft die nötigen Dateien bei Bedarf. Die Launcher-Version steht unter
  dem Titel.
- Der Launcher hält die Start- und Prüfknöpfe auch auf kleineren Bildschirmen
  bei hoher Skalierung sichtbar. United-Offensive-Profile können unter Linux
  in ihrer gespeicherten benutzerdefinierten Fenstergröße starten.
- Beim Scrollen durch das Linux-Setup bleiben geschlossene Auswahllisten und Zahlenfelder unverändert.
- Nach einem unterbrochenen Spiel mit der United-Offensive-Engine
  zeigt der Launcher einen kurzen Hinweis und startet mit deinen
  vorhandenen Einstellungen.
- Unter Windows verarbeiten Kampagnen mit der United-Offensive-Engine
  absolute Mauskoordinaten virtueller Tablets ohne plötzliche Kamerasprünge.
  Reguläre Mäuse verwenden weiterhin relative Eingaben.
- Korrigiert einen Beitrittsfehler bei Modellpfaden in Beyond Rostov und
  Market Garden. United Fronts erhält auf beiden Plattformen mehr
  Spielspeicher, damit auch größere Missionen laden.

### Downloads und Anleitungen

- **Windows 10/11 (64 Bit).** Entpackt
  `Install-CoD-Coop-Windows-x86_64.zip` und startet
  `Install-CoD-Coop.exe` im entpackten Ordner.
- **Linux (x86-64).** Macht
  `Install-CoD-Coop-Linux-x86_64.AppImage` ausführbar und öffnet es.
  Zum Spielen braucht ihr Wine oder einen kompatiblen Proton-Starter.
- Alle brauchen eine vollständige Call-of-Duty-Installation und dieselbe
  CoDCoop-Version. Für Steam-Beitritte meldet ihr euch auf jedem Rechner
  mit einem eigenen Steam-Konto an. Kann die Spielschrift deinen Steam-Namen
  gar nicht darstellen, erscheint dein eingestellter Spielername.

Der Quellcode des mitgelieferten CoDUO-YAP-Plugins liegt als
`CoDUO-YAP-633d5517-source.zip` bei. Der Installationsordner enthält die
Lizenz- und Hinweisdateien aller mitgelieferten Komponenten; der
[Lizenz- und Weitergabenachweis](https://github.com/benjarogit/CoDCoop/blob/master/docs/provenance-0.6.4.md)
nennt sie mit ihren SHA-256-Werten.

[Installationsanleitung](https://github.com/benjarogit/CoDCoop/blob/master/docs/setup.de.md) ·
[Aktualisieren und Installation zurücknehmen](https://github.com/benjarogit/CoDCoop/blob/master/docs/setup.de.md#codcoop-aktualisieren-oder-reparieren) ·
[Verbindungsanleitung](https://github.com/benjarogit/CoDCoop/blob/master/docs/connect.de.md) ·
[Vollständiges Änderungsprotokoll](https://github.com/benjarogit/CoDCoop/blob/master/CHANGELOG.md) ·
[Kampagnenkompatibilität und bekannte Grenzen](https://github.com/benjarogit/CoDCoop/blob/master/docs/campaign-compatibility.md)
