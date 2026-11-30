# CoDCoop 0.6 handoff / Übergabe

## 0.6.4 preview acceptance / 0.6.4-Vorschauabnahme

Status as of 2026-11-30 / Stand vom 30.11.2026

### Resume here / Hier weitermachen

[Agent handoff for 0.6.4 / Kompakte Übergabe für 0.6.4](HANDOFF-0.6.4-NEXT.md)

Use candidate 31 at local source commit `aaca7ff9` and launcher build
`6822d3fc` for packaged retests. The installer rebuild, local install,
repair and uninstall checks, update from published v0.6.3 with rollback,
and all four local Windows/Linux host–guest pairings passed over direct
UDP, including four players in the Linux-only run. The 45-minute local
session, original CoD credits-to-Bastogne transition, corrected Linux and
Windows nameplate checks, Linux checkpoint save/reload, Windows guided
first use and the mixed Windows-host UO credits-to-United-Fronts handoff
also passed against the packaged build. The bilingual release-note and
guide revision tested in Chromium is `d45b237d`. The last local release
tag is `v0.6.3`.

The packaged Linux launcher also passed the launcher-to-play path and the
Skip preliminary check path; each session start verified the required
game files. Full campaign coverage, physical display and input, hosted CI
at the release source revision, external connections over a verified
independent route, and redistribution evidence remain open. The
connection test should resume once an independent second Internet path is
verified.

Verwende für Paketnachtests Kandidat 31 aus dem lokalen Quellcommit
`aaca7ff9` mit Launcher-Build `6822d3fc`. Der Installer-Neubau, die
lokale Installation, Reparatur und Deinstallation, das Update von der
veröffentlichten v0.6.3 mit anschließender Rücknahme und alle vier lokalen
Windows-/Linux-Paarungen über direktes UDP bestanden. Am reinen Linux-Lauf
nahmen vier Spieler teil. Der 45-Minuten-Lauf, der Übergang vom Abspann
des ursprünglichen CoD nach Bastogne, die korrigierten Namensanzeigen
unter Linux und Windows, Speichern und Laden des Linux-Checkpoints, die
geführte Windows-Erstinstallation und der gemischte Übergang vom
UO-Abspann zum United-Fronts-Intro mit Windows-Host bestanden ebenfalls
mit dem Paketstand. Die in Chromium geprüften zweisprachigen
Versionshinweise und Anleitungen haben den Stand `d45b237d`. Der letzte
lokale Release-Tag ist `v0.6.3`.

Der gepackte Linux-Launcher bestand außerdem den Weg vom Launcher ins
Spiel und den Weg mit übersprungener Vorprüfung; jeder Sitzungsstart
prüfte die erforderlichen Spieldateien. Der vollständige
Kampagnendurchlauf, Anzeige und Eingabe auf echter Hardware, gehostete CI
am Release-Quellstand, externe Verbindungen über einen nachgewiesenen
unabhängigen Internetzugang und Nachweise zur Weitergabe stehen aus. Der
Verbindungstest setzt einen nachgewiesenen zweiten Internetweg voraus.

[Candidate 31 artifacts / Artefakte von Kandidat 31](../run/qa-mainline064-run31/evidence/candidate-artifact-inventory31.json) ·
[Installer rebuild / Installer-Neubau](../run/qa-mainline064-run31/evidence/installer-rebuild.json) ·
[Local platform matrix / Lokale Plattformmatrix](../run/qa-mainline064-run31/evidence/local-platform-matrix31.json) ·
[Release documentation check / Release-Dokumentationsprüfung](../run/qa-mainline064-run31/evidence/site-browser-release-notes-exact.json) ·
[Release readiness / Release-Reife](release-readiness-0.6.4.md)

### Earlier candidate baseline / Frühere Referenzkandidaten

Candidate 30 at local commit `1d2db0ec` has verified archives and completed Linux and Windows install, repair and uninstall checks. Candidate 28 at `c9951af9` remains the baseline for the earlier multiplayer and campaign runs.
The candidate 28 Linux AppImage passed archive verification, the setup input retest,
and the install/repair/uninstall cycle. A second build of the frozen
Linux setup matched all 946 checked AppDir entries, reusing the staged
game payload. In a separate test, repeating the outer packaging produced
the same AppImage bytes. The candidate 28 Windows archive and both game payloads are
byte-identical to candidate 27. The version `0.6.4` matches across both
frozen launcher modules, suite manifests, installation checks, release
notes and changelog. The local runtime acceptance
on those payloads covers both mixed host roles and both same-platform
pairs. Candidate 28's exact-commit suite recorded 416 Python/Qt passes
and 55 skips.

The corrected four-player test passed in UO Training over Linux/Wine
loopback UDP. The host counted four players. Each guest retained a
distinct slot and continued receiving snapshots. All game processes exited
normally. The first
observer had waited for a field in the wrong state file. Both scratch
fixtures were removed. A targeted run started on the UO credits map.
The Windows 11 QEMU host advanced to United Fronts Intro and the
Linux/Wine guest automatically rejoined over local UDP forwarding.
Both players were in the new mission 28.1 seconds after the host
reported the end of the credits. All four game processes
exited normally. The 45-minute Linux/Wine Training session passed
over loopback UDP. Across 270 samples, host time and guest snapshots
advanced and the guest kept its slot. Both games exited normally. Local
reconstruction reproduced both complete suite
inventories with 20 inputs from the separate QA folder and the pinned Steam
DLL from the test package. The intact package inventories are unchanged.
Full campaign playthrough, longer stability runs, physical display/input
acceptance, live external transports,
hosted exact-head CI, and evidence for redistribution are open. The
connection test should resume once an independent second Internet path
is verified. The packages remain internal pending release approval.

Für Kandidat 30 im lokalen Commit `1d2db0ec` sind Archivprüfung, Installation, Reparatur und Deinstallation unter Linux und Windows abgeschlossen. Kandidat 28 bei `c9951af9` bleibt die Referenz für die früheren Mehrspieler- und Kampagnenläufe.
Das Linux-AppImage von Kandidat 28 bestand Archivprüfung, Eingabe-Nachtest des Setups,
Neuinstallation, Reparatur und Deinstallation. Ein zweiter Build des
gebündelten Linux-Setups ergab mit denselben vorbereiteten Spieldateien
946 identische geprüfte AppDir-Einträge. Die separat wiederholte Paketierung
ergab dasselbe AppImage. Das Windows-Archiv von Kandidat 28 und die Spielinhalte beider
Plattformen sind bytegleich zu Kandidat 27. Die eingebetteten Module
beider Launcher, die Suite-Manifeste, die Installationsprüfungen, die
Versionshinweise und das Änderungsprotokoll weisen `0.6.4` aus. Die
lokalen Laufzeittests mit diesen Spielinhalten decken beide gemischten
Host-Rollen und je ein Spielpaar unter Windows und Linux ab. Der Quelltest für den exakten
Commit von Kandidat 28 meldete 416 bestandene und 55 übersprungene
Python-/Qt-Tests.

Der korrigierte Vier-Spieler-Test bestand in UO Training über Loopback-UDP
unter Linux/Wine. Der Host zählte vier Spieler. Alle Gäste behielten
unterschiedliche Slots und empfingen weiter Spielzustände. Alle
Spielprozesse endeten regulär. Der erste Beobachter hatte auf ein Feld in
der falschen Laufzeitdatei gewartet. Beide Testordner wurden entfernt.
Ein gezielter Lauf startete auf der UO-Abspannkarte. Der Windows-11-Host
in QEMU wechselte zum United-Fronts-Intro. Der Linux/Wine-Gast trat über
lokale UDP-Weiterleitung automatisch wieder bei. Beide waren 28,1
Sekunden nach der Abspannmeldung des Hosts in der neuen Mission. Alle vier
Spielprozesse endeten regulär. Der 45-Minuten-Lauf in Training unter
Linux/Wine bestand über Loopback-UDP. Über 270 Messpunkte liefen
Host-Zeit und Gast-Spielzustände weiter. Der Gast behielt seinen Slot
und beide Spiele endeten regulär.
Die lokale
Rekonstruktion ergab für beide Plattformen die vollständige Suite-Dateiliste.
Sie verwendete 20 Dateien aus dem separaten QA-Ordner und die festgelegte
Steam-DLL aus dem Testpaket. Die Paketdateilisten selbst bleiben unverändert.
Der vollständige Kampagnendurchlauf, längere Stabilitätstests, die
Abnahme von Anzeige und Eingabe auf echter Hardware, externe
Verbindungswege, gehostete CI am exakten Commit und Nachweise zur
Weitergabe sind offen. Der externe Verbindungstest setzt einen
nachgewiesenen zweiten Internetweg voraus. Die Pakete bleiben bis zur
Release-Freigabe intern.

[Release readiness and open criteria / Release-Reife und offene Kriterien](release-readiness-0.6.4.md) ·
[Candidate 28 package evidence / Paketnachweis von Kandidat 28](../run/qa-mainline064-run28/evidence/integrated-package-result.json) ·
[Repeated Linux setup build / Wiederholter Linux-Setup-Build](../run/qa-mainline064-run28/evidence/appdir-rebuild-result.json) ·
[Version audit / Versionsabgleich](../run/qa-mainline064-run28/evidence/version-consistency.json) ·
[Local runtime acceptance / Lokale Laufzeitabnahme](../run/qa-mainline064-run27/evidence/native-acceptance.json) ·
[External test preflight / Vorprüfung für externe Verbindungen](../run/qa-mainline064-run27/evidence/external-connectivity-preflight.json) ·
[First four-player observer / Erster Vier-Spieler-Beobachter](../run/qa-mainline064-run28/evidence/installed-four-player/result.json) ·
[Four-player retest / Vier-Spieler-Nachtest](../run/qa-mainline064-run28/evidence/installed-four-player-run2/result.json) ·
[Candidate 28 UO credits handoff / Übergang nach dem UO-Abspann](../run/qa-mainline064-run28/evidence/windows-host-credits/mixed-credits-reconnect.json) ·
[45-minute Training session / 45 Minuten in Training](../run/qa-mainline064-run28/evidence/installed-session-soak/result.json) ·
[Local input reconstruction / Rekonstruktion aus lokalen Testdateien](../run/qa-mainline064-run28/evidence/local-reconstruction-result.json)

**Candidate 28 bilingual website check / Zweisprachige Website-Prüfung.**
The exact candidate commit built eight Pages screens locally. Chromium
opened all eight and verified 278 internal references. Both languages
passed terminal clipboard copy, active guide navigation and image-viewer
focus restoration. The setup and changed-files screenshot links point
to distinct local assets for each language.
Release asset links and counts used a mocked response, including a
missing-asset fallback. The site was not deployed. /
Aus dem exakten Kandidatencommit wurden lokal acht Pages-Seiten gebaut.
Chromium öffnete alle acht und prüfte 278 interne Verweise. In beiden
Sprachen bestanden Terminal-Kopieren, aktive Ankernavigation und
Fokusrückgabe im Bildbetrachter. Die Bildverweise für Setup und
Dateiprüfung zeigen auf separate Dateien je Sprache.
Downloadlinks und Zähler nutzten eine simulierte Antwort, einschließlich
des Ersatzlinks bei einer fehlenden Datei. Die Website wurde nicht
bereitgestellt.
[Website browser test / Browserprüfung der Website](../run/qa-mainline064-run28/evidence/site-browser-audit.json)

The guide images now use four host/join captures from the packaged Linux
launcher, two from the staged Linux setup verified against the packaged
executable, and four from the current Windows setup EXE in Wine/Xvfb.
Both languages use example game paths. The Anker changed-files images
keep their original English and German captures. A fresh Chromium check
of the candidate site with six changed images passed all 278 internal
references again. All four Windows recaptures match the existing files
byte for byte. /
Die Anleitungen nutzen jetzt vier Host-/Gast-Aufnahmen aus dem gepackten
Linux-Launcher, zwei aus dem Linux-Setup mit geprüfter Paketprüfsumme
der Programmdatei und vier aus dem aktuellen Windows-Setup unter
Wine/Xvfb. Beide Sprachen verwenden Beispiel-Spielpfade. Die Anker-Bilder
zur Dateiwarnung bleiben in ihrer originalen englischen und deutschen
Fassung erhalten. Der erneute Chromium-Test der Kandidatenwebsite mit
sechs geänderten Bildern bestätigte wieder alle 278 internen Verweise.
Die vier neu aufgenommenen Windows-Bilder sind bytegleich zu den bisherigen.
[Image inventory / Bildinventar](../run/qa-mainline064-run28/evidence/guide-screenshot-refresh.json) ·
[Browser retest / Browser-Nachtest](../run/qa-mainline064-run28/evidence/site-browser-refreshed-assets.json)

The six changed assets and two startup guides are recorded in local
commit `c78c8991` on `release/0.6.4-candidate28-guides`. A Chromium run
built directly from that commit verified all 278 local references.
Release metadata used a simulated response. Package sources were
untouched. /
Die sechs geänderten Bilder und beide Startanleitungen stehen im
lokalen Commit `c78c8991` auf `release/0.6.4-candidate28-guides`.
Der Chromium-Test mit einem Build aus diesem Commit bestätigte alle
278 internen Verweise. Release-Daten kamen aus einer simulierten Antwort.
Die Paketquellen sind unverändert.
[Guide Git commit / Git-Commit der Anleitungen](../run/qa-mainline064-run28/evidence/guide-source-commit.json) ·
[Guide commit browser test / Browserprüfung des Anleitungscommits](../run/qa-mainline064-run28/evidence/site-browser-guide-commit.json)



**Candidate 28 campaign route / Kampagnenfolge in Kandidat 28.**
Static checks verified the locked mainline overlay in both packages.
It declares Berlin, the original ending movie and credits alias,
Bastogne, the United Offensive credits and United Fronts. Both
Linux/Wine players started on the original credits alias and reached
Bastogne 335.54 seconds after the guest was ready. Neither game
restarted during the transition. After the intro, movement commands
moved slot 0 by 16.835 units and slot 1 by 16.436. Both games exited
normally. The full campaign playthrough remains open. /
Die Prüfung bestätigte das Hauptkampagnen-Overlay in beiden Paketen
anhand der hinterlegten Prüfsummen. Es enthält die Abfolge Berlin,
ursprünglicher Abspannfilm und Abspannkarte, Bastogne, UO-Abspann und
United Fronts. Beide Linux/Wine-Spieler starteten auf der ursprünglichen
CoD-Abspannkarte und erreichten Bastogne 335,54 Sekunden nach der
Gastbereitschaft. Beide Spielprozesse blieben während des Übergangs
erhalten. Nach dem Intro bewegten Befehle Slot 0 um 16,835
und Slot 1 um 16,436 Einheiten. Beide Spiele endeten regulär. Der
Kampagnengesamtdurchlauf steht aus.
[Packaged route / Kampagnenfolge im Paket](../run/qa-mainline064-run28/evidence/packaged-campaign-route.json) ·
[Bastogne runtime proof / Bastogne-Laufzeitnachweis](../run/qa-mainline064-run28/evidence/installed-cod1-credits/result.json)

**Candidate 28 upstream reconciliation / Upstream-Abgleich für Kandidat 28.**
The project's upstream check fetched the direct fork, Open CoD:UO, YAP
and Co-op Anything. All four heads matched the candidate 22 review.
Candidate history contains the selected Steam identity, solo save-load,
host trigger, error logging and animation work. It retains the scoped
approved-model check on join. The upstream lobby also targets CoD2.
The candidate's own in-game lobby already passed the local reconnect
test on its carried runtime. The archived YAP source contains the
focus registration and absolute tablet handling used by the tested DLL.
Co-op Anything changed two QA playbooks in the reviewed paths. The
pinned relay and reviewed skill files have identical content. The
guidance to verify that both players can move after an intro is covered
by the queued Bastogne check. No code was integrated in this review. /
Der Projektabgleich holte den direkten Fork, Open CoD:UO, YAP und
Co-op Anything. Alle vier Stände entsprechen dem Abgleich für Kandidat
22. Die Kandidatenhistorie enthält die übernommenen Änderungen für
Steam-Identität, Solo-Laden, Host-Trigger, Fehlerlogs und Animationen.
Die gezielte Modellprüfung beim Beitritt bleibt wirksam. Die Upstream-Lobby
deckt auch CoD2 ab. Die eigene Lobby im Spiel bestand bereits den lokalen
Wiederbeitritt mit der übernommenen Laufzeit. Der archivierte
YAP-Quellcode enthält die Fokusregistrierung und die Verarbeitung
absoluter Tabletteingabe aus der geprüften DLL. Bei Co-op Anything
haben sich in den geprüften Pfaden zwei QA-Playbooks geändert. Relay und
die geprüften Skilldateien sind inhaltlich gleich. Die Empfehlung, die
Bewegung beider Spieler nach einem Intro zu prüfen, greift der geplante
Bastogne-Lauf auf. Dieser Abgleich hat keinen Anwendungscode übernommen.
[Upstream review / Upstream-Abgleich](../run/qa-mainline064-run28/evidence/upstream-candidate28-reconciliation.json) ·
[Fetch and history / Abruf und Historie](../run/qa-mainline064-run28/evidence/upstream-current.log)

**Candidate 28 startup prompts / Startmeldungen in Kandidat 28.**
The locked CoD1 and UO executables from both packages match both guarded
hardware-dialog call sites per engine. This is a static check. Actual
CoD1 hardware change and remaining physical graphics behavior still
need runtime checks. The bilingual Linux guide now explains managed
startup after an interrupted game and the exact launcher notice. It
keeps the yes/no/cancel help for a direct base-game start. The three
focused source tests for stale-marker handling passed, as did the local
Chromium check with the revised guides. /
Die geprüften CoD1- und UO-Dateien aus beiden Paketen stimmen pro Engine
an beiden abgesicherten Aufrufstellen der Hardware-Abfrage überein.
Das ist ein statischer Nachweis. Die Abfrage mit einem tatsächlichen
CoD1-Hardwarewechsel und die übrigen Grafikprüfungen auf echter Hardware
stehen aus. Die zweisprachige Linux-Anleitung erklärt den Start über den
Launcher nach einer Unterbrechung und zeigt den genauen Hinweis.
Für den direkten Spielstart erklärt sie die drei Dialogoptionen. Drei
gezielte Quelltests für alte Markierungsdateien und die lokale
Chromium-Prüfung der neuen Texte bestanden.
[Exact executable checks / Prüfung der Programmdateien](../run/qa-mainline064-run28/evidence/hardware-dialog-site-audit.json) ·
[Marker checks / Markierungsprüfung](../run/qa-mainline064-run28/evidence/startup-guidance-check.json) ·
[Website retest / Website-Nachtest](../run/qa-mainline064-run28/evidence/site-browser-startup-guidance.json)

**Native Windows source test / Nativer Windows-Quelltest.**
The candidate 28 Python suite ran natively in Windows 11 QEMU with
embedded Python 3.11.9, PySide6 6.12.0 and cryptography 50.0.2. The
first log lists two failures, five errors and 63 skips. Three renderer
tests altered the global platform seen by pathlib, the simulated Linux
Tailscale test assumed a POSIX absolute path, and one fixture required
the Linux copy tool. The quick-check worker also imported an old module
from the reused interpreter's search path. The three test files now use
scoped platform assumptions. The retest used an isolated embedded
interpreter with the candidate tools and the three test updates. This
does not change the release package bytes or replace hosted Python
3.12 CI. /
Die Python-Suite von Kandidat 28 lief nativ in Windows 11 QEMU mit
eingebettetem Python 3.11.9, PySide6 6.12.0 und cryptography 50.0.2.
Das erste Protokoll meldet zwei fehlgeschlagene, fünf fehlerbehaftete
und 63 übersprungene Tests. Drei Rendertests änderten die Plattform
global und betrafen damit pathlib. Der simulierte Linux-Tailscale-Test
erwartete einen absoluten POSIX-Pfad und ein Testordner brauchte das
Linux-Kopierprogramm. Der Prüfprozess importierte außerdem ein altes
Modul aus dem Suchpfad des verwendeten Interpreters. Die drei
Testdateien begrenzen ihre Plattformannahmen jetzt auf den jeweiligen
Test. Der Nachtest lief mit isoliertem eingebettetem Python, den
Kandidatenwerkzeugen und den drei Teständerungen. Die Release-Pakete
bleiben bytegleich. Die gehostete CI mit Python 3.12 steht weiter aus.
[Windows first run / Erster Windows-Lauf](../run/qa-mainline064-run28/evidence/windows-source-qa/unittest.log)

The isolated retest removed all first-run failures. Its 459 tests
reported 64 skips and one new intermittent error in the 300-request
lobby bridge fixture. The Python stand-in read the atomic ACK with
plain `Path.read_text()`, which can collide with Windows file sharing.
The updated test uses the same shared-read flags as the native reader
and waits for each expected serial to be consumed. The full Windows
retest with that change finished OK (459 tests, 64 skips). The final
post-restart check uses the shared reader as well. That version passed
the focused 300-request test separately on Linux and Windows.
The four test files are in local commit `7be358c1`, based on the
guide commit. The runtime and package sources were unchanged. /
Der isolierte Nachtest beseitigte die Fehler des ersten Laufs. In 459
Tests meldete er 64 übersprungene Fälle und einen neuen sporadischen
Fehler im Lobby-Bridge-Test mit 300 Anfragen. Der Python-Test las die
atomar geschriebene Bestätigung per `Path.read_text()`. Dieser Zugriff
kann mit der Windows-Dateifreigabe kollidieren. Der Test liest jetzt
mit denselben Freigaben wie der native Reader und wartet darauf, dass
jede erwartete Seriennummer verarbeitet wurde. Der vollständige
Windows-Nachtest mit dieser Änderung meldete OK (459 Tests, 64
übersprungen). Die Prüfung nach dem Neustart nutzt ebenfalls den
gemeinsamen Leseweg. Diese Fassung bestand den gezielten Test mit 300
Anfragen separat unter Linux und Windows. Die vier Testdateien stehen
im lokalen Commit `7be358c1` auf Basis des Anleitungscommits. Laufzeit
und Paketquellen sind unverändert.
[Windows isolated retest / Isolierter Windows-Nachtest](../run/qa-mainline064-run28/evidence/windows-source-qa-run2/unittest.log) ·
[Full Windows result / Vollständiger Windows-Nachtest](../run/qa-mainline064-run28/evidence/windows-source-qa-run3/result.json) ·
[Final bridge check / Abschließender Bridge-Test](../run/qa-mainline064-run28/evidence/windows-bridge-targeted-run6/result.json) ·
[Test Git commit / Git-Commit der Tests](../run/qa-mainline064-run28/evidence/test-source-commit.json)

The complete Python/Qt suite from the exact local follow-up commit
`7be358c1` finished on Linux with Python 3.12.16, PySide6 6.12.0 and
cryptography 50.0.2. The log reports OK with 471 tests and 55 skips.
The same commit passed in Windows 11 QEMU with Python 3.12.10 and the
pinned dependencies (459 tests, 64 skips). Both workspaces were
removed. Hosted CI remains open. /
Die vollständige Python-/Qt-Suite aus dem exakten lokalen Folgecommit
`7be358c1` lief unter Linux mit Python 3.12.16, PySide6 6.12.0 und
cryptography 50.0.2. Das Protokoll meldet OK mit 471 Tests und 55
übersprungenen Fällen. Derselbe Commit bestand in Windows 11 QEMU mit
Python 3.12.10 und den festgelegten Abhängigkeiten (459 Tests, 64
übersprungen). Beide Testordner wurden entfernt. Die gehostete CI steht
noch aus.
[Exact follow-up Linux suite / Linux-Suite aus dem Folgecommit](../run/qa-mainline064-run28/evidence/exact-qa-followup-linux/result.json) ·
[Exact follow-up Windows suite / Windows-Suite aus dem Folgecommit](../run/qa-mainline064-run28/evidence/windows-source-qa312/result.json)



Five separate C++ fixtures built from the exact candidate passed in the
native Windows 11 QEMU guest. They cover DObj calling conventions,
the script-pool hook, asset bootstrap, lobby encoding and installer
game-folder discovery. The discovery fixture includes AnkerGames and a
Unicode Steam-library path. The native probe directory was removed. /
Fünf separate C++-Prüfprogramme aus dem exakten Kandidatenstand
bestanden im Windows-11-Gast. Sie decken DObj-Aufrufkonventionen,
den Skriptpool-Hook, das Laden von Spielressourcen, Lobby-Namen und
die Spielordnersuche des Installers ab. Die Ordnersuche umfasst
AnkerGames und einen Steam-Bibliothekspfad mit Unicode. Das temporäre
Prüfverzeichnis wurde entfernt.
[Native Windows probes / Native Windows-Prüfprogramme](../run/qa-mainline064-run28/evidence/windows-native-probes/result.json)

The separate Windows installer run used the packaged suite checker and
four probes built from the exact candidate source. It reported OK with
53 tests and three skips. The run covers receipt interoperability,
locale retirement, rollback and WinINet loopback download interruption
and resume. The skipped cases require a case-sensitive Wine filesystem
or explicitly configured old checker binaries. The temporary folder was
removed. /
Der separate Windows-Installerlauf nutzte den gepackten Suite-Checker
und vier Prüfprogramme aus dem exakten Kandidatenstand. Er meldete OK
mit 53 Tests und drei übersprungenen Fällen. Geprüft wurden die
Zusammenarbeit mit Installationsbelegen, Sprachdateien, Rückabwicklung
und Unterbrechung sowie Fortsetzung eines WinINet-Downloads über
Loopback. Die übersprungenen Fälle setzen ein Wine-Dateisystem mit
Groß-/Kleinschreibung oder explizit konfigurierte alte Prüfer voraus.
Das temporäre Verzeichnis wurde entfernt.
[Native installer fixtures / Native Installer-Prüfungen](../run/qa-mainline064-run28/evidence/windows-native-installer-probes/result.json)



**Candidate 28 nested package content / Verschachtelte Paketinhalte.**
A static audit verified all 22 locked PK3 hashes in each platform staging
tree. The matching archives were inspected once, covering 8,172 PK3 file
entries. The audit also examined the staged Linux AppDir and the outer
PyInstaller tables in the Linux setup and both launchers. No flagged
filenames or credential indicators appeared in scope, including 94
small configuration records. Executable code and deeper embedded
contents were outside this audit. Distribution rights remain open. /
Eine statische Prüfung bestätigte je Plattform alle 22 hinterlegten
PK3-Prüfsummen. Die übereinstimmenden Archive wurden einmal untersucht.
Dabei wurden 8.172 PK3-Dateieinträge erfasst. Die Prüfung umfasste
außerdem den vorbereiteten Linux-AppDir und die äußeren
PyInstaller-Dateitabellen des Linux-Setups und beider Launcher. Im
geprüften Umfang gab es keine auffälligen Dateinamen oder Hinweise auf
Zugangsdaten, auch in 94 kleinen Konfigurationseinträgen. Ausführbarer
Code und tiefer eingebettete Inhalte sind separat zu betrachten. Die
Weitergaberechte bleiben offen.
[Nested content audit / Prüfung verschachtelter Inhalte](../run/qa-mainline064-run28/evidence/nested-package-content-audit.json)

**Candidate 28 compact launcher finding and candidate 29 source fix /
Launcher bei hoher Skalierung und Quellkorrektur für Kandidat 29.**
The packaged launchers fit the sampled Linux Xvfb and Windows 11
QEMU work areas. In the German 200% Windows capture at 1024×768,
the 976×704 launcher client showed a horizontal scrollbar below the
form. Start and verification were still visible. Source diagnostics
also reproduced horizontal scrolling on a 488-logical-pixel Linux
launcher, with the game-folder row and the Steam row setting the
minimum width. The candidate 29 source lets the folder field shrink
and wraps long address rows and hints. On Linux, the new regression
fails on the old code and the 40 launcher tests pass on the new code.
The test fixes width at 488 logical pixels and checks both languages,
hosting methods, joining, advanced controls and the start button
bounds. The Windows offscreen test used fallback font metrics and
reported overflowing geometry. Native Windows Qt at 200% confirmed that
the horizontal scrollbar was gone, but revealed that selecting Tailscale as
host could leave the setup action below the viewport. Source commit
`a518eea0` scrolls the guide into view when opened and prioritizes its
action when the guide exceeds the available height. All 40 launcher tests
passed on Linux and Windows 11 QEMU with native Qt at 200%. The rebuilt
launchers and packages need their artifact-level retests. Candidate 28
keeps its original package hashes. /
Die gepackten Launcher passten auf die geprüften Arbeitsflächen unter
Linux/Xvfb und Windows 11 QEMU. Die deutsche Windows-Aufnahme bei
1024×768 und 200 % zeigte in der 976×704 großen Fensterfläche einen
horizontalen Scrollbalken unter dem Formular. Start und Installationsprüfung
blieben sichtbar. Die Quellprüfung reproduzierte das Scrollen unter Linux
bei 488 logischen Pixeln Fensterbreite. Kandidat 29 lässt das Ordnerfeld
schrumpfen und bricht lange Adresszeilen und Hinweise um. Der Regressionstest
prüft bei 488 logischen Pixeln beide Sprachen, die Verbindungswege,
die Gastansicht, erweiterte Optionen und die Position des Startknopfs.
Die Windows-Offscreen-Prüfung benutzte Ersatzschriftmaße. Natives Windows-Qt
bei 200 % bestätigte die horizontale Korrektur und zeigte, dass der
Einrichtungsknopf bei der Tailscale-Auswahl als Host unterhalb des sichtbaren
Bereichs liegen konnte. Commit `a518eea0` scrollt beim Öffnen zum Leitfaden
und scrollt bei wenig Platz direkt zur Schaltfläche. Alle 40 Launcher-Tests
bestanden unter Linux. Unter Windows 11 QEMU bestanden ebenfalls alle 40 Tests mit nativem Qt bei 200 %.
Die Nachtests mit neu gebauten Launchern und Paketen stehen aus.
Die Paketprüfsummen von Kandidat 28 bleiben erhalten.
[Windows capture / Windows-Aufnahme](../run/qa-mainline064-run28/evidence/windows-launcher-scaling/de-2.png) ·
[Source / Quellstand](../run/qa-mainline064-run29/evidence/source-commit.json) ·
[Linux launcher tests / Linux-Launcher-Tests](../run/qa-mainline064-run28/evidence/linux-launcher-tailscale-layout.log) ·
[Windows source tests / Windows-Quelltests](../run/qa-mainline064-run28/evidence/windows-launcher-layout-native-run2/result.json)

**Candidate 28 Linux game display / Linux-Spielanzeige in Kandidat 28.**
Eight of ten installed Pathfinder display cases passed on Wine with private
Xvfb and software OpenGL, including 5120×1440 windowed, the 800×600 restart
and 1920×1080 borderless. At 3840×2160 the renderer logged the requested
window size, but the mission readiness check timed out. At 1920×1080
fullscreen Wine loaded OpenGL and the game rejected the selected legacy
modes. The 4K retry reached Pathfinder after 134.06 seconds, retained the
requested configuration and exited normally. /
Acht von zehn Anzeigefällen des installierten Spiels in Pathfinder bestanden
unter Wine mit privatem Xvfb und Software-OpenGL, darunter 5120×1440 im
Fenster, der Neustart bei 800×600 und 1920×1080 randlos. Bei 3840×2160
meldete der Renderer die angeforderten Fenstermaße, aber die
Bereitschaftsprüfung der Mission erreichte ihr Zeitlimit. Bei 1920×1080
im Vollbild lud Wine OpenGL, worauf das Spiel die gewählten alten
Grafikmodi verwarf. Im 4K-Gegentest war Pathfinder nach 134,06 Sekunden
bereit. Das Spiel behielt die Anzeigeeinstellungen und endete regulär.
[Display matrix / Anzeigematrix](../run/qa-mainline064-run28/evidence/installed-display/result.json)

With the candidate 28 binaries, passing the saved 1920×1080 custom
fullscreen mode on the command line brought Pathfinder up in 27.16
seconds and produced a normal exit. Candidate 30 source commit `1d2db0ec`
passes explicitly saved custom fullscreen preferences to the UO renderer
on Linux/Wine. Automatic modes and the launcher's windowed override are
covered by the regression test. Candidate 30 passed its installed Linux fullscreen check. /
Mit den Binärdateien von Kandidat 28 startete Pathfinder bei explizit
übergebenem Vollbildmodus 1920×1080 nach 27,16 Sekunden und endete
regulär. Quellcommit `1d2db0ec` für Kandidat 30 übergibt ausdrücklich
gespeicherte benutzerdefinierte Vollbildmaße unter Linux/Wine an den
UO-Renderer. Der Regressionstest prüft auch Automatikmodi und das
Erzwingen des Fenstermodus über den Launcher. Der Vollbildstart aus dem installierten Linux-Paket für Kandidat 30 ist geprüft.
[Fullscreen retest / Vollbild-Gegentest](../run/qa-mainline064-run28/evidence/installed-display-retry/1920x1080-fullscreen/result.json) ·
[Candidate 30 source / Quellstand](../run/qa-mainline064-run30/evidence/source-commit.json) ·
[4K retest / 4K-Gegentest](../run/qa-mainline064-run28/evidence/installed-display-retry/3840x2160/result.json)

The exact candidate 30 source passed the Linux Python 3.12 suite
with 472 cases and 55 skips. Windows 11 QEMU passed the 53 launcher GUI
and argument tests with native Qt at 200%. /
Der genaue Quellstand für Kandidat 30 bestand den Linux-Testlauf mit
Python 3.12 mit 472 Fällen und 55 übersprungenen Fällen. Windows 11
QEMU bestand die 53 Launcher- und Argumenttests mit nativem Qt bei 200 %.
[Linux suite / Linux-Testlauf](../run/qa-mainline064-run30/evidence/exact-qa-followup-linux/result.json) ·
[Windows launcher / Windows-Launcher](../run/qa-mainline064-run30/evidence/windows-launcher-display-native/result.json)

All 36 C++ fixtures listed for AddressSanitizer and
UndefinedBehaviorSanitizer in the workflow passed locally at candidate
30 commit `1d2db0ec`. This covers the native regression fixtures,
including nameplate rules, before practical platform acceptance. /
Alle 36 C++-Prüffälle, für die der Workflow AddressSanitizer und
UndefinedBehaviorSanitizer vorsieht, bestanden lokal am Commit
`1d2db0ec`. Darunter sind die Regeln für Namensanzeigen. Die praktische
Abnahme auf den Zielplattformen bleibt ein eigener Schritt.
[C++ fixtures / C++-Prüffälle](../run/qa-mainline064-run30/evidence/exact-native-sanitizers/result.json)

The full Python 3.12 source suite at the same commit ran in Windows 11
QEMU with 395 passes and 65 skips. This is separate from the native Qt
200% run of the 53 focused launcher tests. /
Der vollständige Python-3.12-Quelltestlauf am selben Commit lief unter
Windows 11 QEMU mit 395 bestandenen und 65 übersprungenen Fällen.
Die 53 gezielten Launcher-Tests mit nativem Qt bei 200 % liefen separat.
[Windows source suite / Windows-Quelltestlauf](../run/qa-mainline064-run30/evidence/windows-source-qa312/result.json)


Candidate 30 passed the archive and embedded-file digest checks. The
launchers have build ID `9844d79f`. The game payload and YAP source archive
match candidate 28. The first installed Linux fullscreen attempt exited with code 53.
The reduced installation fixture lacked the original Miles audio DLL
imported by both game executables. The repeat included the original audio files and logged them loading.
The installed launcher read the saved 1920×1080 fullscreen profile,
reached Pathfinder in 17.16 seconds and exited normally with the settings
retained. Install, repair and uninstall completed in both runs. In the
repeat, 45 original entries were restored and two personal files retained. The staged German Linux launcher showed
both the Tailscale action and Start Campaign after selecting Tailscale
at 1366×768 and 200%. /
Kandidat 30 bestand die Prüfung der Archive und ihrer Dateiprüfsummen.
Die Launcher zeigen Build `9844d79f`. Spielinhalte und YAP-Quellarchiv
entsprechen Kandidat 28. Der erste Start aus der neu installierten Linux-Testkopie endete mit
Code 53. Der reduzierten Testkopie fehlte die Miles-Audio-DLL, die beide
Spielprogramme importieren. Im Wiederholungslauf wurden die Originalaudiodateien nachweislich geladen.
Der installierte Launcher übernahm das gespeicherte Vollbildprofil mit
1920×1080. Pathfinder war nach 17,16 Sekunden bereit, das Spiel endete
regulär und behielt die Anzeigeeinstellungen. Neuinstallation, Reparatur
und Deinstallation bestanden in beiden Läufen. Im Wiederholungslauf
wurden 45 Originaleinträge wiederhergestellt und zwei persönliche Dateien
blieben erhalten. Im vorbereiteten deutschen
Linux-Launcher waren nach Auswahl von Tailscale bei 1366×768 und 200 %
die Tailscale-Schaltfläche und der Kampagnenstart gleichzeitig sichtbar.
[Candidate archives / Kandidatenarchive](../run/qa-mainline064-run30/evidence/integrated-package-result.json) ·
[Frozen Tailscale screenshot / Tailscale-Aufnahme](../run/qa-mainline064-run30/evidence/frozen-tailscale-panel-run2/after-selection.png) ·
[Linux launcher scaling / Launcher-Skalierung unter Linux](../run/qa-mainline064-run30/evidence/linux-launcher-scaling/result.json) ·
[First installed fullscreen test / Erster Vollbildtest aus dem installierten Paket](../run/qa-mainline064-run30/evidence/linux-installed-fullscreen/result.json) ·
[Installed fullscreen repeat / Vollbild-Nachtest aus dem installierten Paket](../run/qa-mainline064-run30/evidence/linux-lifecycle-run2/linux-installed-fullscreen/result.json) ·
[Initial Linux lifecycle / Erster Linux-Installationszyklus](../run/qa-mainline064-run30/evidence/linux-uninstall-package-result.json) ·
[Repeat Linux lifecycle / Wiederholter Linux-Installationszyklus](../run/qa-mainline064-run30/evidence/linux-lifecycle-run2/linux-uninstall-package-result.json)

The candidate 30 content audit checked both staged suite inventories,
22 PK3 archives, 94 small configuration records, the outer PyInstaller
entries of the Linux setup and both launchers, and paths in the staged AppDir. It found
no flagged filenames or credential patterns among those records.
Redistribution evidence for the third-party contents remains open. /
Die Inhaltsprüfung von Kandidat 30 erfasste die vorbereiteten
Suite-Dateilisten, 22 PK3-Archive, 94 kleine Konfigurationsdateien,
die äußeren PyInstaller-Einträge des Linux-Setups und beider Launcher
sowie Pfade im vorbereiteten AppDir. Unter diesen Einträgen fanden sich keine
auffälligen Dateinamen oder Zugangsdatenmuster. Die Nachweise zur
Weitergabe der Drittinhalte stehen aus.
[Content audit / Inhaltsprüfung](../run/qa-mainline064-run30/evidence/nested-package-content-audit.json)

The Windows 11 QEMU command-line installation, repair and uninstall
run passed on candidate 30. The installed launcher verified all four
campaign entries using its quick check. A noninteractive capture at 200%
showed a 976×704 German client on a 1024×768 work area. All three tracked
files were unchanged after the uninstall preview. Both personal files remained intact,
and the prior QA Start menu shortcut was restored. The temporary test
installation was removed. /
Unter Windows 11 QEMU bestanden Neuinstallation, Reparatur und
Deinstallation von Kandidat 30 über die Kommandozeile. Der installierte
Launcher prüfte alle vier Kampagneneinträge per Schnellprüfung. Eine
nichtinteraktive Aufnahme bei 200 % zeigte eine deutsche Fensterfläche
von 976×704 auf einer Arbeitsfläche mit 1024×768. Die drei geprüften
Dateien blieben nach der Deinstallationsvorschau unverändert. Beide persönlichen
Dateien blieben erhalten und die vorhandene QA-Startmenüverknüpfung
wurde wiederhergestellt. Die temporäre Testinstallation wurde entfernt.
[Windows lifecycle / Windows-Installationszyklus](../run/qa-mainline064-run30/evidence/windows-installed-lifecycle.json) ·
[Installed Windows launcher / Installierter Windows-Launcher](../run/qa-mainline064-run30/evidence/windows-installed-launcher-compact.png)

Six English and German host, join and Tailscale screenshots now use
launcher build `9844d79f`, with example paths and addresses. The local
Pages build at `ffe596f4` verified 282 internal references and
opened the new Tailscale screenshots in the image viewer in both languages.
The Steam setup instructions point to the combined CoDCoop campaign. /
Sechs englische und deutsche Aufnahmen zum Hosten, Beitreten und zu
Tailscale stammen jetzt aus Launcher-Build `9844d79f` und verwenden
Beispielpfade und -adressen. Der lokale Pages-Build bei
`ffe596f4` prüfte 282 interne Verweise und öffnete die neuen
Tailscale-Aufnahmen in beiden Sprachen in der Bildansicht. Die Anleitung
zum Steam-Eintrag verweist auf die zusammenhängende CoDCoop-Kampagne.
[Launcher captures / Launcher-Aufnahmen](../run/qa-mainline064-run30/evidence/launcher-guide-run2/result.json) ·
[Browser check / Browserprüfung](../run/qa-mainline064-run30/evidence/site-browser-guide-commit.json)

Candidate 30 also passed four-player Linux/Wine play over loopback UDP
in UO Training. The test used archive-verified launcher files, original
game inputs from a marked installation and freshly sealed receipts.
The host reported four connected players, each guest kept a distinct
slot, and all four game processes exited normally. The isolated test
workspaces were removed. /
Kandidat 30 bestand den Vier-Spieler-Lauf unter Linux/Wine über
Loopback-UDP in UO Training. Der Test nutzte archivgeprüfte
Launcher-Dateien, Originalspielinhalte aus einer gekennzeichneten
Installation und neu erstellte Installationsbelege. Der Host meldete
vier Spieler, alle Gäste behielten eigene Plätze und alle vier Spiele
endeten regulär. Die isolierten Testordner wurden entfernt.
[Four-player retest / Vier-Spieler-Nachtest](../run/qa-mainline064-run30/evidence/installed-four-player/result.json)

Repackaging the already built installer and suite for each platform
produced byte-identical candidate 30 AppImage and Windows ZIP archives.
The extracted Linux setup passed the wizard navigation and wheel test
in English and German at 1366×768 and 200%. Scrolling over the closed
resolution selector left its value unchanged. A separate outer archive
audit found no flagged names or credential patterns in the checked
files. The 21 reviewed third-party inputs remain present. /
Die erneute Paketierung der bereits gebauten Installer und Suites ergab
bytegleiche AppImage- und Windows-ZIP-Archive für Kandidat 30. Das
extrahierte Linux-Setup bestand den Navigations- und Scrolltest auf
Deutsch und Englisch bei 1366×768 und 200 %. Beim Scrollen über die
geschlossene Auflösungsauswahl blieb der eingestellte Wert erhalten.
Eine Prüfung der äußeren Archive ergab in den geprüften Dateien keine
auffälligen Namen oder Zugangsdatenmuster. Die 21 geprüften Drittdateien
sind weiterhin enthalten.
[Linux repack / Erneutes Linux-Paketieren](../run/qa-mainline064-run30/evidence/linux-outer-repack-result.json) ·
[Windows repack / Erneutes Windows-Paketieren](../run/qa-mainline064-run30/evidence/windows-outer-repack-result.json) ·
[Linux setup navigation / Linux-Setup-Navigation](../run/qa-mainline064-run30/evidence/linux-setup-wheel/result.json) ·
[Outer archives / Äußere Archive](../run/qa-mainline064-run30/evidence/release-content-audit.json)

The first candidate 30 Windows loopback run stopped while preparing the
host test fixture. The same frozen launcher created its receipt when
invoked directly in the same fixture. A fresh run uses explicit process
pipes and the game working directory. The first noninteractive Windows
setup navigation probe also failed to read the folder-page button. The
retry waits for the page and records Win32 diagnostic errors. Neither
initial probe produced a gameplay or setup-navigation pass. /
Der erste Windows-Loopback-Lauf von Kandidat 30 stoppte beim Vorbereiten
der Host-Testkopie. Derselbe gebündelte Launcher erstellte in derselben
Testkopie beim direkten Aufruf den Installationsbeleg. Der neue Lauf
verwendet explizite Prozesskanäle und den Spielordner als Arbeitsverzeichnis.
Auch die erste nichtinteraktive Prüfung der Windows-Setup-Navigation
konnte die Schaltfläche auf der Ordnerseite nicht lesen. Der Nachtest
wartet auf die Seite und protokolliert Win32-Fehler. Die beiden ersten
Versuche belegen keinen erfolgreichen Spiel- oder Setup-Navigationstest.
[First Windows pair run / Erster Windows-Paartest](../run/qa-mainline064-run30/evidence/windows-local-pair/result.json) ·
[Seal diagnostic / Prüfung des Installationsbelegs](../run/qa-mainline064-run30/evidence/windows-local-pair/seal-diagnostic.log) ·
[First setup probe / Erste Setup-Prüfung](../run/qa-mainline064-run30/evidence/windows-native-setup-navigation.log)

The Windows pair retry passed on candidate 30. Both isolated Windows
players in the same Windows 11 QEMU VM reached United Fronts `grave`
over loopback UDP. The host counted two players, and both engines stayed
ready while their clocks advanced. Both exited with code 0 and the
test copies were removed. This is same-VM Windows evidence.
The mixed-platform repeat remains separate. /
Der Windows-Paartest mit Kandidat 30 bestand im Wiederholungslauf.
Beide isolierten Windows-Spieler erreichten in derselben Windows-11-VM
United Fronts `grave` über Loopback-UDP. Der Host meldete zwei Spieler.
Beide Spiele blieben bereit, während ihre Zeiten fortschritten. Beide
endeten mit Code 0 und die Testkopien wurden entfernt. Der Nachweis
gilt für Windows in derselben VM. Der plattformübergreifende Nachtest wird separat
erfasst.
[Windows pair retry / Windows-Paar-Nachtest](../run/qa-mainline064-run30/evidence/windows-local-pair-run2/result.json)

The candidate 30 Windows 11 QEMU host and Linux/Wine guest completed
the late join via a local QEMU UDP forward. The guest started in SP
Improved, switched automatically to United Fronts and joined the running
`grave` mission in 56 seconds. The host kept its game process. All game
processes exited normally and both prepared fixtures were removed. /
Der Windows-11-VM-Host und der Linux/Wine-Gast traten mit Kandidat 30
über die lokale QEMU-UDP-Weiterleitung zusammen. Der Gast startete in
SP Improved, wechselte automatisch zu United Fronts und trat der
laufenden Mission `grave` nach 56 Sekunden bei. Der Host behielt seinen
Spielprozess. Alle Spiele endeten regulär, und beide Testkopien wurden
entfernt.
[Mixed late join / Plattformübergreifender Beitritt](../run/qa-mainline064-run30/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Fixture cleanup / Bereinigung](../run/qa-mainline064-run30/evidence/mixed-fixtures/cleanup.json)

The reverse candidate 30 pairing passed too. The Linux/Wine host
was already playing United Fronts `kuban1`. The Windows 11 QEMU guest
started in SP Improved, reopened in United Fronts and joined the
unchanged host after 56.9 seconds via local QEMU user-mode NAT.
All game processes exited normally and both temporary game copies
were removed. The four local host/guest combinations are now covered
for this candidate. /
Auch die umgekehrte Paarung mit Kandidat 30 bestand. Der Linux/Wine-Host
spielte bereits United Fronts `kuban1`. Der Windows-11-VM-Gast startete
in SP Improved, wechselte zu United Fronts und trat nach 56,9 Sekunden
über das lokale QEMU-NAT demselben Host-Spiel bei. Alle Prozesse endeten
regulär und beide temporären Spielkopien wurden entfernt. Damit sind die
vier lokalen Host/Gast-Kombinationen für diesen Kandidaten geprüft.
[Linux-host late join / Beitritt zum Linux-Host](../run/qa-mainline064-run30/evidence/late-join-mixed/mixed-package-late-join.json) ·
[Fixture cleanup / Bereinigung](../run/qa-mainline064-run30/evidence/mixed-fixtures-reverse/cleanup.json)

The first candidate 30 Linux/Wine recovery test archived the synthetic
previous-exit marker and reached Pathfinder at 800×600. It refreshed the
hardware values but did not trigger the hardware-change prompt path.
The follow-up fixture copies an existing game profile with a native
configuration checksum before changing those values. The second
noninteractive Windows setup probe still could not verify the controls.
The next probe targets only the QA installer dialog from the Windows VM's
desktop session. /
Beim ersten Linux/Wine-Wiederanlauftest für Kandidat 30 wurde die
nachgestellte Markierung für das vorherige Spielende archiviert.
Pathfinder startete mit 800×600. Das Spiel aktualisierte die Hardwarewerte,
doch der Pfad für die Hardware-Abfrage wurde nicht ausgelöst. Der Nachtest
kopiert ein vorhandenes Spielprofil mit nativer Konfigurationsprüfsumme,
bevor die Hardwarewerte verändert werden. Auch die zweite nichtinteraktive
Windows-Setup-Prüfung konnte die Bedienelemente nicht bestätigen. Die
nächste Prüfung adressiert ausschließlich das QA-Setup-Fenster aus der
Desktop-Sitzung der Windows-VM.
[Linux startup recovery / Linux-Wiederanlauf](../run/qa-mainline064-run30/evidence/startup-recovery-linux/result.json) ·
[Second Windows setup probe / Zweite Windows-Setup-Prüfung](../run/qa-mainline064-run30/evidence/windows-native-setup-navigation-run2.log)

The follow-up Windows setup test passed in the Windows 11 VM's
desktop session. Next and Back worked via direct Windows messages.
The resolution selector and Install button fit inside the 704×571
dialog on a 1280×752 work area. This probe used
the English UI and did not start an installation. The candidate 30
Linux/Wine startup test with an existing configuration archived the
synthetic previous-exit marker and exercised the UO hardware-change
dialog path. The engine continued with existing settings and reached
Pathfinder at 800×600 before exiting normally. Both test copies were
removed. /
Der Windows-Setup-Nachtest bestand in der Desktop-Sitzung der
Windows-11-VM. Weiter und Zurück funktionierten über direkte
Windows-Nachrichten. Die Auflösungsauswahl und die Schaltfläche zum
Installieren lagen innerhalb des 704×571 großen Dialogs auf einer
Arbeitsfläche mit 1280×752. Der Test nutzte die englische Oberfläche und startete
keine Installation. Im Linux/Wine-Starttest mit vorhandener Konfiguration
archivierte Kandidat 30 die nachgestellte Markierung des letzten
Spielendes und löste den UO-Hardware-Dialogpfad aus. Das Spiel startete
mit den vorhandenen Einstellungen in Pathfinder bei 800×600 und
endete regulär. Beide Testkopien wurden entfernt.
[Windows desktop setup / Windows-Setup am Desktop](../run/qa-mainline064-run30/evidence/windows-native-setup-navigation-desktop.json) ·
[Linux recovery retry / Linux-Wiederanlauf-Nachtest](../run/qa-mainline064-run30/evidence/startup-recovery-linux-run2/result.json)

The native Windows 11 QEMU UO startup repeat also passed with the
candidate 30 frozen launcher. The engine took the hardware-change
dialog path and retained the saved 800×600 window setting and
volume 0.37. The launcher archived the synthetic previous-exit
marker, Pathfinder became ready, and the game exited normally.
The temporary fixture was removed. /
Auch der native UO-Wiederanlauf unter Windows 11 QEMU bestand mit
dem gebündelten Launcher von Kandidat 30. Die Engine durchlief den Pfad
der Hardware-Abfrage und behielt die gespeicherte Fenstergröße 800×600
und Lautstärke 0,37. Der Launcher archivierte die nachgestellte Markierung eines
unsauberen Spielendes, Pathfinder wurde bereit und das Spiel endete
regulär. Die temporäre Testkopie wurde entfernt.
[Native Windows recovery / Nativer Windows-Wiederanlauf](../run/qa-mainline064-run30/evidence/windows-hardware-recovery.json)

The installed candidate 31 Linux/Wine launcher also passed the UO recovery
probe under Xvfb. It archived a synthetic previous-exit marker and
reported `previous_unclean_exit`. The engine took the
hardware-change path and continued with the existing settings. Pathfinder opened
in an 800×600 window, the test volume was retained, hardware values
were refreshed and the game exited normally. The temporary installation
was removed. This run verifies packaged SP Improved on the UO engine under Wine. /

Der installierte Linux-/Wine-Launcher von Kandidat 31 bestand ebenfalls
die UO-Wiederanlaufprüfung unter Xvfb. Er archivierte den nachgestellten
Marker eines unsauberen Spielendes und meldete `previous_unclean_exit`.
Die Engine erkannte die geänderte Hardware und setzte den Start mit den
vorhandenen Einstellungen fort. Pathfinder öffnete sich im Fenster bei 800×600.
Die Testlautstärke blieb erhalten, die Hardwarewerte wurden aktualisiert
und das Spiel endete regulär. Die temporäre Testinstallation wurde entfernt.
Der Lauf belegt den Start von SP Improved mit der UO-Engine aus dem Paket unter Wine.
[Candidate 31 Linux recovery / Linux-Wiederanlauf in Kandidat 31](../run/qa-mainline064-run31/evidence/startup-recovery-linux-run2/result.json) ·
[Managed startup events / Startprotokoll des Launchers](../run/qa-mainline064-run31/evidence/startup-recovery-linux-run2/800x600/events.jsonl)

The native candidate 31 Windows launcher independently passed the
same SP Improved recovery case in the Windows 11 QEMU desktop session.
Pathfinder became ready. The saved 800×600 window setting and volume
0.37 were retained, the engine handled the hardware change, and the
fixture was removed after the game exited normally. These checks exercised the UO engine. The
CoD1-specific hardware-change path remains open. /

Der native Windows-Launcher von Kandidat 31 bestand denselben
SP-Improved-Wiederanlauf in der Desktop-Sitzung der Windows-11-VM.
Pathfinder wurde bereit. Die gespeicherte Fenstergröße 800×600 und
die Lautstärke 0,37 blieben erhalten. Die Engine verarbeitete die
geänderte Hardware. Nach dem regulären
Spielende wurde die Testinstallation entfernt. Geprüft wurde die
UO-Engine. Der entsprechende CoD1-Laufzeittest steht aus.
[Candidate 31 Windows recovery / Windows-Wiederanlauf in Kandidat 31](../run/qa-mainline064-run31/evidence/windows-hardware-recovery.json)

An independent launcher rebuild found a reproducibility gap in candidate
30. The Linux startup-library ZIP and the Windows startup-library ZIP,
executable and its generated receipt differed. Repacking existing
binaries matched on both platforms. The build-only follow-up
`aaca7ff9` pins the PyInstaller Python hash seed and PE
build epoch. All 416 files in the Linux launcher bundle and all 257 files
in the Windows launcher bundle matched byte for byte between two independent
builds of candidate 31, including each launcher executable. The repeat build
directories were removed. The exact candidate's Linux Python 3.12 suite ran
472 tests with 55 skips and no failures. Final package installation and
repair checks are tracked separately. /
Ein unabhängiger Launcher-Neubau fand eine Lücke bei der
Reproduzierbarkeit von Kandidat 30. Die Linux-Startbibliothek sowie unter
Windows die Startbibliothek, die EXE und deren erzeugter Build-Beleg
wichen ab. Die erneute Paketierung vorhandener Binärdateien war auf beiden
Plattformen bytegleich. Die Änderung am Buildskript in
`aaca7ff9` setzt einen festen Python-Hash-Seed und einen
festen PE-Zeitstempel für PyInstaller. In zwei unabhängigen Builds von
Kandidat 31 stimmten alle 416 Dateien im Linux-Launcher-Paket und alle
257 Dateien im Windows-Launcher-Paket bytegenau überein, jeweils einschließlich
der ausführbaren Launcher-Datei. Die temporären Build-Verzeichnisse wurden
entfernt. Die Linux-Tests mit Python 3.12 für den exakten Kandidaten liefen
ohne Fehler. Von 472 Tests wurden 55 übersprungen. Installation und Reparatur
der finalen Pakete werden separat geprüft.
[Candidate 30 rebuild / Neubau von Kandidat 30](../run/qa-mainline064-run30/evidence/launcher-rebuild/result.json) ·
[Candidate 31 source / Quellstand von Kandidat 31](../run/qa-mainline064-run31/evidence/source-commit.json) ·
[Candidate 31 rebuild / Neubau von Kandidat 31](../run/qa-mainline064-run31/evidence/launcher-rebuild/result.json) ·
[Candidate 31 Linux source tests / Linux-Quelltests von Kandidat 31](../run/qa-mainline064-run31/evidence/exact-qa-followup-linux/result.json)

The Windows ZIP and Linux AppImage from candidate 31 (`aaca7ff9`) passed
the archive inventory and SHA-256 checks. The embedded runtime locks verify
393 Windows and 552 Linux files, including 136 identical non-launcher
files. The Linux setup ABI check covered 389 ELF files and found a maximum
GLIBC requirement of 2.35. The Linux setup executable differs from the
one used in the older scaling test. Installed acceptance for both packages
and fresh builds of both installers are tracked separately. The selected
third-party files still require redistribution evidence. /

Windows-ZIP und Linux-AppImage von Kandidat 31 (`aaca7ff9`) bestanden
die Archiv- und SHA-256-Prüfungen. Die eingebetteten Dateilisten belegen
393 Windows- und 552 Linux-Dateien, darunter 136 identische Dateien
außerhalb des Launchers. Die ABI-Prüfung des Linux-Setups erfasste
389 ELF-Dateien. Die höchste benötigte GLIBC-Version ist 2.35.
Das Linux-Setup-Programm unterscheidet sich vom Programm aus dem älteren
Skalierungstest. Die Installationsabnahme beider Pakete und der
Neubau beider Installer werden separat geprüft. Für die ausgewählten
Drittdateien sind weiterhin Nachweise zur Weitergabe erforderlich.
[Archive verification / Archivprüfung](../run/qa-mainline064-run31/evidence/package-content.json) ·
[Artifact SHA-256 / Artefaktprüfsummen](../run/qa-mainline064-run31/installers/SHA256SUMS) ·
[Linux setup ABI / Linux-Setup-ABI](../run/qa-mainline064-run31/evidence/linux-setup-abi.json) ·
[Checksum results / Ergebnis der Prüfsummenprüfung](../run/qa-mainline064-run31/evidence/package-checksums.log)

The internal artifact inventory verifies the two player packages, the
corresponding YAP source archive and the Windows setup executable against
their current on-disk SHA-256 hashes. The setup executable also matches
the member in the Windows ZIP. The YAP archive-only rebuild report
identifies the DLL recorded in both runtime locks. The inventory ties
the candidate source and the locally tested documentation commit to those
files. It lists the installer provenance JSON and QA repair delta as
working files outside that set. /

Die interne Artefaktliste überprüft die beiden Spielerpakete, das
zugehörige YAP-Quellarchiv und die Windows-Setup-Datei anhand ihrer
aktuellen SHA-256-Prüfsummen. Die Setup-Datei stimmt mit der Datei im
Windows-ZIP überein. Der dokumentierte YAP-Neubau aus dem Quellarchiv
belegt die in beiden Laufzeitlisten erfasste DLL. Die Liste verbindet
den Kandidatenquellstand und den lokal geprüften Dokumentationscommit
mit den Dateien. Sie kennzeichnet die Herkunfts-JSON des Installers und
das Reparaturdelta als interne Arbeitsdateien außerhalb der vier
Kandidatenartefakte.
[Candidate artifact inventory / Artefaktliste des Kandidaten](../run/qa-mainline064-run31/evidence/candidate-artifact-inventory31.json)

Both archived launchers embed version `0.6.4` and build `6822d3fc`.
Their executable digests match the package runtime locks. The archived
content audit scanned 921 regular AppImage entries and 396 Windows ZIP
entries by name. It found no suspect names or credential indicators in
the names and text it checked. The nested scan covered the 22 locked PK3
archives shared by both platforms, entry names in the PyInstaller
bundles and 94 selected small configuration records. The extraction was removed. The 21
previously identified third-party files are still present with their
verified hashes and require separate redistribution evidence. /

Beide gepackten Launcher enthalten die Version `0.6.4` und die Buildkennung
`6822d3fc`. Die Prüfsummen der ausführbaren Dateien stimmen mit den
Laufzeitlisten der Pakete überein. Die Inhaltsprüfung erfasste die Namen
von 921 regulären AppImage-Einträgen und 396 Einträgen im Windows-ZIP.
In den geprüften Dateinamen und Texten fanden sich keine auffälligen Namen
oder Hinweise auf Zugangsdaten. Die Prüfung verschachtelter Inhalte
erfasste die 22 gemeinsamen PK3-Archive aus den Laufzeitlisten,
Eintragsnamen in den PyInstaller-Bundles und 94 ausgewählte kleine
Konfigurationseinträge.
Die temporäre Extraktion wurde entfernt. Die 21 bereits erfassten
Drittdateien sind mit den geprüften Dateiprüfsummen enthalten. Für ihre
Weitergabe sind separate Nachweise erforderlich.
[Version consistency / Versionsabgleich](../run/qa-mainline064-run31/evidence/version-consistency.json) ·
[Archive content / Archivinhalte](../run/qa-mainline064-run31/evidence/release-content-audit.json) ·
[Nested content / Verschachtelte Inhalte](../run/qa-mainline064-run31/evidence/nested-package-content-audit.json)

The 21 selected files include two campaign mod archives, two visual mod
archives, seven English game language archives, and ten executables or
runtime libraries. No complete base archive was found at any
listed path in either bundled suite. The current SP Improved download page
lists `sp_improved_1.5_full.zip`; comparing the download ZIP contents with the
bundled PK3 remains open. The United Fronts download listing, Steamworks SDK
instructions and RAD licensing page are recorded alongside the audited
paths. Evidence for redistributing the exact bundled files remains open. /

Die 21 ausgewählten Dateien umfassen zwei Kampagnenmod-Archive, zwei
Archivdateien für Grafikmods, sieben englische Spielspracharchive und
zehn Programmdateien oder Laufzeitbibliotheken. In keiner der beiden
mitgelieferten Suites fand sich ein vollständiges Basisarchiv an den
im Basispaketmanifest aufgeführten Pfaden. Die aktuelle Downloadseite von SP Improved führt
`sp_improved_1.5_full.zip`. Der Abgleich der Inhalte dieses ZIPs
mit der mitgelieferten PK3 steht aus. Der United-Fronts-Download, die
Steamworks-SDK-Anleitung und die Lizenzseite von RAD sind bei den
geprüften Pfaden verzeichnet. Der Nachweis zur Weitergabe der konkreten
mitgelieferten Dateien steht aus.
[Candidate file groups / Dateigruppen des Kandidaten](../run/qa-mainline064-run31/evidence/candidate31-distribution-input-groups.json) ·
[SP Improved](https://www.moddb.com/mods/singleplayer-improved/downloads/singleplayer-improved-15-full) ·
[United Fronts](https://www.moddb.com/mods/call-of-duty-united-fronts/downloads/united-fronts-11) ·
[Steamworks SDK](https://partner.steamgames.com/doc/sdk/api) ·
[RAD licensing](https://www.radgametools.com/sales.htm)

The candidate 31 route preflight found one default IPv4 route on the wired
Linux interface. The Windows QA VM uses its QEMU NAT gateway. The host
Wi-Fi interface was disconnected, so this run provides no evidence of a
second internet egress. /

Bei der Verbindungsprüfung für Kandidat 31 lag die einzige IPv4-Standardroute
auf der kabelgebundenen Linux-Schnittstelle. Die Windows-Test-VM nutzt das
QEMU-NAT-Gateway. Das WLAN des Hosts war getrennt. Ein zweiter Internetzugang
wurde damit noch nicht nachgewiesen.
[Connection preflight / Vorprüfung der Verbindungen](../run/qa-mainline064-run31/evidence/external-connectivity-preflight.json)

The candidate 31 Linux launcher selected Public IPv4 and ran **Find and
copy** in English on private Xvfb. The live HTTPS result matched a separate curl
request to the same lookup service. The clipboard contained the public
IPv4 and game port `28960`. The test used the system certificate store,
removed the temporary profile and retained no address or screenshot.
This verifies the lookup and copy action. Public reachability, a game
join across two separate Internet paths and the packaged Windows
control are independent cases. /

Im englischen Linux-Launcher von Kandidat 31 wurde auf privatem Xvfb
die öffentliche IPv4 ausgewählt und **Find and copy** ausgelöst. Die HTTPS-Antwort
stimmte mit einer separaten curl-Anfrage beim selben Dienst überein. In
der Zwischenablage standen öffentliche IPv4 und Spielport `28960`.
Der Test nutzte den Zertifikatsspeicher des Systems, entfernte das
temporäre Profil. Adresse und Aufnahme wurden nach dem Test nicht
aufbewahrt.
Damit sind Abruf und Kopieren belegt. Öffentliche Erreichbarkeit,
Spielbeitritt über zwei getrennte Internetwege und die Aktion im
gepackten Windows-Launcher sind eigene Prüffälle.
[Live lookup and clipboard / Live-Abruf und Zwischenablage](../run/qa-mainline064-run31/evidence/packaged-linux-public-ipv4-clipboard31.json)

On Windows 11 QEMU, the exact candidate 31 packaged launcher worker
returned a live public IPv4 over its inherited output pipe. A separate
`curl.exe` request to the same service returned the same address.
The test saved no address, and a separate GUI click-and-copy test
is still outstanding on Windows. /

Unter Windows 11 QEMU lieferte der Worker des exakten Launchers von
Kandidat 31 die öffentliche IPv4 über die geerbte Standardausgabe.
Eine separate Anfrage mit `curl.exe` beim selben Dienst lieferte
dieselbe Adresse. Der Test bewahrte keine Adresse auf. Der separate
Windows-GUI-Test für Klick und Zwischenablage steht noch aus.
[Windows IPv4 worker / Windows-IPv4-Worker](../run/qa-mainline064-run31/evidence/packaged-windows-public-ipv4-worker31.json)

The first exact Windows source run reached its 330-second runner deadline
while processing the 300-request native bridge worker test. The partial log
was retained, and the guarded Windows QA fixture was removed. The repeat
ran the same complete suite in Windows 11 QEMU within the extended
720-second deadline. The test report shows 460 tests, with 65 skips and no
failures. The 300-request test passed and the retry fixture was removed. /

Der erste Windows-Quelltest des exakten Kandidaten erreichte nach 330
Sekunden beim Test mit 300 Anfragen an den Native-Bridge-Worker das
Zeitlimit. Das Teilprotokoll wurde gesichert und die gekennzeichnete
Windows-Testumgebung entfernt. Der Wiederholungslauf führte dieselbe
vollständige Suite unter Windows 11 in QEMU innerhalb des erweiterten
Zeitlimits von 720 Sekunden aus. Der Bericht weist 460 Tests aus. 65 wurden
übersprungen, die übrigen bestanden. Der Test mit 300 Anfragen bestand.
Die temporäre Umgebung des Wiederholungslaufs wurde entfernt.
[Partial Windows source run / Unvollständiger Windows-Quelltest](../run/qa-mainline064-run31/evidence/windows-source-qa312/remote-invocation.log) ·
[Fixture cleanup / Bereinigung der Testumgebung](../run/qa-mainline064-run31/evidence/windows-source-qa312/timeout-fixture-cleanup.log) ·
[Windows source retry / Windows-Quelltest im Wiederholungslauf](../run/qa-mainline064-run31/evidence/windows-source-qa312-run2/result.json)

The 36 native C++ ASan and UBSan results from candidate 30 use the same
test commands, input trees and compilation files as candidate 31. The
candidate 31 package locks also match all 136 non-launcher file hashes
on each platform, including Core and YAP. This links the prior
sanitizer run to identical inputs. Final runtime coverage and hosted
CI remain separate. /

Die 36 nativen C++-Prüfungen mit ASan und UBSan aus Kandidat 30 verwendeten
die gleichen Testbefehle, Quellbäume und Kompilierungsdateien wie
Kandidat 31. Die Paketdateilisten von Kandidat 31 entsprechen auf beiden
Plattformen auch bei allen 136 Prüfsummen außerhalb des Launchers dem
vorherigen Kandidaten, einschließlich Core und YAP. Damit ist der frühere
Sanitizer-Lauf denselben Eingaben zugeordnet. Laufzeitabnahme und
gehostete CI werden separat geprüft.
[Native input equivalence / Abgleich der nativen Testeingaben](../run/qa-mainline064-run31/evidence/native-sanitizer-input-equivalence.json)

The candidate 31 Linux/Wine four-player retest passed United Offensive
Training over local loopback UDP. The three guests occupied separate
slots and continued to receive newer snapshots while the host counted
four players. All four games exited normally and the temporary
fixtures were removed. The measured play interval was 5.2 seconds of
game time. /

Der Vier-Spieler-Nachtest von Kandidat 31 bestand United-Offensive-Training
unter Linux/Wine über lokales Loopback-UDP. Die drei Gäste belegten
getrennte Plätze und erhielten fortlaufend neuere Spielzustände.
Der Host zählte vier Spieler. Alle vier Spiele endeten regulär und die
temporären Testumgebungen wurden entfernt. Der gemessene Abschnitt
umfasste 5,2 Sekunden Spielzeit.
[Four-player runtime / Vier-Spieler-Laufzeit](../run/qa-mainline064-run31/evidence/installed-four-player/result.json)

The same-platform Windows retest passed with two candidate 31 games
inside one Windows 11 QEMU guest over local loopback UDP. Both instances
reached render-ready state on United Fronts `grave`. The host counted two players, the guest
joined, and both continued running. Both processes then exited with
code zero and the temporary fixture was removed. /

Der Windows-Nachtest bestand mit zwei Spielen aus Kandidat 31 in
derselben Windows-11-VM unter QEMU über lokales Loopback-UDP. Beide
Instanzen meldeten United Fronts `grave` als bereit zur Darstellung. Der Host zählte zwei Spieler,
der Gast trat bei und beide Instanzen liefen weiter. Beide Spielprozesse
endeten mit Exitcode null. Die temporäre Testumgebung wurde entfernt.
[Windows-to-Windows runtime / Laufzeit Windows zu Windows](../run/qa-mainline064-run31/evidence/windows-local-pair-run2/result.json)

A native Win32 probe compiled the exact candidate Steam display
conversion and lobby serialization helpers. It preserved `Jäger`,
`Müller` and `François`. The unsupported initial character in `Łukasz`
was omitted. The tested Cyrillic, Japanese and Korean inputs produced
no displayable name, as did invalid UTF-8. The helper capped the long
name at 31 bytes and filtered problematic characters. Two peers with
the same display name remained separate in the lobby. The names
survived a wire-format roundtrip. This probe used synthetic input.
Live Steam and in-game glyphs require separate checks. /

Eine native Win32-Probe kompilierte die Namenskonvertierung für Steam
und die Lobby-Serialisierung aus dem exakten Kandidaten. Sie behielt
`Jäger`, `Müller` und `François` bei. Das nicht unterstützte
Anfangszeichen in `Łukasz` entfiel. Die geprüften kyrillischen,
japanischen und koreanischen Namen sowie ungültiges UTF-8 ergaben
keinen darstellbaren Namen. Die Probe bestätigte die Grenze von 31
Bytes und den Filter für problematische Zeichen. Zwei Teilnehmer mit
gleichem Anzeigenamen behielten getrennte Lobby-Einträge. Die Namen
blieben beim Kodieren und Dekodieren erhalten. Die Probe verwendete
synthetische Eingaben. Echte Steam-Profile und Spielglyphen werden
separat geprüft.
[Native name and lobby probe / Native Namens- und Lobby-Probe](../run/qa-mainline064-run31/evidence/native-name-check/result.json)

Guide commit `e2f16d9a` explains the Steam character and fallback behavior
in both languages. The exact local site build passed the same 282-reference
Chromium check. The first candidate 31 mixed-platform run ended before
game startup because a PowerShell comparison operator in the fixture
cleanup was misspelled. Both test installations were removed. The
retained prep scripts were removed once their hashes matched, and the
corrected harness was queued for a fresh run. /

Anleitungscommit `e2f16d9a` erklärt in beiden Sprachen den Steam-Zeichensatz
und den Rückgriff auf den eingestellten Spielernamen. Die lokal aus
diesem Commit gebaute Website bestand dieselbe Chromium-Prüfung mit
282 Verweisen. Der erste plattformübergreifende Lauf von Kandidat 31
endete vor dem Spielstart, weil ein PowerShell-Vergleichsoperator bei
der Testvorbereitung falsch geschrieben war. Beide Testinstallationen
wurden entfernt. Die verbliebenen Vorbereitungsskripte wurden nach
Prüfsummenabgleich entfernt. Der korrigierte Testtreiber wurde für den
Wiederholungslauf eingeplant.
[Name guide browser check / Browserprüfung der Namensanleitung](../run/qa-mainline064-run31/evidence/site-browser-name-guide-exact.json) ·
[Initial mixed fixture preparation / Erste gemischte Testvorbereitung](../run/qa-mainline064-run31/evidence/mixed-matrix-attempt1/mixed-matrix-result.json)

On candidate 31, the Windows 11 QEMU host was already playing United
Fronts on `grave`. The installed Linux guest started in SP Improved,
detected the host chapter, reopened in United Fronts and joined the same
Windows game process. Both peers were ready 56.1 seconds after the guest
launcher started. The host reported two live
players and both reported the same rendered mission. All three game
processes exited normally and both fixtures were removed. The connection
used local QEMU loopback UDP forwarding. /

Bei Kandidat 31 spielte der Windows-11-VM-Host bereits United Fronts
auf `grave`. Der installierte Linux-Gast startete in SP Improved,
erkannte den Abschnitt des Hosts, öffnete United Fronts und trat
demselben Windows-Spielprozess bei. 56,1 Sekunden nach dem Start des
Gast-Launchers waren beide bereit. Der Host meldete zwei
Spieler und bei beiden lief dieselbe Mission. Alle drei Spielprozesse
endeten regulär und beide Testinstallationen wurden entfernt. Die
Verbindung lief über lokale QEMU-Loopback-UDP-Weiterleitung.
[Candidate 31 Windows host / Windows-Host in Kandidat 31](../run/qa-mainline064-run31/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Fixture cleanup / Bereinigung](../run/qa-mainline064-run31/evidence/mixed-fixtures/cleanup.json)

With roles reversed, the Linux/Wine host was already playing United
Fronts on `kuban1`. The Windows 11 QEMU guest started in SP Improved,
reopened in United Fronts and joined the same Linux game process through
local QEMU NAT. Both players were ready 56.6 seconds after requesting the guest launch. The host reported two live players, all three game
processes exited normally, and both fixtures were removed. Candidate 31
now has local direct UDP evidence for all four Windows/Linux host and
guest combinations. /

Beim Rollentausch spielte der Linux-/Wine-Host bereits United Fronts
auf `kuban1`. Der Windows-11-Gast startete in SP Improved, öffnete
United Fronts und trat über lokales QEMU-NAT demselben
Linux-Spielprozess bei. 56,6 Sekunden nach dem Auslösen des Gast-Starts
waren beide Spieler bereit. Der Host meldete zwei Spieler. Alle drei
Spielprozesse endeten regulär und beide Testinstallationen wurden
entfernt. Für Kandidat 31 sind damit alle vier Windows-/Linux-Paarungen
über direktes UDP in der lokalen Testumgebung belegt.
[Candidate 31 Linux host / Linux-Host in Kandidat 31](../run/qa-mainline064-run31/evidence/late-join-mixed/mixed-package-late-join.json) ·
[Candidate 31 mixed matrix / Gemischte Matrix für Kandidat 31](../run/qa-mainline064-run31/evidence/mixed-matrix-result.json)

Candidate 31 displayed Jäger and François in United Offensive Training
with two packaged Linux/Wine instances over loopback UDP. Turning labels
off on the guest left the host's labels visible. The host stopped drawing
the guest's nameplate when the guest left. The guest rejoined in a different slot after
restarting, and the local preference remained off until turned back on.
All three game processes exited normally and the fixtures were removed.
The local Chromium check for guide commit `aa12da7f` opened the new
capture in both languages, verified its size and restored keyboard focus
after closing it. Windows in-game rendering, live Steam names, distant
or occluded teammates and the other mission transitions remain separate
acceptance cases. /

Kandidat 31 zeigte Jäger und François in der Trainingsmission von United
Offensive mit zwei installierten Linux-/Wine-Instanzen über Loopback-UDP.
Das Ausblenden beim Gast ließ die Anzeige des Hosts sichtbar. Nach dem
Verlassen blendete der Host den Namen des Gasts aus. Der Gast erhielt
nach dem Neustart beim Wiederbeitritt einen anderen Platz. Die Namen
blieben für ihn ausgeblendet, bis er sie wieder einschaltete. Alle drei
Spielprozesse endeten regulär und die Testinstallationen wurden entfernt.
Die lokale Chromium-Prüfung für Anleitungscommit `aa12da7f` öffnete
die neue Aufnahme in beiden Sprachen, prüfte ihre Größe und stellte
nach dem Schließen den Tastaturfokus wieder her. Die Darstellung im
Windows-Spiel, echte Steam-Namen, entfernte oder verdeckte Mitspieler
und die übrigen Missionsübergänge sind eigene Abnahmefälle.
[Runtime evidence / Laufzeitnachweis](../run/qa-mainline064-run31/evidence/nameplate-visual/result.json) ·
[Guest view / Sicht des Gasts](screenshots/coop-training.jpg) ·
[Browser check / Browserprüfung](../run/qa-mainline064-run31/evidence/site-browser-nameplate-guide-exact.json)

A separate native unit check at the candidate 31 source revision passed
with AddressSanitizer and UndefinedBehaviorSanitizer. Assertions cover
projection, the 1536-unit cutoff, interpolation between near and far text
scales, invalid coordinates, widescreen and reduced viewports. A packaged
Training run for distance and occlusion is queued separately. /

Eine separate native Prüfung am Quellstand von Kandidat 31 bestand mit
AddressSanitizer und UndefinedBehaviorSanitizer. Sie deckt die Projektion,
die Distanzgrenze bei 1536 Einheiten, die Änderung der Schriftgröße mit
der Entfernung, ungültige Koordinaten, Breitbild und kleinere
Bildbereiche ab. Ein Lauf im installierten Spiel für Entfernung und
Sichtblockaden ist separat eingeplant.
[Native projection assertions / Native Projektionsprüfung](../run/qa-mainline064-run31/evidence/nameplate-projection-native.json)

The candidate 31 packaged Linux/Wine geometry run observed a projected
human teammate at about 1,400 game units. The world trace hit an obstacle
at fraction 0.1107 and the renderer skipped the label. At about 1,640 units,
the teammate remained in the renderer's actor sample and the label was
rejected during projection. The label returned at the near placement.
The combined run stopped at a later reconnect assertion while the guest's
name slots were still empty. Its three game processes exited normally and
the fixtures were removed. A retry waits for both names to synchronize
before evaluating the display preference. Equivalent Windows rendering
evidence is outstanding. /

Im installierten Linux-/Wine-Test von Kandidat 31 berechnete das Spiel
bei rund 1.400 Spieleinheiten eine Bildschirmposition für den Mitspieler.
Die Sichtprüfung traf bei einem Streckenanteil von 0,1107 auf ein
Hindernis und der Name wurde ausgeblendet. Bei rund 1.640 Einheiten
erfasste der Renderer die Spielfigur weiterhin, verwarf die Namensanzeige
aber schon bei der Projektion. In der Nähe erschien der Name erneut.
Der Gesamtlauf stoppte bei einer späteren Prüfung nach dem Wiederbeitritt,
als die Namensfelder beim Gast noch leer waren. Alle drei Spielprozesse
endeten regulär und die Testinstallationen wurden entfernt. Der
Wiederholungslauf wartet vor der Anzeigeprüfung auf beide Namen.
Entsprechende Laufzeitnachweise für Windows stehen aus.
[Geometry measurements / Messwerte zur Sichtbarkeit](../run/qa-mainline064-run31/evidence/nameplate-geometry/result.json) ·
[Occlusion capture / Aufnahme mit Sichtblockade](../run/qa-mainline064-run31/evidence/nameplate-geometry/occluded-name-hidden.jpg) ·
[Distance capture / Aufnahme aus der Entfernung](../run/qa-mainline064-run31/evidence/nameplate-geometry/distant-name-hidden.jpg)

With the candidate 31 AppImage installed and repaired, the bundled Linux
launcher started Pathfinder under Wine on a private Xvfb display. The
renderer used the custom 1920×1080 fullscreen mode set in the test profile. The mission
became ready after 22.69 seconds, the game exited normally, and the saved
settings were preserved. This run covers one display mode and test
environment. /

Nach Installation und Reparatur aus dem AppImage von Kandidat 31 startete
der gebündelte Linux-Launcher Pathfinder über Wine auf einer privaten
Xvfb-Anzeige. Die Engine nutzte die im Testprofil voreingestellte
benutzerdefinierte Vollbildauflösung 1920×1080. Die Mission war nach 22,69 Sekunden bereit,
das Spiel endete regulär und die gespeicherten Einstellungen blieben
erhalten. Der Lauf erfasst einen Anzeigemodus und eine Testumgebung.
[Installed fullscreen run / Vollbildtest nach der Installation](../run/qa-mainline064-run31/evidence/linux-lifecycle-run2/linux-installed-fullscreen/result.json)

An exact candidate 31 Linux/Wine run started Pathfinder in a 1920×1080
window on private Xvfb with Openbox. Relative mouse movement changed the
camera with the game focused. Alt+Tab switched to a second window. The
same input did not change the game camera in the background. Alt+Tab
returned focus, and the next mouse movement changed the camera again
without a jump on focus return. The game exited normally and the
temporary files were removed. The probe still wrote an old candidate
number in its nested focus result. The installed graph and wrapper
independently identify candidate 31. Physical KDE Wayland/Proton
desktop shortcuts remain open. /

Ein Lauf mit Kandidat 31 unter Linux/Wine startete Pathfinder in einem
1920×1080-Fenster auf privatem Xvfb mit Openbox. Relative Mausbewegungen
änderten die Kamera bei fokussiertem Spiel. Alt+Tab wechselte zu einem
zweiten Fenster. Im Hintergrund reagierte die Spielkamera nicht auf
dieselbe Eingabe. Nach Alt+Tab zurück reagierte sie wieder auf die nächste
Mausbewegung. Beim Rückwechsel selbst blieb der Blickwinkel gleich.
Das Spiel endete regulär und die temporären Dateien wurden entfernt.
Die Fokusprobe schrieb im Rohprotokoll noch eine alte Kandidatennummer.
Der installierte Build und der äußere Testtreiber belegen Kandidat 31
unabhängig davon. Die Prüfung der Desktop-Kürzel auf einem physischen
KDE-Wayland-System mit Proton steht aus.
[Focus verification / Fokusprüfung](../run/qa-mainline064-run31/evidence/isolated-focus-verified.json) ·
[Original capture / Originalaufnahme](../run/qa-mainline064-run31/evidence/installed-focus/1920x1080/after-click.jpg)

The command-line installation, repair and uninstall cycle completed
using the exact AppImage. After uninstall the test verified 45 original
entries and both personal test files. The CoDCoop application-menu entry
and icon were removed. The
temporary extraction and game fixture were removed. /

Installation, Reparatur und Deinstallation aus dem exakten AppImage
wurden per Kommandozeile abgeschlossen. Nach der Deinstallation prüfte
der Test 45 Originaleinträge und beide persönlichen Testdateien.
Der CoDCoop-Anwendungsmenüeintrag und das Symbol wurden entfernt. Die temporäre Extraktion
und die Testinstallation wurden entfernt.
[Linux installer lifecycle / Linux-Installationszyklus](../run/qa-mainline064-run31/evidence/linux-lifecycle-run2/linux-uninstall-package-result.json)

The Windows command-line installation, repair and uninstall cycle also
passed in the Windows 11 QEMU fixture. The exact candidate 31 launcher
ran its quick check for all four variants. After uninstall, the 36
checked original files and both personal test files matched their prior
hashes. The test verified the
installed Start menu link, removed the test shortcuts on uninstall
and restored the pre-test Start menu link. The noninteractive German
launcher capture fit the 1024×768 work area at 200% scaling. The test fixture was removed. /

Auch Installation, Reparatur und Deinstallation per Kommandozeile
bestanden in der Windows-11-Test-VM unter QEMU. Der exakte Launcher von
Kandidat 31 führte die Schnellprüfung für alle vier Varianten aus.
Nach der Deinstallation stimmten die Prüfsummen aller 36 geprüften
Originaldateien und beider persönlicher Testdateien mit dem vorherigen
Stand überein. Der Test prüfte die installierte
Startmenü-Verknüpfung, entfernte bei der Deinstallation die
Testverknüpfungen und stellte die vor dem Test vorhandene
Startmenü-Verknüpfung wieder her. Die nichtinteraktive Aufnahme des
deutschen Launchers passte bei 200 % Skalierung in den 1024×768 großen
Arbeitsbereich. Die Testinstallation wurde entfernt.
[Windows installer lifecycle / Windows-Installationszyklus](../run/qa-mainline064-run31/evidence/windows-installed-lifecycle.json) ·
[Integrated package evidence / Paketnachweise](../run/qa-mainline064-run31/evidence/integrated-package-result.json)

A fresh rebuild of both installers using the pinned, staged game inputs
produced a byte-identical Windows setup EXE and ZIP and a byte-identical
Linux AppImage. The scratch build tree was removed. The launcher rebuild
was checked separately with independent tool runs. /

Beim Neubau beider Installer mit den festgelegten, vorbereiteten
Spieldateien waren die Windows-Setup-EXE, das Windows-ZIP und das
Linux-AppImage jeweils bytegleich mit dem ersten Build. Der temporäre
Build-Ordner wurde entfernt. Die Launcher wurden separat in unabhängigen
Build-Läufen geprüft.
[Installer reproducibility / Reproduzierbarkeit der Installer](../run/qa-mainline064-run31/evidence/installer-rebuild.json)

The first upgrade harnesses installed the published v0.6.3 packages on
Linux and native Windows 11 QEMU. Both stopped at the baseline check
because the drivers passed `--quick`, which v0.6.3 does not support.
The test installations were removed before either run reached the
upgrade. The corrected drivers use the full check for v0.6.3 and the
quick check for v0.6.4. The Linux retry upgraded the published AppImage to
candidate 31, verified all four variants and the application menu link,
retained both personal test files and rolled back to v0.6.3. Setup refused
the unsupported legacy full uninstall preview and left all three checked
files unchanged. The Linux fixture was removed. On Windows, the retry installed and
validated 0.6.3 and then 0.6.4, including the recorded shortcut target and
both personal test files. The driver expected the uninstall preview to
reject an unverified history, as in the Linux case. The Windows preview
instead verified the uninstall plan. The published Windows installer
records a version 2 journal, which the current installer can carry
forward as a verified baseline. The driver stopped before rollback and
removed the fixture. The subsequent run checked the migrated journal, preview and rollback
to 0.6.3 as recorded below. /

Die ersten Upgrade-Tests installierten die veröffentlichten
v0.6.3-Pakete unter Linux und nativ in der Windows-11-VM. Beide Läufe
stoppten bei der Prüfung der Ausgangsversion, weil die Testtreiber
`--quick` übergaben. v0.6.3 unterstützt diese Option noch nicht.
Die Testinstallationen wurden entfernt, bevor die Läufe das Upgrade
erreichten. Die korrigierten Testtreiber verwenden die vollständige
Prüfung für v0.6.3 und die Schnellprüfung für v0.6.4. Im
Linux-Wiederholungslauf wurde die mit dem veröffentlichten v0.6.3-AppImage
installierte Version auf Kandidat 31 aktualisiert. Der Test bestätigte
alle vier Varianten und den Menüeintrag, erhielt beide persönlichen
Testdateien und kehrte zu v0.6.3 zurück. Das Setup lehnte die Vorschau
der nicht unterstützten vollständigen Deinstallation ab und ließ die
drei geprüften Dateien unverändert. Die Linux-Testinstallation wurde entfernt. Der Windows-Wiederholungslauf
installierte und prüfte 0.6.3 und danach 0.6.4 einschließlich Verknüpfungsziel
und der beiden persönlichen Testdateien. Der Treiber erwartete wie unter
Linux, dass die Vorschau der Deinstallation einen ungeprüften Verlauf
ablehnt. Windows bestätigte stattdessen den Deinstallationsplan. Der
veröffentlichte Windows-Installer führt ein Journal im Schema 2, das das
aktuelle Setup als verifizierte Ausgangsinstallation übernehmen kann.
Der Testtreiber endete vor der Rücknahme und entfernte die Testinstallation.
Der nachfolgende Lauf prüfte Journal, Vorschau und Rücknahme auf 0.6.3.
[Windows upgrade attempt / Windows-Upgrade-Lauf](../run/qa-mainline064-run31/evidence/windows-upgrade-attempt2/windows-upgrade-063/fixture-logs.log) ·
[Linux upgrade and rollback / Linux-Upgrade und Rücknahme](../run/qa-mainline064-run31/evidence/linux-upgrade-063/result.json) ·
[Published v0.6.3 checksums / Veröffentlichte Prüfsummen von v0.6.3](../run/qa-mainline064-run31/evidence/published-v0.6.3-SHA256SUMS) ·
[Linux baseline check / Linux-Prüfung der Ausgangsversion](../run/qa-mainline064-run31/evidence/legacy-first-linux-check.log) ·
[Windows baseline check / Windows-Prüfung der Ausgangsversion](../run/qa-mainline064-run31/evidence/legacy-first-windows-check.log)

The corrected candidate 31 Windows run passed the upgrade from the
published 0.6.3 ZIP and rollback to 0.6.3. It verified the candidate's
schema 3 journal with the original baseline, the launcher and all
four variants on both versions, and the preserved personal test
files. The uninstall preview succeeded and all four tracked hashes
were unchanged. The test restored the pre-test Start menu shortcut
and removed the temporary installation and staged upgrade files. /

Der korrigierte Windows-Lauf mit Kandidat 31 bestand das Upgrade aus
dem veröffentlichten 0.6.3-ZIP und die Rücknahme auf 0.6.3. Der Test
prüfte das Journal im Schema 3 mit der ursprünglichen Ausgangsinstallation
sowie den Launcher und alle vier Varianten in beiden Versionen. Beide
persönlichen Testdateien blieben erhalten. Die Deinstallationsvorschau war
erfolgreich und alle vier geprüften Prüfsummen blieben unverändert.
Der Test stellte die zuvor vorhandene Startmenü-Verknüpfung wieder her
und entfernte die Testinstallation und die temporären Upgrade-Dateien.
[Windows upgrade and rollback / Windows-Upgrade und Rücknahme](../run/qa-mainline064-run31/evidence/windows-upgrade-063/result.json)

The installation guide now has a bilingual update and repair section,
including the current graphical rollback controls. The local build
from guide commit `88e157c3` passed the 284-reference Chromium check.
The test clicked the new section in both languages and verified its
active navigation state. /

Die Installationsanleitung enthält jetzt einen zweisprachigen Abschnitt
zu Update und Reparatur mit den aktuellen Schaltflächen zur Rücknahme.
Der lokale Build aus Anleitungscommit `88e157c3` bestand die
Chromium-Prüfung mit 284 Verweisen. Der Test öffnete den neuen Abschnitt
in beiden Sprachen über die Navigation und prüfte dessen Aktivstatus.
[Guide browser check / Browserprüfung der Anleitung](../run/qa-mainline064-run31/evidence/site-browser-upgrade-guide-exact-run2.json)

The bilingual release notes and changelog at local commit `d45b237d`
describe updating in place, rolling back and restarting an interrupted
UO campaign. An independent review checked both languages against the
native Windows and Linux/Wine evidence. The 284-reference Chromium
website regression passed on the same commit. Both release-note links
resolve to headings in that tree. Land the updated setup guides on
`master` before exposing the release notes because the links target that
branch. /

Die zweisprachigen Versionshinweise und das Änderungsprotokoll aus dem
lokalen Commit `d45b237d` beschreiben das Update im vorhandenen
Spielordner, dessen Rücknahme und den Neustart nach einer unterbrochenen
UO-Kampagne. Eine unabhängige Prüfung glich beide Sprachen mit den
Nachweisen aus Windows und Linux/Wine ab. Die Website-Prüfung in
Chromium bestand für denselben Commit mit 284 Verweisen. Die beiden
Links aus den Versionshinweisen passen zu den Überschriften in diesem
Stand. Vor der Veröffentlichung müssen die aktualisierten
Installationsanleitungen auf `master` verfügbar sein, da die Links auf
diesen Branch zeigen.
[Release-notes source / Quellstand der Versionshinweise](../run/qa-mainline064-run31/evidence/release-notes-source-commit.json) ·
[Site regression / Website-Prüfung](../run/qa-mainline064-run31/evidence/site-browser-release-notes-exact.json)


The candidate 31 Linux setup window fit a private 1366×768 display at 200%
Qt scaling in English and German. The test verified navigation from
folder selection to settings and back. Scrolling above the closed
resolution selector did not change the selection. The exact AppImage
extraction and test windows were removed. /

Das Linux-Setup-Fenster von Kandidat 31 passte bei 200 % Qt-Skalierung
auf eine private Anzeige mit 1366×768. Der Test prüfte auf Englisch und
Deutsch den Wechsel von der Ordnerauswahl zu den Einstellungen und
zurück. Scrollen über dem geschlossenen Auflösungsfeld änderte die
Auswahl nicht. AppImage-Extraktion und Testfenster wurden entfernt.
[Linux setup at 200% / Linux-Setup bei 200 %](../run/qa-mainline064-run31/evidence/linux-setup-wheel/result.json)

The setup extracted from the exact candidate 31 AppImage passed its German graphical
first-use sequence at 1366×768 with 200% Qt scaling on private Xvfb.
The test selected an existing game folder, advanced to the settings,
clicked Install and reached the completion screen. Clicking Open CoDCoop
started the installed 0.6.4 launcher (build `6822d3fc`), verified by its
process image path and SHA-256. The application menu entry was created
and both personal test files retained their hashes. The test used an already complete local game base. The
installation and extraction were removed. /

Das aus dem exakten AppImage von Kandidat 31 extrahierte Setup bestand den geführten deutschen
Erstinstallationsablauf bei 1366×768 und 200 % Qt-Skalierung auf privatem
Xvfb. Der Test wählte einen vorhandenen Spielordner aus, öffnete die
Einstellungen, klickte auf Installieren und erreichte den Abschluss.
„CoDCoop öffnen“ startete den installierten Launcher 0.6.4 (Build
`6822d3fc`). Prozesspfad und SHA-256 bestätigten die gestartete Datei.
Der Eintrag im Anwendungsmenü wurde angelegt und die Prüfsummen beider
persönlicher Testdateien blieben erhalten. Der Test verwendete eine vollständige lokale Spielbasis.
Testinstallation und Extraktion wurden entfernt.
[First-use result / Erstinstallationsnachweis](../run/qa-mainline064-run31/evidence/linux-appimage-gui-first-use/result.json) ·
[Setup completion / Setup-Abschluss](../run/qa-mainline064-run31/evidence/linux-appimage-gui-first-use/install-complete-de.png) ·
[Opened launcher / Geöffneter Launcher](../run/qa-mainline064-run31/evidence/linux-appimage-gui-first-use/installed-launcher-de.png)

The candidate 31 Windows GUI run reached the detected-installations
page. Setup selected another detected game by default. The test
stopped before installation because its guard required the isolated
folder. The retry places Setup inside the test game folder so the
standard discovery code can find it and the nearby suite. It selects
the matching path if needed and rechecks it before starting installation. /

Der Windows-GUI-Lauf von Kandidat 31 erreichte die Seite mit den
erkannten Installationen. Das Setup wählte standardmäßig einen anderen
gefundenen Spielordner aus. Die Pfadprüfung stoppte den Test vor der
Installation. Der Wiederholungslauf legt das Setup in den
Testspielordner, damit die normale Erkennung den Ordner und die
danebenliegende Suite findet. Der Test wählt den passenden Eintrag aus
und prüft den Pfad erneut, bevor er die Installation startet.
[Initial Windows GUI result / Erster Windows-GUI-Lauf](../run/qa-mainline064-run31/evidence/windows-guided-first-use.raw.log)

The exact candidate 31 Linux launcher fit all eight virtual display
and scale combinations from 1024×768 through 5120×1440. At 1366×768 and
200%, the German host view kept the Tailscale setup action and Start
Campaign visible after changing the connection method. These checks used
private Xvfb displays and an isolated network namespace. /

Der exakte Linux-Launcher von Kandidat 31 passte in alle acht geprüften
Kombinationen aus virtueller Anzeige und Skalierung von 1024×768 bis
5120×1440. Bei 1366×768 und 200 % blieben im deutschen Host-Fenster die
Tailscale-Aktion und „Kampagne starten“ nach dem Wechsel des
Verbindungswegs sichtbar. Die Tests nutzten private Xvfb-Anzeigen und
einen isolierten Netzwerk-Namensraum.
[Linux launcher scaling / Linux-Launcher-Skalierung](../run/qa-mainline064-run31/evidence/linux-launcher-scaling/result.json) ·
[Compact Tailscale view / Kompakte Tailscale-Ansicht](../run/qa-mainline064-run31/evidence/frozen-tailscale-panel-run2/result.json) ·
[Isolated launch log / Protokoll der isolierten Testläufe](../run/qa-mainline064-run31/evidence/launcher-scaling-run.log)

Guide commit `c7c9e947` updates the six English and German host, join and
Tailscale images with captures from the exact candidate 31 launcher.
Chromium checked 282 local references, the image viewer, the guide
navigation, copying and the download display in both languages against
a simulated GitHub release response. The site was tested locally. /

Anleitungscommit `c7c9e947` aktualisiert die sechs englischen und deutschen
Bilder zu Host, Beitritt und Tailscale mit Aufnahmen des exakten Launchers
von Kandidat 31. Chromium prüfte 282 lokale Verweise, den Bildbetrachter,
die Navigation, die Kopierfunktion und die Download-Anzeige in beiden
Sprachen mit einer simulierten GitHub-Release-Antwort. Die Website wurde
lokal getestet.
[Launcher captures / Launcher-Aufnahmen](../run/qa-mainline064-run31/evidence/launcher-guide-run2/result.json) ·
[Guide commit browser check / Browserprüfung des Anleitungscommits](../run/qa-mainline064-run31/evidence/site-browser-guide-exact.json)

### Earlier candidate milestones / Frühere Kandidatenstände

**Local candidate source commit / Lokaler Commit zum Kandidaten.**
The package input manifest for candidate 23 matches all 276 files in
local commit `d650bfb2` on `release/0.6.4-candidate23`. The commit
also records the relevant tests, Windows build script and development
workflow. The primary worktree and `master` stayed at their previous
state. This branch is local and hosted CI remains open. /

Alle 276 Dateien im Paketquellmanifest von Kandidat 23 entsprechen
dem lokalen Commit `d650bfb2` auf `release/0.6.4-candidate23`. Der
Commit enthält außerdem die zugehörigen Tests, das Windows-Buildskript
und den Entwicklungsworkflow. Der Hauptarbeitsbaum und `master` blieben
auf ihrem Stand. Der Branch liegt lokal. Der gehostete CI-Lauf steht aus.
[Git reconciliation / Git-Abgleich](../run/qa-mainline064-run23/evidence/local-source-commit.json)

The bilingual guides, release notes and site are in local follow-up
commit `ff871d2f`. The eight-page site built from that commit. All 276
package inputs still match, and the site deployment was not triggered. /

Die zweisprachigen Anleitungen, Versionshinweise und die Website liegen
im lokalen Folgecommit `ff871d2f`. Aus diesem Commit ließ sich die Website
mit acht Seiten bauen. Alle 276 Paketeingaben stimmen weiterhin überein.
Die Bereitstellung der Website wurde nicht ausgelöst.
[Local guide commit / Lokaler Commit der Anleitungen](../run/qa-mainline064-run23/evidence/local-guide-commit.json)

The local Python 3.12 suite ran from commit `ff871d2f` with Python 3.12.16
and PySide6 6.12.0. It finished with 416 passes and 51 skips. The hosted
workflow remains open. / Die lokale Testsuite lief aus Commit `ff871d2f`
mit Python 3.12.16 und PySide6 6.12.0. 416 Tests bestanden und 51 wurden
übersprungen. Der gehostete Workflow steht weiter aus.
[Local test log / Lokales Testprotokoll](../run/qa-mainline064-run23/evidence/exact-commit-python312/unittest.log)

Local source checks from candidate 26 commit `0cf409d0` completed
with 416 Python/Qt passes and 55 skips under Python 3.12.16 and
PySide6 6.12.0. All 36 C++ workflow fixtures passed with AddressSanitizer
and UndefinedBehaviorSanitizer. The hosted Windows and Linux workflow
remains open. / Die lokalen Quelltests aus Kandidat 26, Commit `0cf409d0`,
ergaben 416 bestandene und 55 übersprungene Python-/Qt-Tests mit
Python 3.12.16 und PySide6 6.12.0. Alle 36 C++-Prüfungen aus dem
Workflow bestanden mit AddressSanitizer und UndefinedBehaviorSanitizer.
Der gehostete Windows- und Linux-Workflow steht aus.
[Python and Qt](../run/qa-mainline064-run26/evidence/exact-commit-python312/unittest.log) ·
[C++ sanitizer checks / C++-Sanitizer-Prüfungen](../run/qa-mainline064-run26/evidence/local-engine-checks/result.json)

**Candidate 26 acceptance.** Candidate 26 was the integrated package
at this checkpoint. Its Windows ZIP differs from candidate 25 only in the
setup EXE. The Linux AppImage and YAP source archive remain byte-identical.
Candidate 23 differs from candidate 22 only in the Windows setup EXE.
Candidate 23 passed a native Windows 11 QEMU fresh install with local CoD1
and UO files, repair, verification of all four variants, read-only uninstall
preview and uninstall. All 36 checked original files and both personal
files retained their hashes. The installed launcher and shortcuts were
verified. The test restored the original QA Start menu shortcut and removed
its temporary fixture. The native online install and game tests below
remain candidate 22 evidence.
Its Windows ZIP and Linux AppImage passed archive digests and bundled-suite
inventory checks. The exact AppImage passed the fresh
Linux install, repair, uninstall and update checks. For the current
Windows update and package runtime evidence, see the candidate 22 section
below. Candidate 21 retains its own mixed-platform late-join evidence.
Candidate 22 also passed the natural UO credits handoff from a Windows 11
QEMU host to United Fronts with a Linux/Wine guest.

Open acceptance includes hardware focus and input, connection tests over
separate real Internet connections, full campaign and longer stability
runs, and redistribution evidence for package components. Record the
artifact digests, tested source and actual topology with each result. /

**Abnahme von Kandidat 26.** Kandidat 26 war zu diesem Zeitpunkt das
integrierte interne Paket. Im Windows-ZIP hat sich gegenüber Kandidat 25 nur die
Setup-EXE geändert. Das Linux-AppImage und das YAP-Quellarchiv sind
bytegleich. Zwischen Kandidat 22 und 23 hatte sich ebenfalls nur die
Windows-Setup-EXE geändert. Kandidat 23 bestand in Windows 11 unter QEMU
die Erstinstallation mit lokalen CoD1- und UO-Dateien, die Reparatur,
die Prüfung aller vier Varianten, die Deinstallationsvorschau ohne
Dateiänderungen und die Deinstallation. Die Prüfsummen aller 36 geprüften
Originaldateien und beider persönlicher Dateien blieben erhalten. Der
Test prüfte den installierten Launcher und die Verknüpfungen, stellte den
vorherigen QA-Startmenüeintrag wieder her und entfernte seinen temporären
Testordner. Die native Online-Installation und die Spieltests weiter unten
beziehen sich auf Kandidat 22.
Dessen Windows-ZIP und Linux-AppImage bestanden die Prüfung ihrer
Archivprüfsummen und der gebündelten Dateien. Das exakte
AppImage bestand die Linux-Erstinstallation, Reparatur, Deinstallation und
das Update. Der aktuelle Stand des Windows-Updates und der Laufzeittests
steht im Abschnitt zu Kandidat 22 weiter unten. Für Kandidat 21 liegen
eigene Nachweise zum plattformübergreifenden späten Beitritt vor.
Kandidat 22 bestand auch den natürlichen Übergang nach dem UO-Abspann
zu United Fronts mit Windows-11-QEMU-Host und Linux/Wine-Gast.
[Native Windows lifecycle / Nativer Windows-Installationstest](../run/qa-mainline064-run23/evidence/windows-lifecycle/result.json)

**Windows rollback follow-up / Windows-Rücknahme.** The opt-in native
rollback regression probe no longer compiled against the current setup.
After updating it for the current restore entry point and history format,
the Wine test exposed a raw JSON error for legacy array journals.
The source change validates the journal schema before normalizing history
and restores the actionable legacy-backup message. This change is outside
candidate 23. The corrected source passed 18 of 19 native regression and
retirement checks under Wine. The one skip requires the frozen older
checker. Candidate 24 contains the fix. The archive verification hashed
all 396 Windows ZIP members. Native Windows retesting of the packaged
setup passed fresh install, repair, rollback to the initial installation,
a second repair, verification of all four variants, read-only uninstall
preview and uninstall. It also confirmed the expected recovery message
for a legacy journal in rollback and uninstall preview. The 36 verified
original files and two personal files kept their hashes. The test restored
the prior Start menu link and removed its temporary fixture. /
Der optionale native Rücknahmetest ließ sich mit dem aktuellen Setup
nicht mehr kompilieren. Nach der Anpassung an den aktuellen Einstieg
und das Verlaufsformat zeigte der Wine-Test bei alten Journalen im
Array-Format einen technischen JSON-Fehler. Die Korrektur prüft die
Journalversion vor dem Einlesen des Verlaufs und stellt den verständlichen
Hinweis für alte Sicherungen wieder her. Die Änderung liegt außerhalb
von Kandidat 23. Unter Wine bestanden 18 von 19 nativen Tests zur
Rücknahme und zum Umgang mit alten Dateien. Der übersprungene Test setzt
den archivierten alten Prüfer voraus. Kandidat 24 enthält die Korrektur.
Für alle 396 Dateien im Windows-ZIP wurden die Prüfsummen abgeglichen.
Unter Windows bestand das gepackte Setup die Erstinstallation, Reparatur,
Rücknahme auf den Zustand nach der Erstinstallation, erneute Reparatur,
Prüfung aller vier Varianten, Deinstallationsvorschau ohne Änderungen
und Deinstallation. Rücknahme und Deinstallationsvorschau gaben für ein
altes Journal den erwarteten Wiederherstellungshinweis aus. Die
Prüfsummen von 36 Originaldateien und zwei persönlichen Dateien blieben
erhalten. Der Test stellte den vorherigen Startmenüeintrag wieder her
und entfernte seinen temporären Testordner.
[Initial runtime evidence / Erster Laufzeitnachweis](../run/qa-mainline064-run23/evidence/native-recovery-run2/unittest.log) ·
[Retest / Nachprüfung](../run/qa-mainline064-run23/evidence/native-recovery-run3/unittest.log) ·
[Candidate 24 package verification / Paketprüfung zu Kandidat 24](../run/qa-mainline064-run24/evidence/integrated-package-result.json) ·
[Native Windows lifecycle / Nativer Windows-Installationstest](../run/qa-mainline064-run24/evidence/windows-lifecycle/result.json)

The same review found a separate failure when running the advised repair.
The previous setup tried to read an object field from the legacy array
while recording the new backup. Current source preserves the original
journal byte for byte and records the repair separately. It makes the
latest repair reversible and keeps full uninstall dependent on a
verified original baseline. The recovery text now follows the setup
language. Native test code under Wine had 20 passes and one optional
historical-checker skip. Candidate 25 is built with 395 unchanged ZIP
members and the new setup EXE. Its 276 package inputs match local commit
`0c0a5efc`. Native Windows 11 under QEMU confirmed that the packaged
installer keeps the legacy journal and its referenced backup, repairs the
launcher and can roll back the repair. The uninstall preview refused the
unverified original baseline without changing tracked files. All four
game variants verified and the 36 checked original files and two personal
files kept their hashes. The QA shortcut was restored and the temporary
fixture removed. /
Bei der Prüfung zeigte sich außerdem ein Fehler bei der empfohlenen
Reparatur. Beim Schreiben der neuen Sicherung las das bisherige
Setup ein Objektfeld aus dem alten Array. Der aktuelle Quellstand
bewahrt das alte Journal bytegenau und zeichnet die Reparatur separat
auf. Diese Reparatur lässt sich zurücknehmen. Eine vollständige
Deinstallation setzt weiterhin eine geprüfte Originalbasis voraus.
Der Hinweis folgt der Sprache des Setups. Unter Wine bestanden 20 native
Tests. Ein optionaler Test für einen historischen Prüfer wurde
übersprungen. Kandidat 25 ist gebaut. Sein Windows-ZIP enthält 395
unveränderte Dateien und die neue Setup-EXE. Die 276 Paketquelldateien
stimmen mit dem lokalen Commit `0c0a5efc` überein. Unter Windows 11 in
QEMU bewahrte das gepackte Setup das alte Journal und die referenzierte
Sicherungsdatei auf, reparierte den Launcher und nahm die Reparatur
zurück. Die Deinstallationsvorschau verweigerte die Wiederherstellung bei
ungeprüftem Originalzustand ohne Dateiänderungen an den geprüften
Pfaden. Alle vier Spielvarianten bestanden die Prüfung. Die Prüfsummen
von 36 Originaldateien und zwei persönlichen Dateien blieben gleich.
Der vorherige QA-Startmenüeintrag wurde wiederhergestellt und der
temporäre Testordner entfernt.
[Migration test / Migrationstest](../run/qa-mainline064-run24/evidence/legacy-journal-migration/unittest.log) ·
[Bilingual guide build / Zweisprachiger Anleitungsbau](../run/qa-mainline064-run24/evidence/legacy-recovery-guide-check.json) ·
[Package verification / Paketprüfung](../run/qa-mainline064-run25/evidence/integrated-package-result.json) ·
[Local source reconciliation / Lokaler Quellabgleich](../run/qa-mainline064-run25/evidence/local-rollback-commit.json) ·
[Native Windows repair and rollback / Native Windows-Reparatur und -Rücknahme](../run/qa-mainline064-run25/evidence/windows-lifecycle/result.json)

Independent review identified two follow-up cases in candidate 25. Setup
must keep unknown backup records. It must also remember an unverified
original baseline after repair, rollback and a second repair, even if
rollback removed the receipt. Both source changes passed the regression
suite under Wine with 22 passes and one historical-checker skip.
Candidate 26 is built. All 276 package source files match local commit
`0cf409d0`. The Windows ZIP retains 395 unchanged entries and updates
only setup. The eight-page website built from that commit and contains
the verified English and German recovery instructions. Native Windows 11
under QEMU passed repair, rollback and second repair from the package.
The legacy journal and its referenced backup stayed intact. The baseline
remained unverified after the second repair, and uninstall preview
refused it without changing checked files. All four variants verified.
The 36 checked original files and two personal files kept their hashes.
The test restored the QA shortcut and removed its temporary fixture. /
Die unabhängige Prüfung fand zwei Folgefälle in
Kandidat 25. Das Setup muss unbekannte Sicherungsprotokolle erhalten.
Außerdem muss ein ungeprüfter Originalzustand nach Reparatur, Rücknahme
und zweiter Reparatur weiterhin als ungeprüft gelten, auch wenn die
Rücknahme den Installationsbeleg entfernt hat. Beide Korrekturen
bestanden den Regressionstest unter Wine. Insgesamt bestanden 22 Tests
und der Test für den historischen Prüfer wurde übersprungen. Kandidat 26
ist gebaut. Alle 276 Paketquelldateien stimmen mit dem lokalen Commit
`0cf409d0` überein. Im Windows-ZIP bleiben 395 Einträge unverändert.
Aktualisiert wurde nur das Setup. Aus diesem Commit ließ sich die
Website mit acht Seiten bauen. Die Hinweise zur Wiederherstellung sind
auf Deutsch und Englisch geprüft. Das gepackte Setup bestand unter
Windows 11 in QEMU Reparatur, Rücknahme und erneute Reparatur. Das alte
Journal und die referenzierte Sicherung blieben erhalten. Die zweite
Reparatur ließ den Originalzustand als ungeprüft markiert. Die
Deinstallationsvorschau verweigerte den Vorgang ohne Änderungen an den
geprüften Dateien. Alle vier Varianten bestanden die Prüfung. Die
Prüfsummen der 36 geprüften Originaldateien und zwei persönlichen
Dateien blieben gleich. Der Test stellte den QA-Startmenüeintrag wieder
her und entfernte seinen temporären Ordner.
[Journal history tests / Tests des Sicherungsverlaufs](../run/qa-mainline064-run25/evidence/journal-history-regression/unittest.log) ·
[Guide verification / Prüfung der Anleitungen](../run/qa-mainline064-run26/evidence/committed-guide-verification.json) ·
[Package verification / Paketprüfung](../run/qa-mainline064-run26/evidence/integrated-package-result.json) ·
[Local source reconciliation / Lokaler Quellabgleich](../run/qa-mainline064-run26/evidence/local-rollback-commit.json) ·
[Native repeated repair / Native Prüfung der zweiten Reparatur](../run/qa-mainline064-run26/evidence/windows-lifecycle/result.json)

An independent rebuild checked all 276 frozen source files and the
embedded input hashes, then produced the identical candidate 26 Windows
setup EXE. / Ein separater Neuaufbau prüfte erneut alle 276 festgeschriebenen
Quelldateien und die Prüfsummen der eingebetteten Daten. Die Windows-Setup-EXE
war bytegleich mit Kandidat 26.
[Setup reproducibility / Reproduzierbarkeit des Setups](../run/qa-mainline064-run26/evidence/setup-reproducibility.json)

Headless Chromium verified the release section from that exact commit in
both languages. With simulated GitHub responses it displayed the stable
release version and date, localized summary and download counts, and the
correct Windows, Linux and checksum links. It used the release-page link
for missing or incompatible asset URLs and kept the static links offline
and when given a prerelease. The website remains local. / Headless Chromium
prüfte den Release-Bereich aus diesem Commit auf Deutsch und Englisch.
Mit simulierten GitHub-Antworten zeigte er Version und Datum des stabilen
Releases, Zusammenfassung und Downloadzahlen in der jeweiligen Sprache
sowie die passenden Links für Windows, Linux und Prüfsummen. Bei fehlenden
oder unpassenden Datei-URLs führte der Link zum Release. Offline und bei
einer Vorabversion blieben die statischen Links erhalten. Die Website
liegt weiterhin lokal.
[Release browser test / Browserprüfung des Release-Bereichs](../run/qa-mainline064-run26/evidence/release-page-browser.json)

Candidate 24 matches all 276 package source files in commit `54082b9a`
on the local branch `release/0.6.4-candidate24`. The commit also contains
the corrected tests. / Kandidat 24 stimmt in allen 276 Paketquelldateien
mit Commit `54082b9a` auf dem lokalen Branch `release/0.6.4-candidate24`
überein. Der Commit enthält auch die korrigierten Tests.
[Local source reconciliation / Lokaler Quellabgleich](../run/qa-mainline064-run24/evidence/local-rollback-commit.json)

Local follow-up commit `6a66f261` adds the native setup recovery and
locale probes to the Windows development job. The compile and test
commands extracted from that workflow passed locally under Wine
with 18 passes and one historical checker skip. The hosted Windows run
is still open. / Der lokale Folgecommit `6a66f261` ergänzt den
Windows-Entwicklungsworkflow um die nativen Tests zu Rücknahme,
Altdateien und Sprache. Die Build- und Testbefehle aus dem Workflow liefen
lokal unter Wine mit 18 bestandenen Tests und einem übersprungenen
Test für den historischen Prüfer. Der gehostete Windows-Lauf steht aus.
[Local workflow verification / Lokale Workflow-Prüfung](../run/qa-mainline064-run24/evidence/recovery-workflow-local/unittest.log)

The installed two-player UO Training checkpoint series uses the
AppImage shared by candidates 22–26. The test requires a native save and
owner sidecar, changes both positions and the guest's health, then
verifies restoration for the same players and checks movement afterwards.
The first attempt timed out before saving because the expected guest
damage did not occur. The later runs waited for the three-second join
protection to end and preserved the game logs. /

Die Checkpoint-Tests mit zwei installierten Spielern in UO Training
nutzen das AppImage der Kandidaten 22–26. Der Test verlangt einen nativen
Spielstand mit separaten Spielerdaten. Er verändert beide Positionen und
die Gesundheit des Gasts und prüft die Wiederherstellung für dieselben
Spieler samt anschließender Bewegung. Der erste Versuch lief vor dem
Speichern ins Zeitlimit, weil der erwartete Schaden am Gast ausblieb.
Die Folgeläufe warteten die dreisekündige Beitrittsschutzzeit ab und
sicherten die Spielprotokolle.
[First checkpoint attempt / Erster Checkpoint-Versuch](../run/qa-mainline064-run24/evidence/installed-checkpoint/result.json)

The second checkpoint run wrote the native save and owner sidecar,
changed both positions and reduced the guest's health from 550 to 540.
After load the guest rejoined slot 1. Health returned to 550 and both
positions matched the saved locations at the recorded precision.
The test driver timed out waiting for the earlier host clock and the
restored guest in the same sample. The next run checks the host clock
and guest restoration in sequence. / Im zweiten Checkpoint-Lauf
entstanden der native Spielstand und die zugehörigen Spielerdaten.
Beide Positionen änderten sich, die Gesundheit des Gasts sank von 550
auf 540. Nach dem Laden trat der Gast wieder in Slot 1 bei und hatte
erneut 550 Gesundheit. Beide Positionen entsprachen den gespeicherten
Werten auf die erfasste Genauigkeit. Der Testtreiber erwartete die
frühere Host-Spielzeit und den bereits wieder verbundenen Gast in
derselben Stichprobe und lief ins Zeitlimit. Der nächste Lauf prüft
beide Schritte nacheinander.
[Second checkpoint observation / Zweite Checkpoint-Beobachtung](../run/qa-mainline064-run24/evidence/installed-checkpoint-run2/checkpoint.json)

The third run passed with the installed AppImage shared by candidates
24 and 26. In UO Training, loading the native save rewound the host
clock from 10,939 to 6,600 ms. The guest rejoined slot 1, both player
positions returned to the saved values at the recorded precision, and
the guest's health recovered from 540 to 550. Both players moved again
after the reload and both processes exited normally. /

Der dritte Lauf mit dem installierten AppImage der Kandidaten 24 und 26
bestand. Beim Laden des nativen Spielstands in UO Training sprang die
Host-Spielzeit von 10.939 auf 6.600 ms zurück. Der Gast trat wieder
in Slot 1 bei, beide Spielerpositionen entsprachen den gespeicherten
Werten auf die erfasste Genauigkeit und die Gesundheit des Gasts stieg
von 540 auf 550. Anschließend konnten sich beide Spieler wieder bewegen.
Beide Prozesse endeten regulär.
[Checkpoint measurements / Checkpoint-Messwerte](../run/qa-mainline064-run24/evidence/installed-checkpoint-run3/checkpoint.json) ·
[Packaged run / Paketlauf](../run/qa-mainline064-run24/evidence/installed-checkpoint-run3/result.json)

The installed Linux AppImage was also exercised across two isolated
home routers, once by direct UDP via port forwarding and once over
WireGuard. The direct preflight verified both simulated LANs can use the
private X display. It also confirmed the expected denied packets before
the port forward and firewall rule, then verified two-way UDP with the
translated addresses. Physical uplinks and Tailscale service behavior require
their own checks. / Das installierte Linux-AppImage wurde außerdem
über zwei isolierte Heimrouter geprüft, einmal direkt per UDP mit
Portweiterleitung und einmal über WireGuard. Die Vorprüfung bestätigte,
dass beide simulierten LANs das private X-Display erreichen. Sie
bestätigte auch die erwartete UDP-Sperre vor der Portweiterleitung und
Firewall-Freigabe und den anschließenden UDP-Verkehr mit übersetzten
Adressen in beide Richtungen. Echte Anschlüsse und der Tailscale-Dienst
brauchen eigene Prüfungen.
[Isolated network preflight / Vorprüfung der isolierten Netze](../run/qa-mainline064-run24/evidence/installed-network-preflight.json)

The direct installed-game test passed. Two packaged Linux/Wine instances
entered UO Training through separate simulated home routers and a
translated WAN port. Both rendered the other player's label while game
clocks advanced. Both exited normally. The same scenario passed through
WireGuard while the public game port remained blocked. These cover two
simulated topologies with the Linux AppImage shared by candidates 24 and 26.
/ Der direkte Test aus dem installierten Paket bestand. Zwei
Linux/Wine-Instanzen erreichten UO Training über getrennte simulierte
Heimrouter und einen weitergeleiteten WAN-Port. Beide zeigten den Namen
des Mitspielers an, während die Spielzeiten weiterliefen. Beide endeten
regulär. Dasselbe Szenario bestand über WireGuard, während der öffentliche
Spielport gesperrt blieb. Geprüft wurden zwei simulierte Topologien mit
dem gemeinsamen Linux-AppImage der Kandidaten 24 und 26.
[Direct connection game test / Spieltest mit direkter Verbindung](../run/qa-mainline064-run24/evidence/installed-network-direct/result.json) ·
[WireGuard game test / Spieltest über WireGuard](../run/qa-mainline064-run24/evidence/installed-network-wireguard/result.json)

An additional run blocked game UDP for 15.3 seconds on the simulated
direct route after both Linux/Wine players had joined UO Training. The
guest entered recovery while the host clock continued. Once UDP was
restored, the same guest process rejoined slot 1 and began receiving
fresh snapshots. Both processes exited normally. This run covers
automatic recovery over the simulated direct route. /

In einem weiteren Lauf wurde der UDP-Spielverkehr auf dem simulierten
direkten Verbindungsweg für 15,3 Sekunden gesperrt, nachdem beide
Linux/Wine-Spieler UO Training betreten hatten. Der Gast versuchte,
die Verbindung wiederherzustellen, während die Host-Spielzeit weiterlief.
Nach der Freigabe trat derselbe Gastprozess wieder in Slot 1 bei und
empfing neue Spielzustände. Beide Prozesse endeten regulär. Damit ist
die automatische Wiederverbindung auf diesem simulierten Weg geprüft.
[Recovery measurements / Messwerte zur Wiederverbindung](../run/qa-mainline064-run24/evidence/installed-network-direct-interruption/interruption.json) ·
[Packaged run / Paketlauf](../run/qa-mainline064-run24/evidence/installed-network-direct-interruption/result.json)

Offen sind unter anderem Fokus und Eingabe auf echter Hardware,
Verbindungstests über getrennte Internetanschlüsse, vollständige
Kampagnen- und längere Stabilitätsläufe sowie der Nachweis zur Weitergabe
von Paketbestandteilen. Zu jedem Ergebnis Paketprüfsummen, geprüften
Quellstand und verwendete Netzwerktopologie festhalten.

Candidate 20 passed a 15-minute Training session with two installed
Linux/Wine players over local UDP. Across 91 samples, the host clock and
guest snapshot clock advanced and the guest stayed in the same slot.
The guest restarted and rejoined after the observation period. All game
processes exited cleanly and the fixture was removed. The sampling measured
process memory and clocks under Xvfb. Frame times, leaks in longer sessions,
and behavior on separate computers are still open. /

Kandidat 20 bestand eine 15-minütige Training-Sitzung mit zwei installierten
Linux/Wine-Spielern über lokales UDP. In 91 Stichproben liefen die Host- und
die Snapshot-Zeit des Gasts weiter. Der Gast blieb im selben Spielerslot.
Nach der Messung startete der Gast neu und trat wieder bei. Alle Spielprozesse
endeten regulär. Die temporäre Testumgebung wurde entfernt. Gemessen wurden
Prozessspeicher und Spielzeiten unter Xvfb. Bildzeiten, Speicherlecks bei
längeren Sitzungen und das Verhalten auf getrennten Rechnern bleiben offen.
[Session result / Sitzungsergebnis](../run/qa-mainline064-run20/evidence/session-soak/result.json) ·
[Measurement summary / Messwerte](../run/qa-mainline064-run20/evidence/session-soak/measurement-summary.json)

The Linux AppImage shared by candidates 22 and 26 completed 45 minutes
of local UO Training under Linux/Wine on two private Xvfb displays.
Across 270 samples and 45 input pulses, host and guest clocks advanced
and the guest stayed in slot 1. Sampled RSS plus swap peaked at 551 MiB
for the host and 557 MiB for the guest. It stayed around 392 and 387 MiB
respectively in the last five minutes. Both games exited cleanly.
The combined driver then failed its nameplate toggle check. The end
captures show that the players were no longer facing one another.
The queued retest requires both labels to be visible again before
changing the guest setting and restarting the guest. This run measured
session continuity and process memory on one machine. /
Das gemeinsame Linux-AppImage der Kandidaten 22 und 26 lief 45 Minuten
in UO Training mit zwei Linux/Wine-Spielern auf privaten Xvfb-Displays.
In 270 Stichproben mit 45 Eingabeimpulsen liefen beide Spielzeiten weiter
und der Gast blieb in Slot 1. Der gemessene Arbeitsspeicher einschließlich
Auslagerung erreichte maximal 551 MiB beim Host und 557 MiB beim Gast.
In den letzten fünf Minuten lag er bei rund 392 beziehungsweise
387 MiB. Beide Spielprozesse endeten regulär. Beim anschließenden Test
der Namensanzeige lief der kombinierte Testtreiber in ein Zeitlimit.
Die Aufnahmen zeigen, dass die Spieler zu diesem Zeitpunkt in
verschiedene Richtungen blickten. Die eingeplante Nachprüfung verlangt
vor dem Umschalten und Gastneustart wieder zwei sichtbare Namensanzeigen.
Gemessen wurden Sitzungsstabilität und Prozessspeicher auf einem Rechner.
[45-minute measurement / 45-Minuten-Messung](../run/qa-mainline064-run22/evidence/session-soak/measurement-summary.json) ·
[Combined test result / Ergebnis des kombinierten Tests](../run/qa-mainline064-run22/evidence/session-soak/result.json)

The separate preference retest passed with the same installed Linux
runtime. Turning removed both labels from view. Facing the teammates
again restored both labels before the test changed the guest setting.
The guest hid names independently of the host, kept that setting after
a full game restart and rejoin, and showed names again when re-enabled.
All three game processes exited normally. / Die separate Wiederholung
mit derselben installierten Linux-Laufzeit bestand. Beim Wegdrehen
verschwanden beide Namensanzeigen aus dem Sichtfeld. Nach der Rückkehr
waren beide wieder sichtbar. Das Ausblenden beim Gast ließ die Anzeige
beim Host eingeschaltet. Die Gasteinstellung blieb nach Spielneustart
und erneutem Beitritt erhalten. Beim Wiedereinschalten erschienen die
Namen erneut. Alle drei Spielprozesse endeten regulär.
[Retest / Nachtest](../run/qa-mainline064-run22/evidence/nameplate-post-soak-retest/result.json) ·
[Restored guest label / Wieder sichtbarer Name beim Gast](../run/qa-mainline064-run22/evidence/nameplate-post-soak-retest/guest-restored.jpg)

The follow-up focus probe reached the rendered mission and dismissed the
briefing. In private Xvfb without a window manager, the Wine companion
could not make the game the foreground window. The focus measurement
did not run. Openbox was prepared for the retest in a private directory
using packages checked against the CachyOS archive hashes.
/ Die anschließende Fokusprüfung erreichte die gerenderte Mission und
schloss das Briefing. Auf dem privaten Xvfb-Display ohne Fenstermanager
konnte das Wine-Testprogramm das Spiel nicht in den Vordergrund holen.
Die Fokusmessung fand daher nicht statt. Für die Nachprüfung ist
Openbox aus dem mit CachyOS-Paketprüfsummen abgeglichenen Archiv
separat vorbereitet.
[Focus attempt / Fokusprüfung](../run/qa-mainline064-run22/evidence/installed-focus/1920x1080/focus-result.json) ·
[Private window manager / Separater Fenstermanager](../run/qa-mainline064-run22/evidence/isolated-wm-provenance.json)

The Openbox retest passed on the installed Linux/Wine game in windowed
Pathfinder at 1920×1080. Synthetic relative motion changed the view by
9.9° while focused. The view stayed fixed while a companion window had
focus and when focus returned. New relative motion then changed the
view by 13.2°. The game exited normally. Physical mouse and desktop
shortcut acceptance remain separate. / Die Nachprüfung mit Openbox
bestand im installierten Linux/Wine-Spiel in Pathfinder im Fenstermodus
bei 1920×1080. Synthetische relative Mausbewegung änderte die Blickrichtung
bei aktivem Spiel um 9,9°. Im Hintergrund und beim Zurückwechseln blieb
die Blickrichtung unverändert. Neue Mausbewegung änderte sie anschließend
um 13,2°. Das Spiel endete regulär. Tests mit der physischen Maus und
Desktop-Tastenkürzeln stehen separat aus.
[Window focus measurement / Messung des Fensterfokus](../run/qa-mainline064-run22/evidence/installed-focus-run2/1920x1080/focus-result.json) ·
[Rendered mission / Gerenderte Mission](../run/qa-mainline064-run22/evidence/installed-focus-run2/1920x1080/after-click.jpg)

The repeated Windows-to-Windows test passed for the installed game files
that are unchanged in candidate 26. Five installed binaries matched the
package lock, including the launcher and runtime core. Two native
Windows 11 games in one QEMU guest reached United Fronts `grave` over
local UDP. Both runtime clocks advanced and both games stopped normally.
/ Der wiederholte Windows-Zweiertest bestand mit den installierten
Spieldateien, die in Kandidat 26 unverändert enthalten sind. Fünf
Programme und Bibliotheken stimmten mit den Paketprüfsummen überein,
darunter Launcher und Spielkern. Zwei native Windows-11-Spielprozesse
in einer QEMU-VM erreichten United Fronts `grave` über lokales UDP.
Beide Laufzeituhren liefen weiter und beide Spiele endeten regulär.
[Current Windows pair / Aktueller Windows-Zweiertest](../run/qa-mainline064-run26/evidence/windows-local-pair/result.json)

For the Windows input retest, the running QEMU guest reports the
absolute vdagent mouse as active. QEMU also offers a relative PS/2 mouse
and an absolute HID tablet. The QA fixture's launcher and core hashes
match the current package runtime. The next input test should measure
the active vdagent path before comparing devices. / Für die
Windows-Eingabeprüfung meldet die
laufende QEMU-VM die absolute vdagent-Maus als aktiv. QEMU bietet
außerdem eine relative PS/2-Maus und ein absolutes HID-Tablet an. Die
Prüfsummen von Launcher und Spielkern in der Testinstallation stimmen
mit dem aktuellen Paket überein. Der nächste Eingabetest soll zuerst
den aktiven vdagent-Pfad prüfen und dann die Geräte vergleichen.
[QEMU device inventory / QEMU-Geräteliste](../run/qa-mainline064-run26/evidence/windows-input-preflight.json) ·
[Windows fixture / Windows-Testinstallation](../run/qa-mainline064-run26/evidence/windows-input-fixture-preflight.json)

The native Windows input probe reproduced the reported camera jump
with the bundled candidate 26 runtime in windowed Pathfinder. One
absolute USB tablet event aimed 15 pixels right and 3 pixels down
from the window center changed yaw by 164.02° and pitch by 87.89°.
Three 8-count relative PS/2 events changed yaw by 2.64° and left
pitch unchanged. The injected absolute vdagent event produced no
camera change before or after restoring the game window. The probe
minimized the owned window and restored its focus through Win32.
It restored the initial QEMU input device, shut down the game normally
and removed the test fixture. The VM was running with `-display none`.
The visible GTK viewer, physical pointer capture and desktop shortcuts
need their own checks. The first W sample overlapped the parachute
sequence and does not isolate key-driven movement. /

Die native Windows-Eingabeprüfung reproduzierte den gemeldeten
Blicksprung mit der Laufzeit von Kandidat 26 in Pathfinder im Fenstermodus.
Ein absolutes USB-Tablet-Ereignis mit einem Zielpunkt 15 Pixel rechts
und 3 Pixel unter der Fenstermitte änderte die Blickrichtung horizontal
um 164,02° und vertikal um 87,89°. Drei relative PS/2-Impulse mit je
8 Einheiten änderten sie horizontal um 2,64°. Die vertikale Blickrichtung
blieb gleich. Das eingespeiste absolute vdagent-Ereignis änderte den
Blick weder vor noch nach dem Wiederherstellen des Spielfensters.
Der Test minimierte das eigene Fenster per Win32 und gab ihm den Fokus
zurück. Er stellte das ursprüngliche QEMU-Eingabegerät wieder her,
beendete das Spiel regulär und entfernte die Testinstallation. Die VM
lief mit `-display none`. Die sichtbare GTK-Ansicht, der Mausfang mit
physischer Maus und Desktop-Tastenkürzel sind separat zu prüfen.
Die erste W-Messung fiel in die Fallschirmsequenz und erfasst deshalb
auch geskriptete Bewegung.
[Windows input measurements / Windows-Eingabemesswerte](../run/qa-mainline064-run26/evidence/windows-input-run2/measurements.json) ·
[Native trace / Natives Protokoll](../run/qa-mainline064-run26/evidence/windows-input-run2/native-input-trace.log)

A repeat waited until the player had landed and come to rest. W, S,
D and A moved the player in the expected directions by 186, 115, 137
and 133 game units, respectively. Height stayed constant for each key.
The repeat also reproduced the tablet jump and the controlled PS/2
movement, then shut down normally. /

Der Wiederholungslauf wartete, bis die Spielfigur gelandet war und
stillstand. W, S, D und A bewegten sie in der jeweils erwarteten
Richtung um 186, 115, 137 und 133 Spieleinheiten. Die Höhe blieb bei
allen vier Tasten gleich. Der Lauf reproduzierte auch den Blicksprung
mit dem Tablet und die kontrollierte PS/2-Bewegung. Das Spiel endete
regulär.
[Grounded movement and pointer retest / Nachtest von Bewegung und Maus](../run/qa-mainline064-run26/evidence/windows-input-run3/measurements.json)

In the YAP source bundled with candidate 26, `WM_INPUT_process` adds
the mouse values to its relative accumulator without checking
`MOUSE_MOVE_ABSOLUTE`. This is consistent with the tablet sample.
The candidate 26 rerun verified `m_rawinput 0` in a separate test
profile. With the same tablet event, yaw changed by 1.65° and pitch
by 0.33°. The relative PS/2 sample still moved yaw by 2.64°. The
vdagent sample still produced no camera movement. /

Im mit Kandidat 26 paketierten YAP-Quellstand addiert `WM_INPUT_process`
die Mauswerte zur relativen Bewegung, ohne `MOUSE_MOVE_ABSOLUTE`
zu prüfen. Das passt zur Tablet-Messung. Im Wiederholungslauf mit
Kandidat 26 war `m_rawinput 0` in einem eigenen Testprofil aktiv.
Dasselbe Tablet-Ereignis änderte den Blick horizontal um 1,65°
und vertikal um 0,33°. Die drei relativen PS/2-Impulse
änderten die horizontale Blickrichtung weiterhin um 2,64°.
Das vdagent-Ereignis änderte den Blick weiterhin nicht.
[YAP source archive / YAP-Quellarchiv](../run/qa-mainline064-run26/installers/CoDUO-YAP-cfb01070-source.zip) ·
[Legacy pointer path / Älterer Eingabepfad](../run/qa-mainline064-run26/evidence/windows-input-run4/measurements.json) ·
[Windows RAWMOUSE](https://learn.microsoft.com/windows/win32/api/winuser/ns-winuser-rawmouse)

The YAP correction is committed locally as `f96ddcc9` on
`qa/0.6.4-yap-absolute-input`, following the isolated upstream focus
cherry-pick. Follow-up `1dc413db` preserves the Win32 function pointer
type when installing the window procedure hook. With raw input enabled,
an absolute device selects the engine's existing cursor path. A moving
relative device resumes raw deltas. Focus loss clears pending movement
and keeps the last pointer mode. A regression probe
compiled the changed input functions against Win32 headers and passed
with controlled API results on Windows 11 QEMU and Wine. The independent
review added coverage for focus loss with a stationary tablet, a
same-frame device change and a missing cursor center. Clang produced a
Win32 object for the full input translation unit. The correction
still needs a complete YAP DLL build and packaged game retests on Windows
and Linux. Candidate 26 still contains the original pinned DLL. /

Die YAP-Korrektur liegt lokal in Commit `f96ddcc9` auf
`qa/0.6.4-yap-absolute-input` und baut auf der getrennt übernommenen
Upstream-Fokuskorrektur auf. Folgecommit `1dc413db` erhält beim
Einrichten der Fensterprozedur den Win32-Funktionszeigertyp. Bei
aktiviertem Raw Input verwendet ein absolutes Eingabegerät den
bestehenden Cursorpfad des Spiels. Sobald sich ein relatives Gerät
bewegt, verarbeitet das Spiel wieder die Rohdaten für relative Bewegung.
Beim Fokusverlust werden ausstehende Bewegungen verworfen und der
letzte Eingabemodus bleibt erhalten. Der Regressionstest kompilierte
die geänderten Eingabefunktionen mit Win32-Headern und bestand mit
kontrollierten API-Ergebnissen in Windows 11 QEMU und Wine. Nach
unabhängiger Prüfung deckt er außerdem Fokusverlust bei einem
ruhenden Tablet, Gerätewechsel innerhalb eines Frames und fehlende
Fenstermittenkoordinaten ab. Clang erzeugte für die vollständige
Eingabedatei ein Win32-Objekt. Offen sind der vollständige YAP-DLL-Build
und die Spieltests aus dem Paket unter Windows und Linux. Kandidat 26
enthält weiterhin die ursprünglich festgelegte DLL.
[Source patch / Quellpatch](../run/qa-yap-focus064-run1/evidence/absolute-input-run2/yap-absolute-input.patch) ·
[Windows dispatch probe / Eingabepfad-Test unter Windows](../run/qa-yap-focus064-run1/evidence/absolute-input-run2/windows-dispatch-result.json) ·
[Wine dispatch probe / Eingabepfad-Test unter Wine](../run/qa-yap-focus064-run1/evidence/absolute-input-run2/wine-extract.log) ·
[Win32 object build / Win32-Objektbau](../run/qa-yap-focus064-run1/evidence/absolute-input-run2/clang-full-input-object.log)

The test VM has 2.7 GiB free on C: and the preflight found no installed
MSBuild toolchain. A Clang/MinGW probe of the full plugin stopped in
upstream `dllmain.cpp` on source and Windows SDK compatibility errors.
Build the complete x86 DLL with the upstream v143 toolchain before
replacing the pinned DLL and source archive. /

In der Test-VM sind auf C: 2,7 GiB frei. Die Vorprüfung fand dort
keine installierte MSBuild-Toolchain. Der Clang/MinGW-Versuch für das
gesamte Plugin scheiterte in der Upstream-Datei `dllmain.cpp` an
Kompatibilitätsfehlern im Quellcode und mit dem Windows SDK. Für die
vollständige x86-DLL zuerst die v143-Toolchain des Upstreams verwenden,
dann die festgelegte DLL samt Quellarchiv ersetzen.
[Native toolchain preflight / Vorprüfung der nativen Toolchain](../run/qa-yap-focus064-run1/evidence/absolute-input-run2/native-toolchain-preflight.json) ·
[Clang compatibility check / Clang-Kompatibilitätsprüfung](../run/qa-yap-focus064-run1/evidence/absolute-input-run2/clang-main-compatibility.log)

The exact `1dc413db` GPL source archive was exported twice with
identical bytes. All 62 files matched the Git tree. The three-patch
series reapplied independently to `cfb01070` and reproduced that tree.
These are local build inputs for the corrected YAP. /

Das GPL-Quellarchiv zu `1dc413db` wurde zweimal bytegleich erzeugt.
Alle 62 Dateien entsprachen dem Git-Baum. Die drei Patches wurden
getrennt auf `cfb01070` angewendet und ergaben denselben Baum.
Die Dateien sind lokale Build-Eingaben für das korrigierte YAP.
[Source archive and patch provenance / Herkunft von Quellarchiv und Patches](../run/qa-yap-focus064-run1/evidence/build-input-run1/provenance.json)

A separate x86 test DLL linked locally with Clang, MinGW and LLD.
This build uses temporary compatibility edits outside the YAP Git
tree. Its pattern scanner keeps the access-violation filter through a
32-bit C bridge compiled with Clang's MSVC target. The isolated bridge
probe read an accessible page and returned safely from a denied read
under Wine. The DLL inspection found the expected DirectDraw exports.
The checksum read from the separate Windows QA fixture matched the
test build. Gameplay results are pending. The unchanged `1dc413db`
source archive above is the input to
the native v143 build. The experimental DLL carries its own build log
and temporary source diff. /

Eine separate x86-Test-DLL wurde lokal mit Clang, MinGW und LLD
gelinkt. Dafür kamen temporäre Kompatibilitätsänderungen außerhalb
des YAP-Git-Baums zum Einsatz. Die Mustersuche behält den Filter für
Speicherzugriffsfehler über eine 32-Bit-C-Funktion, die Clang für das
MSVC-Ziel übersetzt. Deren Einzeltest las unter Wine eine zugängliche
Seite und fing einen gesperrten Lesezugriff ab. Die DLL enthält die
erwarteten DirectDraw-Exporte. Die Prüfsumme der DLL in der separaten
Windows-Testinstallation entsprach dem Test-Build. Das Ergebnis des
Spieltests steht aus. Das unveränderte
Quellarchiv zu `1dc413db` oben bleibt die Eingabe für den nativen
v143-Build. Für die Test-DLL liegen ein eigenes Build-Protokoll und
die temporären Quelländerungen vor.
[x86 link and exports / x86-Link und Exporte](../run/qa-yap-focus064-run1/evidence/build-input-run1/open-toolchain-run7/pe-inspection.log) ·
[Test build provenance / Herkunft des Test-Builds](../run/qa-yap-focus064-run1/evidence/build-input-run1/open-toolchain-run7/build-provenance.json) ·
[Temporary compatibility changes / Temporäre Kompatibilitätsänderungen](../run/qa-yap-focus064-run1/evidence/build-input-run1/open-toolchain-run7/temporary-compatibility.patch) ·
[C bridge source / Quellcode der C-Funktion](../run/qa-yap-focus064-run1/evidence/build-input-run1/open-toolchain-run7/seh-guard.c) ·
[Wine C bridge check / Prüfung der C-Funktion unter Wine](../run/qa-yap-focus064-run1/evidence/build-input-run1/open-toolchain-run3/seh-bridge-wine.log)

The first Windows fixture reseal timed out while its frozen launcher
was handling the setup step. The native suite checker then rejected
the experimental DLL because the old YAP checksum was still in the
variant manifest. Linux produced the same validation error. Those runs
ended without launching the game. The reruns use a new manifest and
runtime lock in their own scratch installations. A follow-up
confirmed that the manifest hash was also checked as an individual
locked file. Both entries are now generated from the same manifest
before the full receipt is verified. /

Beim ersten Windows-Test lief die Prüfung im gepackten Launcher
ins Zeitlimit. Der native Installationsprüfer wies die Test-DLL
danach ab, weil das Kampagnenmanifest noch die bisherige YAP-Prüfsumme
enthielt. Unter Linux trat dieselbe Prüfmeldung auf. In diesen Läufen
wurde das Spiel nicht gestartet. Die Nachtests aktualisieren das
Manifest und die Laufzeit-Prüfsummen in ihren eigenen
Testinstallationen. Die anschließende Prüfung bestätigte, dass die
Prüfsumme des Manifests auch als Eintrag für diese Datei hinterlegt
ist. Beide Einträge werden jetzt aus demselben Manifest abgeleitet,
bevor der vollständige Installationsbeleg geprüft wird.
[Windows launcher timeout / Windows-Launcher-Zeitlimit](../run/qa-mainline064-run26/evidence/windows-input-run5/stage-failure-recovery.json) ·
[Windows checker rejection / Windows-Prüffehler](../run/qa-mainline064-run26/evidence/windows-input-run6/native-result.json) ·
[Linux checker rejection / Linux-Prüffehler](../run/qa-mainline064-run22/evidence/experimental-yap-focus-run1/driver.log)

Two independent experimental DLL builds used a fixed link order and
normalized temporary build paths. They produced byte-identical x86
DLLs. This revision of the build differs from the first experimental
DLL, whose attempts stopped during fixture resealing. A readback
verified the new DLL, manifest, runtime lock and receipt in the
Windows fixture, including the unchanged DLL in the baseline
installation. The Linux driver waits for the Windows job to end
before testing the same reproducible DLL. /

Zwei unabhängige Test-Builds verwendeten eine feste Linkreihenfolge
und vereinheitlichte temporäre Build-Pfade. Sie erzeugten bytegleiche
x86-DLLs. Diese Datei unterscheidet sich von der ersten Test-DLL, mit
der die Prüfungen beim Erstellen der Testinstallation stoppten.
Eine Rückleseprüfung bestätigte DLL, Manifest, Laufzeit-Prüfsummen und
Installationsbeleg in der Windows-Testinstallation sowie die unveränderte
DLL in der Basisinstallation. Der Linux-Testtreiber wartet auf das Ende
des Windows-Laufs und prüft dann dieselbe reproduzierbare DLL.
[DLL reproducibility / Reproduzierbarkeit der DLL](../run/qa-yap-focus064-run1/evidence/build-input-run1/open-toolchain-reproducibility.json) ·
[Verified Windows fixture / Geprüfte Windows-Testinstallation](../run/qa-mainline064-run26/evidence/windows-input-run8/verified-reseal.json) ·
[Windows manifest-lock check / Windows-Prüfung des Manifest-Eintrags](../run/qa-mainline064-run26/evidence/windows-input-run7/native-result.json) ·
[Linux manifest-lock check / Linux-Prüfung des Manifest-Eintrags](../run/qa-mainline064-run22/evidence/experimental-yap-focus-run2/driver.log)

The resealed Windows fixture launched and rendered Pathfinder with the
reproducible DLL and `m_rawinput 1`. WASD moved the grounded player in
the expected directions. The owned game window minimized and regained
focus. The first absolute tablet impulse produced zero yaw and pitch
change. This removes the measured initial jump in that sample, while
usable absolute look is still open. The relative PS/2 sequence changed
yaw by 3.52° with no pitch change. The game exited normally, the original
QEMU input device was restored and the scratch installation was removed.
A follow-up measures distinct tablet positions after the Linux focus test. /

Die neu versiegelte Windows-Testinstallation startete Pathfinder mit
der reproduzierbaren DLL und `m_rawinput 1`. WASD bewegte die Figur
am Boden in die erwarteten Richtungen. Das Testfenster ließ sich
minimieren und erneut fokussieren. Der erste absolute Tablet-Impuls
änderte den Blick horizontal und vertikal um 0°. Damit blieb der
bisherige Sprung in dieser Messung aus. Die Spielbarkeit mit dem
absoluten Gerät steht noch zur Prüfung aus. Die relativ eingespeisten
PS/2-Impulse änderten den Blick horizontal um 3,52°, die vertikale
Richtung blieb gleich. Das Spiel endete regulär. Das ursprüngliche
QEMU-Eingabegerät wurde wieder aktiviert und die Testinstallation
entfernt. Nach dem Linux-Fokustest werden mehrere unterschiedliche
Tablet-Positionen gemessen.
[Windows input and clean exit / Windows-Eingaben und reguläres Ende](../run/qa-mainline064-run26/evidence/windows-input-run8/measurements.json) ·
[Native checker and artifact / Nativer Prüfer und DLL](../run/qa-mainline064-run26/evidence/windows-input-run8/native-result.json)

The same DLL passed the relative mouse and focus probe under Linux/Wine
with Openbox on private Xvfb. Pathfinder rendered in a 1920×1080
window. Relative motion changed yaw by 13.19° while focused. Yaw stayed
fixed while another window held focus and when focus returned. The
next input changed yaw by 13.20°. The game shut down normally and the
temporary game and window manager files were removed. Physical desktop
capture and multiplayer are outside this probe. /

Dieselbe DLL bestand den Test für relative Mausbewegungen und
Fensterfokus unter Linux/Wine mit Openbox auf einem privaten Xvfb.
Pathfinder lief bei 1920×1080 im Fenster. Bei aktivem Spielfenster
änderte die relative Mausbewegung den Blick horizontal um 13,19°.
Im Hintergrund und beim Zurückwechseln blieb der Blick unverändert.
Nach der Rückkehr änderte die nächste Bewegung die Blickrichtung um
13,20°. Das Spiel endete regulär. Die temporäre Testinstallation und
die Dateien des Fenstermanagers wurden entfernt. Physischer Mausfang
und Mehrspielerbetrieb sind separat zu prüfen.
[Linux focus measurements / Linux-Fokusmessung](../run/qa-mainline064-run22/evidence/experimental-yap-focus-run3/1920x1080/focus-result.json) ·
[Artifact verification / Prüfung der DLL](../run/qa-mainline064-run22/evidence/experimental-yap-focus-run3/experimental-yap-stage.json) ·
[Rendered mission / Gerenderte Mission](../run/qa-mainline064-run22/evidence/experimental-yap-focus-run3/1920x1080/after-click.jpg)

The Windows repeat used four different absolute tablet positions
after the first impulse with `m_rawinput 1`. All four subsequent
samples moved the camera. The horizontal changes were 3.08°, 2.53°,
2.09° and 3.30°, with less than 0.67° of pitch change per sample.
The first sample remained at 0°. The same test verified WASD, a
3.52° relative PS/2 movement, focus return, normal exit and cleanup.
This covers injected input in the Windows QEMU game. The visible GTK
viewer and physical desktop capture still require their own checks. /

Der Windows-Nachtest speiste mit `m_rawinput 1` nach dem ersten
Impuls vier unterschiedliche absolute Tablet-Positionen ein. Alle
vier Folgemessungen bewegten den Blick horizontal um 3,08°, 2,53°,
2,09° beziehungsweise 3,30°. Die vertikale Änderung lag jeweils unter
0,67°. Die erste Messung blieb bei 0°. Der Lauf bestätigte außerdem
WASD, 3,52° mit der relativen PS/2-Maus, Fokuswechsel, reguläres Spielende
und Aufräumen. Geprüft wurden eingespeiste Eingaben im Windows-Spiel
unter QEMU. Die sichtbare GTK-Ansicht und der Mausfang am physischen
Desktop brauchen eigene Prüfungen.
[Windows tablet series / Windows-Tablet-Messreihe](../run/qa-mainline064-run26/evidence/windows-input-run9/measurements.json) ·
[Native DLL receipt / Nativer Installationsbeleg](../run/qa-mainline064-run26/evidence/windows-input-run9/native-result.json)

The same reproducible DLL passed a two-player UO Training run over
local UDP under Linux/Wine. Both scratch installations were resealed
with the identical DLL. Both players rendered the other's name.
After the host loaded a native checkpoint, both players returned to
their saved positions, the guest's health was restored and both
players moved again. The guest returned in slot 1 and both
games exited normally. The test installations were removed. /

Dieselbe reproduzierbare DLL bestand einen Zweispielertest in UO
Training über lokales UDP unter Linux/Wine. Beide Testinstallationen
wurden mit derselben DLL geprüft. Beide Spieler sahen den Namen der
jeweils anderen Figur. Nach dem Laden eines nativen Checkpoints
stimmten beide Positionen und die Gesundheit des Gasts wieder mit dem
Spielstand überein. Der Gast kehrte auf Platz 1 zurück und beide
Figuren konnten sich erneut bewegen. Beide Spiele endeten regulär
und die Testinstallationen wurden entfernt.
[Two-player artifact and run / DLL und Zweispielertest](../run/qa-mainline064-run24/evidence/installed-checkpoint-yap-run1/result.json) ·
[Checkpoint evidence / Checkpoint-Nachweis](../run/qa-mainline064-run24/evidence/installed-checkpoint-yap-run1/checkpoint.json)

An additional Wine probe found that a C++ exception did not propagate
through the initial open-toolchain SEH bridge. A follow-up captured
the C++ exception inside the scanner callback and rethrew it on the
MinGW side of the bridge. The probe passed normal read, denied read
and C++ exception cases. Local YAP commit `633d5517` on
`qa/0.6.4-yap-open-build` records that change and the build
compatibility code in the source tree. Two builds of the committed
source produced identical DLLs. The matching source archive contains
63 verified Git files. The Windows tablet and Linux co-op retests of
that DLL are separate from the earlier gameplay results. /

Ein weiterer Test unter Wine zeigte, dass eine C++-Ausnahme die
bisherige SEH-Brücke des alternativen Builds nicht passierte. Der
Nachtest fing die C++-Ausnahme im Scan-Callback ab und löste sie auf
der MinGW-Seite der Brücke erneut aus. Der Test bestand bei normalem
und gesperrtem Lesezugriff sowie bei einer C++-Ausnahme. Der lokale
YAP-Commit `633d5517` auf `qa/0.6.4-yap-open-build` hält diese
Korrektur und die Build-Kompatibilitätsänderungen im Quellbaum fest.
Zwei Builds aus diesem Commit ergaben bytegleiche DLLs. Das zugehörige
Quellarchiv enthält 63 mit Git abgeglichene Dateien. Die Tablet-
Nachprüfung unter Windows und der Koop-Test unter Linux verwenden
diese DLL und werden getrennt von den früheren Spieltests erfasst.
[Initial exception probe / Erster Ausnahmetest](../run/qa-yap-focus064-run1/evidence/build-input-run1/open-toolchain-run8/seh-cpp-unwind-wine-run2.exit) ·
[Corrected exception probe / Korrigierter Ausnahmetest](../run/qa-yap-focus064-run1/evidence/build-input-run1/open-toolchain-run8/seh-preserve-wine.log) ·
[Reproducible build and source archive / Reproduzierbarer Build und Quellarchiv](../run/qa-yap-focus064-run1/evidence/build-input-run1/tracked-build-reproducibility.json)

The DLL built from `633d5517` passed the Windows tablet series and the
two-player Linux/Wine checkpoint retest. Windows again recorded
four controlled tablet responses, with raw input enabled, and a
normal exit. Under Linux/Wine the two players displayed each other's
name, restored the checkpoint and both exited normally. All scratch
installations were removed. Local CoDCoop commit `5c4bfe49` on
`release/0.6.4-candidate27` pins that exact DLL and keeps the upstream
support archive under its existing digest. Both launchers were rebuilt
against the updated source graph. The Linux and Windows staging checks
verified the new DLL and each launcher's runtime lock. The corresponding
YAP source ZIP preserves all tracked files and includes the build recipe
and toolchain metadata. A rebuild using the extracted archive reproduced
the DLL SHA-256. Windows ZIP and Linux AppImage inventory, artifact
checksums and the Linux setup ABI check passed. The Linux setup binary
differs from the previously measured setup. The new AppImage setup
start screen fit all three private Xvfb test cases, including 1366×768
at 200% in German. The screenshot confirms that the bottom actions and
the scrollable area are visible at that setting. Repair and update passed in the owned
Windows 11 QEMU and Linux fixtures. Both verified the four campaign
fingerprints and their canonical launcher shortcuts. Windows preserved nine
config and save hashes, and Linux preserved thirteen. The Windows clean
install, repair, uninstall preview and uninstall passed on the candidate
27 archive contents. The test verified 36 original files and two personal
files after uninstall, restored the pre-test Start menu link and removed
the test fixture. Linux also passed the clean install, repair, uninstall
preview and uninstall. It verified 45 original entries and two personal
files afterwards, and removed the managed shortcuts and test fixture.
The local mixed-platform co-op results follow below. /

Die DLL aus `633d5517` bestand die Windows-Tablet-Messreihe und
den Zweispieler-Checkpoint-Nachtest unter Linux/Wine. Windows meldete
bei aktivem Raw Input erneut vier kontrollierte Tablet-Bewegungen
und ein reguläres Spielende. Unter Linux/Wine sahen beide Spieler
den Namen der jeweils anderen Figur, stellten den Checkpoint wieder
her und beendeten das Spiel regulär. Alle Testinstallationen wurden
entfernt. Der lokale CoDCoop-Commit `5c4bfe49` auf
`release/0.6.4-candidate27` hinterlegt die Prüfsumme genau dieser
DLL. Die Prüfsumme des Upstream-Archivs mit den Zusatzdateien bleibt
bestehen. Beide Launcher wurden mit dem aktualisierten Quellstand
neu gebaut. Die Prüfung der Paketvorbereitung unter Linux und Windows
bestätigte die neue DLL und die Laufzeitmanifest-Prüfsummen beider
Launcher. Das zugehörige YAP-Quellarchiv enthält alle versionierten Dateien,
das Buildskript und die Toolchain-Metadaten. Der Build aus dem
entpackten Archiv reproduzierte die SHA-256-Prüfsumme der DLL. Die Dateilisten von Windows-ZIP
und Linux-AppImage, die Paketprüfsummen und die ABI-Prüfung des Linux-Setups
stimmen. Die Linux-Setup-Datei unterscheidet sich vom zuvor vermessenen Setup.
Die Startseite des neuen AppImage-Setups passte in alle drei privaten
Xvfb-Testansichten, darunter 1366×768 bei 200 % auf Deutsch. Der Screenshot
zeigt dort die sichtbaren unteren Schaltflächen und den scrollbaren Bereich.
Reparatur und Aktualisierung waren in den eigenen Testinstallationen unter
Windows 11 in QEMU und unter Linux erfolgreich. Beide bestätigten die
Prüfsummen der vier Kampagnenprofile und die vorgesehenen Launcher-Verknüpfungen.
Unter Windows blieben neun Einstellungs- und Spielstandsprüfsummen erhalten,
unter Linux dreizehn. Unter Windows bestanden Neuinstallation, Reparatur,
Deinstallationsvorschau und Deinstallation mit den Archivinhalten von
Kandidat 27. Nach der Deinstallation stimmten die Prüfsummen von 36
Originaldateien und zwei persönlichen Dateien. Der Test stellte die
vorherige Startmenü-Verknüpfung wieder her und entfernte die Testinstallation.
Unter Linux bestanden ebenfalls Neuinstallation, Reparatur,
Deinstallationsvorschau und Deinstallation. Anschließend bestätigte der
Test 45 ursprüngliche Einträge und zwei persönliche Dateien. Er entfernte
die von CoDCoop erzeugten Verknüpfungen und die Testinstallation. Die
lokalen plattformübergreifenden Koop-Ergebnisse stehen unten.
[Windows with tracked YAP / Windows mit eingechecktem YAP](../run/qa-mainline064-run26/evidence/windows-input-run10/measurements.json) ·
[Linux co-op with tracked YAP / Linux-Koop mit eingechecktem YAP](../run/qa-mainline064-run24/evidence/installed-checkpoint-yap-run2/result.json) ·
[Candidate 27 source / Quellstand von Kandidat 27](../run/qa-mainline064-run27/evidence/package-source-commit.json) ·
[Linux and Windows staging / Paketvorbereitung für Linux und Windows](../run/qa-mainline064-run27/evidence/stage-verification.json) ·
[YAP rebuild from the extracted source archive / YAP-Build aus dem entpackten Quellarchiv](../run/qa-mainline064-run27/evidence/yap-source-package.json) ·
[Verified archive contents / Geprüfte Archivinhalte](../run/qa-mainline064-run27/evidence/package-content.json) ·
[Linux setup scaling / Skalierung des Linux-Setups](../run/qa-mainline064-run27/evidence/linux-setup-scaling/result.json) ·
[Windows repair and update / Windows-Reparatur und -Aktualisierung](../run/qa-mainline064-run27/evidence/windows-update-result.json) ·
[Linux repair and update / Linux-Reparatur und -Aktualisierung](../run/qa-mainline064-run27/evidence/linux-update-result.json) ·
[Windows clean installation and uninstall / Windows-Neuinstallation und -Deinstallation](../run/qa-mainline064-run27/evidence/windows-installed-lifecycle.json) ·
[Linux clean installation and uninstall / Linux-Neuinstallation und -Deinstallation](../run/qa-mainline064-run27/evidence/linux-uninstall-package-result.json)

The bilingual release notes, changelog and YAP integration guide now record
the Windows virtual tablet fix. The release notes and YAP guide name the
matching source archive.
Local documentation commit `3d5bcb8f` is based on the packaged candidate.
It changes no package source inputs. /

Die zweisprachigen Versionshinweise, das Änderungsprotokoll und die
YAP-Integrationsdokumentation beschreiben die Korrektur für virtuelle Tablets
unter Windows. Die Versionshinweise und die YAP-Integrationsdokumentation
nennen das passende Quellarchiv.
Der lokale Dokumentationscommit `3d5bcb8f` basiert auf dem paketierten
Kandidaten. Die Build-Eingaben der Pakete bleiben identisch.
[Documentation commit / Dokumentationscommit](../run/qa-mainline064-run27/evidence/release-notes-commit.json)

The local Python 3.12 and PySide test run at documentation commit
`3d5bcb8f` ran 471 tests with 416 passes and 55 skips. The test environment
was removed. Hosted CI is still open. The candidate 27 archive audit
found no flagged regular filenames or credential indicators in inspected
configuration files. It checked 79 Windows and 81 Linux configuration files
up to 2 MiB. It did not scan binaries, embedded resources or nested archives.
Both packages exclude the manifest-listed full base archives and include
the same 21 third-party inputs from the previous review. Their presence and
hashes are verified. Redistribution clearance remains open. /

Der lokale Testlauf mit Python 3.12 und PySide am Dokumentationscommit
`3d5bcb8f` führte 471 Tests aus. 416 bestanden, 55 wurden übersprungen. Die
Testumgebung wurde entfernt. Gehostete CI ist weiterhin offen. Die
Archivprüfung von Kandidat 27 fand bei den regulären Dateinamen und den
untersuchten Konfigurationsdateien keine Auffälligkeiten. Sie prüfte 79
Windows- und 81 Linux-Konfigurationsdateien bis 2 MiB auf Hinweise auf
Zugangsdaten. Binärdateien, eingebettete Ressourcen und verschachtelte
Archive waren außerhalb des Prüfumfangs. Die im Manifest aufgeführten
vollständigen Grundspielarchive fehlen in beiden Paketen. Beide enthalten
dieselben 21 bereits überprüften Drittdateien. Ihr Vorhandensein und ihre
Prüfsummen sind bestätigt. Die Freigabe zur Weitergabe ist offen.
[Local Python/PySide results / Lokale Python-/PySide-Ergebnisse](../run/qa-mainline064-run27/evidence/exact-commit-python312/unittest.log) ·
[Package content audit / Prüfung der Paketinhalte](../run/qa-mainline064-run27/evidence/release-content-audit.json)

In the candidate 27 Windows-host case, the Linux guest started in SP
Improved, followed the host into United Fronts, and joined `grave` over
the local QEMU UDP forward 50.7 seconds after the join request. Both installed games
used the candidate 27 DLL. They exited normally and the scratch test
environment was removed. With Linux hosting, Windows followed the same
automatic chapter selection and joined `kuban1` over QEMU user-mode NAT
48.7 seconds after the join request. All game processes stopped normally and the temporary
test environment was removed. These runs used local UDP. The external
connection methods still need candidate 27 retests. /

Bei Kandidat 27 hostete Windows. Der Linux-Gast startete in SP Improved,
folgte dem Host zu United Fronts und trat 50,7 Sekunden nach der
Beitrittsanfrage über die lokale QEMU-UDP-Weiterleitung der Mission `grave` bei. Beide Installationen
verwendeten die DLL von Kandidat 27. Die Spiele endeten regulär und die
temporäre Testumgebung wurde entfernt. Als Linux hostete, wechselte
der Windows-Gast ebenfalls automatisch den Kampagnenabschnitt und trat
48,7 Sekunden nach der Beitrittsanfrage über QEMU-NAT der Mission `kuban1` bei. Alle
Spielprozesse endeten regulär und die temporäre Testumgebung wurde
entfernt. Beide Läufe nutzten lokales UDP. Die externen Verbindungswege
sind mit Kandidat 27 noch zu prüfen.
[Windows host and Linux guest / Windows-Host und Linux-Gast](../run/qa-mainline064-run27/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Linux host and Windows guest / Linux-Host und Windows-Gast](../run/qa-mainline064-run27/evidence/late-join-mixed/mixed-package-late-join.json)

The candidate 27 same-platform runs also passed. Two Windows games in the
same Windows 11 QEMU guest rendered United Fronts `grave` over loopback
UDP. Two Linux/Wine games showed both nameplates in UO Training and
restored the checkpoint. Both players could move afterwards. The separate
Linux network namespace test passed direct UDP after forwarding, interruption,
and rejoin in slot 1. The simulated two-home topology verified the port
forward and firewall behavior. The live two-internet-connection test
remains open. The scratch installations were removed. /

Auch die Läufe mit zwei Spielern auf derselben Plattform bestanden für
Kandidat 27. Zwei Windows-Spiele in derselben Windows-11-QEMU-VM zeigten
United Fronts `grave` über Loopback-UDP. Zwei Linux/Wine-Instanzen zeigten
in UO Training beide Spielernamen an und stellten den Checkpoint wieder
her. Anschließend konnten sich beide Spieler bewegen. Der separate
Linux-Netzwerktest bestätigte direktes UDP mit Weiterleitung,
Verbindungsunterbrechung und Wiederbeitritt auf Platz 1. Die simulierten
Heimnetze bestätigten die Wirkung von Portweiterleitung und Firewall.
Der Test über zwei echte Internetanschlüsse ist offen. Die
temporären Testinstallationen wurden entfernt.
[Windows pair / Windows-Spielpaar](../run/qa-mainline064-run27/evidence/windows-local-pair/result.json) ·
[Linux checkpoint / Linux-Checkpoint](../run/qa-mainline064-run27/evidence/installed-checkpoint/checkpoint.json) ·
[Linux pair / Linux-Spielpaar](../run/qa-mainline064-run27/evidence/installed-checkpoint/result.json) ·
[Simulated UDP interruption / Simulierter UDP-Abbruch](../run/qa-mainline064-run27/evidence/installed-network-direct-interruption/interruption.json) ·
[Isolated UDP topology / Isolierter UDP-Netzaufbau](../run/qa-mainline064-run27/evidence/installed-network-direct-interruption/result.json)

With the same candidate, the Linux/Wine UO lobby recorded one player,
two players, one after a simulated unexpected guest exit and two after rejoin.
The pair then entered Training and the guest received game snapshots.
The surviving game processes closed normally, and the scratch fixture
was removed. Repeat packaging of the candidate 27 Windows installer
with its staged suite and of the Linux AppDir reproduced both outer
archives byte for byte. /

Mit demselben Kandidaten meldete die UO-Lobby unter Linux/Wine zunächst
einen, dann zwei Spieler, nach dem simulierten unerwarteten Gastende wieder einen
und nach dem Wiederbeitritt erneut zwei. Anschließend startete das Paar
Training und der Gast empfing Spielzustände. Die verbleibenden
Spielprozesse endeten regulär und die Testinstallation wurde entfernt.
Beim erneuten Verpacken des Windows-Installers mit seiner vorbereiteten
Suite und des Linux-AppDir von Kandidat 27 entstanden beide
Archivdateien bytegleich.
[Lobby reconnect / Wiederbeitritt zur Lobby](../run/qa-mainline064-run27/evidence/native-lobby-reconnect-run2/result.json) ·
[Outer archive repeat / Wiederholte Archivpaketierung](../run/qa-mainline064-run27/evidence/outer-repack-result.json)

The read-only external test preflight found IPv4 default routes on Ethernet on both
sides, no WLAN carrier on Linux, and a stopped Linux Tailscale backend.
Steam processes were present on both sides. Independent internet paths,
Steam sign-in and live peer connectivity still need verification. The
earlier preview passes in the connection acceptance section below retain
their original scope. /

Die lesende Vorprüfung für externe Verbindungen fand auf beiden Seiten
IPv4-Standardrouten über Ethernet, keine WLAN-Verbindung unter Linux und
ein gestopptes Tailscale-Backend unter Linux. Steam-Prozesse liefen auf beiden Seiten.
Getrennte Internetwege, Steam-Anmeldung und aktuelle Erreichbarkeit müssen
noch verifiziert werden. Die früheren Erfolge der Vorschau im Abschnitt
zur Verbindungsabnahme behalten ihren damaligen Prüfumfang.
[External connection preflight / Vorprüfung für externe Verbindungen](../run/qa-mainline064-run27/evidence/external-connectivity-preflight.json)

A private Xvfb interaction test of the candidate 27 Linux setup showed
that the folder and settings pages were usable at 1366×768 and 200%.
In English and German, Continue and Back worked, the settings scrolled
with the scrollbar, and Install remained visible. No install was triggered.
A separate wheel probe over the closed resolution list changed the value
from 1366×768 to 3840×2160 instead of scrolling the form. Local candidate
28 commit `c9951af9` lets the form receive wheel events from closed selectors
and number fields. The English and German source retests confirmed the
scroll and the retained resolution. The extracted candidate 28 AppImage
then passed the same English and German wheel check at 1366×768 and 200%.
The Linux setup AppDir passed its GLIBC 2.35 ABI check. Both suite inventories
and all four artifact checksums were verified. The Windows package and both
game payloads match candidate 27. The rebuilt Linux installer passed the
clean-install, repair, uninstall preview and uninstall cycle. It verified
45 original entries and two personal files afterwards and removed the
managed shortcuts and test fixture. Repackaging the same frozen setup and
suite produced an AppImage with the same SHA-256. The repetition reused
the existing executables. /

Ein Interaktionstest des Linux-Setups von Kandidat 27 unter privatem Xvfb
prüfte die Ordner- und Einstellungsseiten bei 1366×768 und 200 %.
Auf Deutsch und Englisch funktionierten Weiter und Zurück. Mit der
Scrollleiste konnte man durch die Einstellungen scrollen, während
Installieren sichtbar blieb. Der Test löste keine Installation aus.
Ein separater Mausradtest über der geschlossenen Auflösungsliste änderte
den Wert von 1366×768 auf 3840×2160. Dabei scrollte das Formular nicht.
Der lokale Commit `c9951af9` für Kandidat 28 leitet Mausradereignisse
aus geschlossenen Auswahllisten und Zahlenfeldern an das Formular weiter.
Die Quelltests auf Deutsch und Englisch bestätigten das Scrollen und die
beibehaltene Auflösung. Das entpackte AppImage von Kandidat 28 bestand
denselben Mausradtest auf Deutsch und Englisch bei 1366×768 und 200 %.
Das Linux-Setup bestand die ABI-Prüfung mit GLIBC 2.35. Beide Dateilisten
und alle vier Artefaktprüfsummen wurden verifiziert. Das Windows-Paket
und die Spielinhalte beider Plattformen stimmen mit Kandidat 27 überein.
Das neu gebaute Linux-Setup bestand Neuinstallation, Reparatur,
Deinstallationsvorschau und Deinstallation. Anschließend stimmten
45 ursprüngliche Einträge und zwei persönliche Dateien. Die erzeugten
Verknüpfungen und die Testinstallation wurden entfernt. Die erneute
Paketierung aus dem gleichen vorbereiteten Setup und der gleichen Suite
ergab die gleiche AppImage-Prüfsumme. Dabei wurden die vorhandenen
Programmdateien wiederverwendet.
[Wizard interaction / Bedienung des Setup-Assistenten](../run/qa-mainline064-run27/evidence/linux-setup-review-page-run4/result.json) ·
[Wheel reproduction / Nachweis der unbeabsichtigten Auflösungsänderung](../run/qa-mainline064-run27/evidence/linux-setup-review-page-run2/settings-scrolled-en.txt) ·
[Wheel fix source retest / Quellnachtest der Mausradkorrektur](../run/qa-mainline064-run27/evidence/linux-setup-wheel-source-run3/result.json) ·
[Candidate 28 source / Quellstand von Kandidat 28](../run/qa-mainline064-run28/evidence/package-source-commit.json) ·
[Closed fields and deliberate keyboard input / Geschlossene Felder und gezielte Tastatureingabe](../run/qa-mainline064-run28/evidence/setup-selection-input.json) ·
[Packaged wheel retest / Mausradnachtest aus dem Paket](../run/qa-mainline064-run28/evidence/linux-setup-wheel/result.json) ·
[Linux setup ABI / ABI des Linux-Setups](../run/qa-mainline064-run28/evidence/linux-setup-abi.json) ·
[Candidate 28 artifacts / Artefakte von Kandidat 28](../run/qa-mainline064-run28/evidence/integrated-package-result.json) ·
[Candidate 28 Linux lifecycle / Linux-Installationszyklus von Kandidat 28](../run/qa-mainline064-run28/evidence/linux-uninstall-package-result.json) ·
[Candidate 28 AppImage repack / Erneute AppImage-Paketierung von Kandidat 28](../run/qa-mainline064-run28/evidence/linux-outer-repack-result.json) ·
[Exact-commit Python tests / Python-Tests am exakten Commit](../run/qa-mainline064-run28/evidence/exact-commit-python312/unittest.log)

A separately marked QA source matched 20 of the 21 reviewed package
inputs byte for byte.
It lacked `steam_api.dll`. A read-only check of the registered Steam
libraries found no SteamVR installation to verify the origin lead in
the source code. The four mod PK3s had no license-like document entries,
and the two companion readmes did not contain license or redistribution
keywords. The published mod pages identify releases. Their package
payloads have not been matched to our hashes. No redistribution clearance
was established for the reviewed inputs. /

Eine separat markierte QA-Quelle stimmte bei 20 der 21 überprüften
Paketeingaben bytegenau überein.
`steam_api.dll` fehlte. In den registrierten Steam-Bibliotheken fand
die lesende Prüfung keine SteamVR-Installation, um den Herkunftshinweis
im Code zu bestätigen. Die vier Mod-PK3s enthielten keine als Lizenz,
Hinweis oder README benannten Dokumente. In den beiden beiliegenden
README-Dateien fand die Stichwortprüfung keinen Lizenz- oder
Weitergabehinweis. Die Veröffentlichungsseiten identifizieren Mod-Releases.
Die veröffentlichten Dateiinhalte wurden noch nicht unseren Prüfsummen
zugeordnet. Eine Freigabe zur Weitergabe der überprüften Eingaben ist offen.
[QA source comparison / Vergleich der QA-Quelle](../run/qa-mainline064-run28/evidence/user-supplied-input-source-check.json) ·
[SteamVR origin check / Prüfung des SteamVR-Herkunftshinweises](../run/qa-mainline064-run28/evidence/steamvr-dll-origin-check.json) ·
[SP Improved](https://www.moddb.com/mods/singleplayer-improved/downloads/singleplayer-improved-15-full) ·
[United Fronts](https://www.moddb.com/mods/call-of-duty-united-fronts/downloads/united-fronts-11) ·
[Steamworks SDK API](https://partner.steamgames.com/doc/sdk/api)

The split-source assembly test removed all 21 reviewed inputs from
temporary Linux and Windows suites. It substituted the 20 matching files
from the separate QA folder. The package validator rejected the missing
Steam DLL. Adding the exact DLL from the existing test package restored
both inventories to their original hashes, with 554 Linux and 395 Windows
staged files. The temporary suites were removed. The test verifies local
assembly and checksum enforcement. The production installer still uses
the current package contents. The independent source and redistribution
status of the Steam DLL are open. /

Der Test mit getrennten Quellen entfernte alle 21 überprüften Eingaben
aus temporären Linux- und Windows-Suites. Er ersetzte 20 davon durch die
passenden Dateien aus dem separaten QA-Ordner. Die Paketprüfung lehnte die
fehlende Steam-DLL ab. Mit der exakten DLL aus dem vorhandenen Testpaket
stimmten beide Dateilisten wieder mit den ursprünglichen Prüfsummen
überein. Geprüft wurden 554 Dateien für Linux und 395 für Windows. Die
temporären Suites wurden entfernt. Der Test belegt die lokale
Zusammenstellung und die erzwungene Prüfsummenprüfung. Der produktive
Installer verwendet weiterhin die derzeitigen Paketinhalte. Die
unabhängige Quelle und die Freigabe zur Weitergabe der Steam-DLL sind offen.
[Split-source package test / Paketprüfung mit getrennten Quellen](../run/qa-mainline064-run28/evidence/local-reconstruction-result.json)

Candidate 20 passed the Windows-to-Windows join in United Fronts `grave`.
Two packaged Windows games in one Windows 11 QEMU guest used loopback UDP.
The host reported two active players, both instances rendered the map,
and both exited normally. The Python observer failed while reading the
completed result. The native report, task exit code and per-player logs
verified the pass independently. The observer now reads the result file
directly, and the test fixture was removed. /

Kandidat 20 bestand den Beitritt von Windows zu Windows in United Fronts
`grave`. Zwei installierte Windows-Spielinstanzen in derselben Windows-11-VM
verbanden sich über lokales UDP. Der Host meldete zwei aktive Spieler,
beide Instanzen zeigten die Karte an und endeten regulär. Der Python-Treiber
scheiterte beim Einlesen des fertigen Ergebnisses. Nativer Bericht,
Aufgaben-Rückgabecode und Ereignisprotokolle beider Spieler bestätigten
den bestandenen Test. Der Treiber liest die Ergebnisdatei jetzt direkt.
Die temporäre Testumgebung wurde entfernt.
[Windows pair result / Windows-Zweiertest](../run/qa-mainline064-run20/evidence/windows-local-pair/recovered-result.json) ·
[Windows driver syntax check / Syntaxprüfung des Windows-Testtreibers](../run/qa-mainline064-run20/evidence/windows-local-pair-native-parser.json)

Candidate 20's Windows host and Linux guest entered the UO credits
directly. The sequence completed naturally 626.7 seconds after the host
game launch was observed. Both players were together in United Fronts
`intro` 33.3 seconds later. All four game processes exited cleanly and
local scratch data was removed. This test used a local QEMU UDP path. /

Der Windows-Host und Linux-Gast stiegen mit Kandidat 20 direkt im
UO-Abspann ein. Er endete 626,7 Sekunden nach dem beobachteten Spielstart
des Hosts von selbst. 33,3 Sekunden später waren beide Spieler gemeinsam
in United Fronts `intro`. Alle vier Spielprozesse endeten regulär. Die
temporäre lokale Testumgebung wurde entfernt. Der Test lief über eine
lokale QEMU-UDP-Verbindung.
[Mixed credits transition / Plattformübergreifender Abspannwechsel](../run/qa-mainline064-run20/evidence/windows-host-credits/mixed-credits-reconnect.json)

The Windows credits process was observed 223.6 seconds after the test
requested launch. Its 420-file verification cache was refreshed against the
unchanged installation receipt shortly before game start. A separate Windows
probe confirmed that creating and removing an NTFS hardlink changes the file's
ChangeTime while preserving its bytes and LastWriteTime. The prior Windows
pair test used hardlinks. Metadata invalidation is consistent with the timing.
The previous cache contents were unavailable to establish the cause. After
gameplay, two CLI quick checks reused the cache and took 3.78 seconds each. /

Im Abspanntest wurde der Windows-Spielprozess 223,6 Sekunden nach der
Startanforderung erkannt. Sein Prüf-Cache für 420 Dateien wurde kurz vor dem
Spielstart zum unveränderten Installationsprotokoll aktualisiert. Ein
separater Windows-Test bestätigte, dass Anlegen und Entfernen eines NTFS-
Hardlinks die Änderungszeit der Dateimetadaten verschiebt. Dateiinhalt und
Schreibzeit blieben gleich. Der vorherige Windows-Zweiertest nutzte Hardlinks.
Die beobachtete Verzögerung passt dazu. Der frühere Cache-Inhalt wurde
nicht erfasst und die Ursache ist daher nicht abschließend belegt. Zwei
Schnellprüfungen per Kommandozeile nutzten nach dem Spieltest denselben
Cache und dauerten jeweils 3,78 Sekunden.
[Cache timing / Zeit der Cache-Aktualisierung](../run/qa-mainline064-run20/evidence/windows-host-credits/verification-cache-observation.json) ·
[NTFS timestamp probe / NTFS-Zeitstempeltest](../run/qa-mainline064-run20/evidence/windows-host-credits/windows-hardlink-cache-stamps.json) ·
[Windows quick checks / Windows-Schnellprüfungen](../run/qa-mainline064-run20/evidence/windows-quick-check.json)

Candidate 20 passed local two-player checks on Beyond Rostov `kuban2`
and Operation Market Garden `son`. The installed Linux/Wine host started
each mission directly. From guest launch to both games being ready in
the mission took 29.03 and 17.27 seconds, respectively. Both pairs exited
normally and the fixture was removed.
Objectives, mission completion, and the transitions between missions are
outside this check. /

Kandidat 20 bestand lokale Zweiertests auf Beyond Rostov `kuban2` und
Operation Market Garden `son`. Der installierte Linux/Wine-Host startete
beide Missionen direkt. Vom Start des Gasts bis zur geladenen Mission auf
beiden Seiten vergingen 29,03 beziehungsweise 17,27 Sekunden. Beide
Spielpaare beendeten regulär, und die Testumgebung
wurde entfernt. Missionsziele, Missionsabschluss und Übergänge zwischen
den Missionen stehen zur weiteren Prüfung aus.
[Later campaign missions / Spätere Kampagnenmissionen](../run/qa-mainline064-run20/evidence/later-campaign-maps/result.json)

The local Pages build produced both home pages and all six guide pages.
All 258 local links, anchors and asset references resolved. The two Linux
guides each referenced the corresponding localized Anker changed-files image.
This check inspected generated HTML and did not validate screenshot age,
browser interactions or deployment. /

Der lokale Pages-Build erzeugte beide Startseiten und alle sechs Seiten
der Anleitung. Alle 258 lokalen Links, Anker und Dateiverweise waren
auflösbar. Beide Linux-Anleitungen referenzierten das Bild der Anker-Dateiwarnung
in der jeweiligen Sprache. Geprüft wurde das erzeugte HTML. Aktualität der
Bilder, Browser-Interaktionen und Veröffentlichung bleiben separat offen.
[Pages build link check / Linkprüfung des Pages-Builds](../run/qa-mainline064-run20/evidence/project-site-link-audit.json)

The Windows lifecycle verified all four package profiles and the matching
setup EXE digest. Uninstall preserved 36 original-file hashes and two
personal-file hashes, restored the fixture's original shortcut, and removed
the managed shortcuts and scratch fixture. The uninstall preview left the
installation receipt, launcher executable, and Start menu shortcut unchanged. /

Der Windows-Installationszyklus bestätigte alle vier Paketprofile und die
Prüfsumme der Setup-EXE. Die Deinstallation erhielt 36 Originaldateien und
zwei persönliche Testdateien laut Prüfsummen, stellte die ursprüngliche
Verknüpfung wieder her und entfernte die verwalteten Verknüpfungen und den
temporären Testordner. Die Deinstallationsvorschau ließ das
Installationsprotokoll, die Launcher-EXE und die Startmenü-Verknüpfung
unverändert.
[Windows lifecycle / Windows-Installationszyklus](../run/qa-mainline064-run20/evidence/windows-installed-lifecycle.json)

The candidate 20 package inventories and verified locks confirm all 21
files from the candidate 18 distribution review in both packages, with
unchanged digests and a total of 1,310,892,436 uncompressed bytes per
platform. Both inventories exclude the complete base archives listed in
`content/base-packages.json`. The seven overlays previously regenerated
from an existing game installation also match both candidate 20 locks.
Redistribution status for the 21 selected files remains open. /

Die Paketdateilisten und geprüften Prüfsummen von Kandidat 20 bestätigen
alle 21 Dateien aus der Weitergabeprüfung von Kandidat 18 in beiden
Paketen. Die Prüfsummen sind unverändert. Pro Plattform sind das
unkomprimiert 1.310.892.436 Bytes. Die vollständigen Grundspielarchive
aus `content/base-packages.json` fehlen in beiden Paketen. Die sieben
zuvor aus einer vorhandenen Spielinstallation erzeugten Overlays stimmen
ebenfalls mit den Prüfsummen beider Pakete überein. Die Rechte zur
Weitergabe der 21 ausgewählten Dateien bleiben offen.
[Distribution input inventory / Inventar der Dateien zur Weitergabeprüfung](../run/qa-mainline064-run20/evidence/selected-distribution-inputs.json)

A read-only comparison found eight matching inputs in a separate CoD1
folder, including four original executables or engine modules and four
English language archives. The existing CoDCoop game folder matched all
21 selected inputs. Neither CoD1 nor UO had an installed app manifest in
the three Steam libraries checked on the Linux host. The comparison
provides a local fixture for import tests. Fresh retail or Steam input
and a first-time guided import still need verification. /

Ein rein lesender Vergleich fand in einem separaten CoD1-Ordner acht
passende Eingabedateien, darunter vier Spiel- oder Engine-Binärdateien und
vier englische Spracharchive. Im vorhandenen CoDCoop-Spielordner passten
alle 21 ausgewählten Dateien. In den drei geprüften Steam-Bibliotheken
des Linux-Hosts lag für CoD1 und UO kein Installationsmanifest vor. Der
Vergleich liefert lokale Eingabedaten für Importtests. Frische Retail-
oder Steam-Eingaben und der geführte Erstimport sind weiterhin zu prüfen.
[Read-only local input comparison / Lesender Vergleich lokaler Eingaben](../run/qa-mainline064-run20/evidence/local-import-inputs.json)

The candidate 20 filename audit found four Python bytecode cache files in
the Linux AppImage notice directories and no matching files in the Windows
ZIP. The shared notice collector now skips Python caches. Its isolated test
retained the license documents and excluded the test cache entries. The
collector is part of launcher provenance, so rebuild both launchers and
recheck the package inventories on the new source graph. Candidate 20 is
unchanged. The audit did not inspect file contents for credentials. /

Die Dateinamensprüfung von Kandidat 20 fand im Linux-AppImage vier Python-
Cache-Dateien in den Lizenzordnern. In der Windows-ZIP gab es keine Treffer.
Die gemeinsame Lizenzsammlung filtert Python-Caches jetzt aus. Im isolierten
Test blieben die Lizenztexte erhalten. Da der Sammler zum Quellnachweis der
Launcher gehört, beide Launcher neu bauen und die Paketdateilisten für den
neuen Quellstand prüfen. Kandidat 20 ist unverändert. Die Prüfung suchte
anhand der Dateinamen. Datei-Inhalte wurden dabei nicht auf Zugangsdaten geprüft.
[Filename audit / Dateinamensprüfung](../run/qa-mainline064-run20/evidence/outer-package-filename-hygiene.json) ·
[Notice collector source test / Quelltest der Lizenzsammlung](../run/qa-mainline064-run20/evidence/notice-filter-source-check.json)

The candidate 21 build-input snapshot contains 276 source files. Only
`tools/build-launcher.py` differs from candidate 20. Its staging reused
verified unchanged assets via hardlinks. The package check verifies the
new archive inventories and tests for Python caches in the notice directories. /

Für Kandidat 21 sind 276 Quelldateien als Build-Eingaben erfasst. Gegenüber
Kandidat 20 unterscheidet sich nur `tools/build-launcher.py`. Die
Paketvorbereitung verwendete geprüfte unveränderte Dateien per Hardlink.
Die Paketprüfung gleicht die neuen Archivdateilisten ab und sucht in den
Lizenzordnern nach Python-Caches.
[Build-input delta / Geänderte Build-Eingaben](../run/qa-mainline064-run21/evidence/source-delta.json)

Candidate 21's Linux and Windows launchers were built and their executable
capabilities matched the same captured source graph. Both staged suites
passed validation. Their 136 locked non-launcher files per platform match
candidate 20. The Linux launcher removed its two notice cache entries,
and both suites changed three launcher files. Both archive inventories
and the SHA-256 checks passed. The Linux setup executable still matches
the earlier scaling test, and the final notice directories contain no
Python cache files. The Linux lifecycle and the Windows 20→21 repair
run sequentially. /

Die Linux- und Windows-Launcher für Kandidat 21 sind gebaut. Beide meldeten
die erwarteten Funktionen für denselben erfassten Quellstand. Die beiden
vorbereiteten Paketinhalte bestanden die Prüfung. Je 136 erfasste Dateien
außerhalb des Launchers stimmen mit Kandidat 20 überein. Beim Linux-Launcher
entfallen zwei Cache-Dateien aus dem Lizenzordner. In beiden Paketen änderten
sich jeweils drei Launcher-Dateien. Beide Archivdateilisten und die
SHA-256-Prüfsummen bestanden die Prüfung. Die Linux-Setup-Datei ist
bytegleich mit der bereits auf Skalierung geprüften Datei. In den
Lizenzordnern der Archive fehlen die Python-Cache-Dateien. Der
Linux-Installationszyklus und die Windows-Reparatur von Kandidat 20 auf 21
laufen nacheinander.
[Staging verification / Prüfung der Paketvorbereitung](../run/qa-mainline064-run21/evidence/stage-verification.json) ·
[Suite lock comparison / Vergleich der Paketdateilisten](../run/qa-mainline064-run21/evidence/stage-lock-delta.json) ·
[Integrated packages / Integrierte Pakete](../run/qa-mainline064-run21/evidence/integrated-package-result.json) ·
[SHA-256 checksums / SHA-256-Prüfsummen](../run/qa-mainline064-run21/installers/SHA256SUMS)

In the final archives, the Linux setup and launcher Python notice folders
each removed two cache files and retained 14 byte-identical files. The
Windows ZIP's corresponding launcher notice folder retained all 21 files
byte-identically. /

In den fertigen Archiven entfallen in den Python-Lizenzordnern von
Linux-Setup und Linux-Launcher jeweils zwei Cache-Dateien. Jeweils 14
Dateien blieben bytegleich erhalten. Im entsprechenden Launcher-Ordner
der Windows-ZIP blieben alle 21 Dateien bytegleich.
[Archived Python notices / Python-Lizenzordner in den Archiven](../run/qa-mainline064-run21/evidence/archived-notice-delta.json)

Candidate 21 passed Linux installation, repair, uninstall preview and
uninstall with the backend from the verified AppImage. The test checked
four launcher profiles and 551 managed paths after uninstall. It preserved
45 original and two personal test files, removed the application entry and
icon, and removed its temporary fixture. Windows repair has staged the
verified three-file launcher delta. The existing Linux install is queued
for a package upgrade after native Windows repair and source regression.
The installed candidate 21 launchers will then repeat late join in both
host directions over the local QEMU paths. /

Kandidat 21 bestand unter Linux Neuinstallation, Reparatur, Vorschau und
Deinstallation mit dem Backend aus dem geprüften AppImage. Der Test prüfte
vier Launcher-Profile und 551 verwaltete Pfade nach der Deinstallation.
45 Originaldateien und zwei persönliche Testdateien blieben erhalten.
Anwendungsmenü-Eintrag, Icon und temporärer Testordner wurden entfernt.
Für die Windows-Reparatur sind die drei geänderten Launcher-Dateien bereits
geprüft und bereitgestellt. Nach der Windows-Reparatur und der Quelltestsuite
folgt das Upgrade der bestehenden Linux-Testinstallation. Anschließend
prüfen die installierten Launcher von Kandidat 21 den nachträglichen
Beitritt in beiden Host-Rollen über die lokalen QEMU-Verbindungen.
[Linux lifecycle / Linux-Installationszyklus](../run/qa-mainline064-run21/evidence/linux-installed-lifecycle.json)

The candidate 20→21 Windows repair completed in Windows 11 QEMU. The
installed launcher reported the candidate 21 source graph and verified all
four profiles. Nine configuration and save file digests were retained.
Both managed shortcuts point to the installed launcher, with one CoDCoop
entry in the inspected Start menu directories. Installed runtime digests
and the suite lock match the staged candidate 21. /

Die Windows-Reparatur von Kandidat 20 auf 21 bestand in Windows 11 QEMU.
Der installierte Launcher meldete den Quellstand von Kandidat 21 und
prüfte alle vier Profile. Neun Konfigurations- und Spielstandsdateien
behielten ihre Prüfsummen. Beide verwalteten Verknüpfungen zeigen auf den
installierten Launcher. In den geprüften Startmenü-Ordnern gibt es einen
CoDCoop-Eintrag. Die installierten Laufzeitprüfsummen und die Paketdateiliste
stimmen mit Kandidat 21 überein.
[Windows repair / Windows-Reparatur](../run/qa-mainline064-run21/evidence/windows-update-result.json) ·
[Installed runtime / Installierte Laufzeit](../run/qa-mainline064-run21/evidence/windows-runtime-digests.json) ·
[Shortcuts / Verknüpfungen](../run/qa-mainline064-run21/evidence/windows-package-retry-shortcuts.json)

The existing Linux QA installation also upgraded to candidate 21. All 13
captured configuration and save digests were preserved and the isolated
XDG application entry targets the installed launcher. The Linux and Windows
installations have identical verified fingerprints for all four profiles. /

Die bestehende Linux-Testinstallation wurde ebenfalls auf Kandidat 21
aktualisiert. Alle 13 erfassten Konfigurations- und Spielstandsdateien
behielten ihre Prüfsummen. Der isolierte XDG-Anwendungsmenü-Eintrag
startet den installierten Launcher. Linux und Windows melden dieselben
geprüften Prüfsummen für alle vier Profile.
[Linux update / Linux-Aktualisierung](../run/qa-mainline064-run21/evidence/linux-update-result.json) ·
[Linux application entry / Linux-Anwendungsmenü-Eintrag](../run/qa-mainline064-run21/evidence/linux-shortcuts.json)

Candidate 21 repeated the Windows-host late join successfully. The
Linux/Wine guest started in SP Improved and then joined United Fronts
`grave` through the local QEMU UDP forward. The host kept its game
process. With Linux hosting, the Windows guest continued from SP Improved into the
same host process in United Fronts `kuban1`, via QEMU user-mode NAT.
Both tests passed and removed their local temporary fixtures. The bilingual
release notes and changelog now describe uninstall, the preliminary check
and the launcher version. The direct
setup guide links target files still local to this checkout and need
checking after the release documentation is published. /

Der nachträgliche Beitritt zum Windows-Host bestand mit Kandidat 21. Der
Linux/Wine-Gast startete in SP Improved und trat anschließend United
Fronts `grave` über die lokale QEMU-UDP-Portweiterleitung bei. Der Host
behielt seinen Spielprozess. Beim Rollentausch wechselte der Windows-Gast aus SP
Improved in den unveränderten Linux-Hostprozess auf United Fronts `kuban1`.
Der Beitritt lief über QEMU-NAT. Beide Läufe bestanden und räumten ihre
lokalen Testordner auf. Die zweisprachigen Versionshinweise und
das Änderungsprotokoll erklären jetzt Deinstallation, Vorprüfung und
Launcher-Version. Die direkten Installationslinks zielen auf Dateien,
die noch lokal im Checkout liegen. Nach der Veröffentlichung der
Release-Dokumentation müssen die Links geprüft werden.
[Windows-host late join / Nachträglicher Beitritt zum Windows-Host](../run/qa-mainline064-run21/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Linux-host late join / Nachträglicher Beitritt zum Linux-Host](../run/qa-mainline064-run21/evidence/late-join-mixed/mixed-package-late-join.json) ·
[Release notes draft / Entwurf der Versionshinweise](release-0.6.4.md)

Both installed candidate 21 launchers passed the window geometry checks.
Linux used Xvfb at 1366×768, 3840×2160 and 5120×1440. Windows used a
1280×752 QEMU desktop work area. German and English captures cover Qt
scale factors 1 and 2. The reviewed German 200% captures on both platforms
show version 0.6.4, build `b1c507ac`, and the pinned start and check buttons.
Physical monitor and game-renderer checks are separate. /

Beide installierten Launcher von Kandidat 21 bestanden die Prüfung der
Fenstergröße. Linux nutzte Xvfb mit 1366×768, 3840×2160 und 5120×1440.
Windows lief in QEMU bei 1280×752 verfügbarer Desktopfläche. Die deutschen
und englischen Aufnahmen decken die Qt-Skalierungen 100 und 200 Prozent ab.
In beiden geprüften deutschen 200-Prozent-Aufnahmen sind Version 0.6.4,
Build `b1c507ac` sowie Start- und Prüfknopf sichtbar. Tests auf echter
Monitorhardware und Prüfungen der Spielgrafik werden separat erfasst.
[Linux launcher scaling / Linux-Launcher-Skalierung](../run/qa-mainline064-run21/evidence/linux-launcher-scaling/result.json) ·
[Windows launcher scaling / Windows-Launcher-Skalierung](../run/qa-mainline064-run21/evidence/windows-launcher-scaling/result.json)

The artifact text scan checked 167 Windows and 256 Linux text files.
It found no matches for the tested private-key headers, token patterns or
local checkout paths. This scope excludes binary files and nested archives. /

Die Textprüfung der Artefakte erfasste 167 Windows- und 256 Linux-Dateien.
Die geprüften Muster für private Schlüssel, Tokens und lokale Checkout-Pfade
hatten keine Treffer. Binärdateien und verschachtelte Archive lagen
außerhalb dieser Prüfung.
[Text audit / Textprüfung](../run/qa-mainline064-run21/evidence/outer-text-content-audit.json)

Candidate 21 passed two native checkpoint save and load cycles on UO
Training with two installed Linux/Wine instances over local UDP. Both
loads restored an earlier server time. The original guest process kept its
slot, received snapshots, and moved on input after each load. Both games
exited cleanly and the temporary fixture was removed. /

Kandidat 21 bestand zwei Speicher- und Ladezyklen auf UO Training mit zwei
installierten Linux/Wine-Instanzen über lokales UDP. Beide Ladevorgänge
stellten die frühere Serverzeit wieder her. Der Gast blieb im selben Prozess
und Spielerslot, empfing Spielzustände und konnte sich nach beiden
Ladevorgängen bewegen. Beide Spiele endeten regulär und der Testordner
wurde entfernt.
[Native checkpoint cycles / Native Speicher- und Ladezyklen](../run/qa-mainline064-run21/evidence/native-checkpoint/result.json)

The first lobby run reached a two-player roster. The test driver rejected
the guest command-line path before simulating a disconnect and closed both
games cleanly. The retry verified the owned game and Wine prefix before
terminating the supervised guest process. The host lobby count changed
from two to one and back to two after the guest restarted. The recovered
pair started UO Training and the guest received game snapshots. Both
remaining game processes exited normally and the fixture was removed.
Both candidate 21 outer archives reproduced byte-identically from the
existing staged Windows suite and Linux AppDir. The repeat outputs were
removed after checking their hashes. This run reused the built executables. /

Im ersten Lobbylauf wurden zwei Spieler angezeigt. Der Testtreiber
verwarf den Kommandozeilenpfad des Gasts vor dem simulierten Abbruch und
beendete beide Spiele regulär. Der Wiederholungslauf prüfte den eigenen
Spielordner und das Wine-Präfix und beendete den überwachten Gastprozess.
Der Host zeigte zunächst zwei, dann einen und nach dem Neustart des Gasts
wieder zwei Spieler an. Beide starteten anschließend UO Training und der
Gast empfing Spielzustände. Die beiden verbleibenden Prozesse endeten
regulär und der Testordner wurde entfernt. Aus der vorhandenen Windows-Suite
und dem Linux-AppDir entstanden bei der Neuverpackung bytegleiche Archive.
Die Wiederholungsarchive wurden nach dem Prüfsummenvergleich entfernt.
Der Lauf verwendete die vorhandenen Programmdateien.
[Initial lobby test / Erster Lobbylauf](../run/qa-mainline064-run21/evidence/native-lobby-reconnect/result.json) ·
[Lobby recovery / Wiederbeitritt zur Lobby](../run/qa-mainline064-run21/evidence/native-lobby-reconnect-run2/result.json) ·
[Repeat packaging / Wiederholung der Paketierung](../run/qa-mainline064-run21/evidence/outer-repack-result.json)

The 21 previously reviewed third-party inputs match both candidate 21 locks.
The filename check found no license or similar named text documents inside
the two campaign archives and two visual patch archives. A phrase scan of
the three loose mod text files found no redistribution indicators. The
current SP Improved download page offers an archive named 1.5.6. Import
planning must still verify its inner file against the pinned 1.5 input.
The review has not established redistribution permission. /

Die 21 zuvor geprüften Fremddateien stimmen mit beiden Prüflisten von
Kandidat 21 überein. In den zwei Kampagnen- und zwei Grafikpatch-Archiven
fand die Dateinamensuche keine entsprechend benannten Lizenz- oder
Hinweistexte. Die Stichwortsuche in den drei losen Mod-Textdateien fand
keinen Weitergabehinweis. Die aktuelle Downloadseite von SP Improved
bietet ein als 1.5.6 benanntes Archiv an. Für den Import muss dessen
enthaltene Datei noch mit dem festgelegten 1.5-Stand abgeglichen werden.
Ein Nachweis zur Weitergabe steht weiterhin aus.
[Notice check / Prüfung der Hinweise](../run/qa-mainline064-run21/evidence/distribution-notice-check.json) ·
[SP Improved download](https://www.moddb.com/mods/singleplayer-improved/downloads/singleplayer-improved-15) ·
[United Fronts download](https://www.moddb.com/mods/call-of-duty-united-fronts/downloads/united-fronts-11)

The three legacy fallback assets are still listed on GitHub under v0.5.4.
GitHub's recorded SHA-256 values match the exact candidate 21 Linux and
Windows installer pins. Redistribution evidence remains open. /

Die drei Ausweicharchive stehen weiterhin unter v0.5.4 auf GitHub. Ihre
dort angegebenen SHA-256-Prüfsummen entsprechen den in Kandidat 21 für
Linux und Windows hinterlegten Werten. Der Nachweis zur Weitergabe steht
weiterhin aus.
[Fallback metadata comparison / Vergleich der Ausweicharchive](../run/qa-mainline064-run21/evidence/legacy-fallback-metadata.json) ·
[GitHub v0.5.4 assets](https://github.com/benjarogit/CoDCoop/releases/expanded_assets/v0.5.4)

The exact candidate 21 AppImage backend completed an isolated fresh English
installation from its bundled suite into a folder with ten verified
original CoD1 archives and the CoD1 executable. With an empty cache, it
downloaded the 1,036,938,510-byte UO base archive from GitHub and verified
its pinned SHA-256. All four installed
profiles passed verification, the ten original archive hashes were
preserved, and setup created the isolated application menu entry. The
temporary installation and cache were removed. German language and
separate campaign-extras downloads have their own test cases. /

Das Backend aus dem geprüften AppImage von Kandidat 21 schloss eine
isolierte englische Erstinstallation ab. Das Setup verwendete die mitgelieferte
Suite und einen Zielordner mit zehn geprüften CoD1-Originalarchiven und der
CoD1-EXE. Der Download-Cache war leer. Es lud das UO-Basisarchiv mit
1.036.938.510 Byte von GitHub und prüfte dessen hinterlegte SHA-256-Summe.
Alle vier installierten Profile bestanden die Prüfung. Die Prüfsummen der
zehn Originalarchive blieben gleich und das Setup erstellte den Eintrag im
isolierten Anwendungsmenü. Testinstallation und Cache wurden entfernt.
Das deutsche Sprachpaket und der separate Download der Kampagnenextras
sind eigene Testfälle.
[Online setup result / Ergebnis des Online-Setups](../run/qa-mainline064-run21/evidence/linux-online-base/result.json) ·
[Setup trace / Setup-Protokoll](../run/qa-mainline064-run21/evidence/linux-online-base/setup.log)

A separate candidate 21 Linux backend run selected German, started with
verified CoD1 and UO base files and downloaded the 657,419,767-byte language
archive from GitHub into an empty cache. The downloaded SHA-256 matched the
installer pin and the setup log recorded installation of eleven language
archives. Setup wrote the German language marker, verified all four
profiles, preserved the hashes of nineteen original base archives and
created the isolated application menu entry. The temporary installation
and cache were removed. See the separate native menu test below. Windows
online setup still needs its own evidence. /

Ein separater Lauf des Linux-Backends aus Kandidat 21 wählte Deutsch und
startete mit geprüften CoD1- und UO-Basisdateien. Das Setup lud das
Spracharchiv mit 657.419.767 Byte von GitHub in einen leeren Cache. Die
SHA-256-Prüfsumme entsprach dem hinterlegten Wert und das Setup-Protokoll
belegt die Installation von elf Spracharchiven. Das Setup schrieb die
Kennzeichnung für Deutsch, prüfte alle vier Profile, erhielt die
Prüfsummen der neunzehn Originalarchive und erstellte den Eintrag im
isolierten Anwendungsmenü. Testinstallation und Cache wurden entfernt.
Die separate Prüfung des Spielmenüs steht unten. Für das Online-Setup
unter Windows fehlt der Nachweis weiterhin.
[German setup result / Ergebnis des deutschen Setups](../run/qa-mainline064-run21/evidence/linux-online-german/result.json) ·
[German setup trace / Protokoll des deutschen Setups](../run/qa-mainline064-run21/evidence/linux-online-german/setup.log)

Following another fresh German installation with candidate 21, its
installed launcher started United Offensive on Linux/Wine. A separately
captured and visually reviewed frame shows the native main menu in German,
including Neues Spiel, Spiel laden, Mehrspieler, Optionen and Ende. The
first observer captured the console by matching a substring of the window
title. The second observer timed out because it expected a 1280×720 game
window on the 1280×720 display and Wine reported 1280×700. The independent
capture shows the actual game menu, the supervisor recorded a clean game
exit, and both fixtures were removed. Co-op submenu text, voice audio and
the other campaigns are outside this check. /

Nach einer weiteren deutschen Erstinstallation mit Kandidat 21 startete
der installierte Launcher United Offensive unter Linux/Wine. Eine separat
erstellte und visuell geprüfte Aufnahme zeigt das native Hauptmenü auf
Deutsch, darunter Neues Spiel, Spiel laden, Mehrspieler, Optionen und Ende.
Das erste Prüfskript erfasste wegen eines Teiltreffers im Fenstertitel
die Konsole. Das zweite lief in einen Timeout, weil es auf dem
1280×720-Display ein Spielfenster mit 1280×720 erwartete und Wine
1280×700 meldete. Die separate Aufnahme zeigt das tatsächliche Spielmenü,
der Supervisor protokollierte das reguläre Spielende und beide
Testumgebungen wurden entfernt. Koop-Untermenü, Sprachausgabe und die
übrigen Kampagnen sind eigene Prüfpunkte.
[Visual result / Sichtbefund](../run/qa-mainline064-run21/evidence/linux-german-game-run2/visual-assessment.json) ·
[Main menu / Hauptmenü](../run/qa-mainline064-run21/evidence/linux-german-game-run2/live-display.png)

**Co-op menu localization after candidate 21.** The submenu title, host,
host address, join, back, friendly fire and disconnect controls now resolve
their labels from the existing owned English and German language packs.
Both language packs have updated SHA-256 and size pins. Payload staging
rejects CoD1 and UO menu overlays built before these labels. The 466-case
source regression suite passed 419 cases and skipped 47. Candidate 21's
packages predate this change. See the separate status localization below. /

**Übersetzung des Koop-Menüs nach Kandidat 21.** Titel, Hosten,
Host-Adresse, Beitreten, Zurück, Eigenbeschuss und Verbindung trennen
beziehen ihre Texte jetzt aus den vorhandenen CoDCoop-Sprachpaketen für
Deutsch und Englisch. Beide Sprachpakete haben aktualisierte SHA-256- und
Größenwerte. Der Paketbau weist ältere CoD1- und UO-Menüarchive ohne diese
Beschriftungen zurück. Die Quelltestsuite umfasste 466 Fälle. 419
bestanden und 47 wurden übersprungen. Die Pakete von Kandidat 21 wurden
vor dieser Änderung erstellt. Die dynamischen Verbindungsmeldungen
stehen im folgenden Abschnitt.
[Source regression / Quelltests](../run/qa-mainline064-run21/evidence/native-coop-menu-locale-source-regression.log)

The locally rebuilt UO menu was opened by clicking the Co-op entry on
Linux/Wine. The two captures show the seven new labels in German and
English, using candidate 21 runtime binaries and locally rebuilt menu and
language assets. The four profile fingerprints match across the language
selection, both game processes exited with code 0 and the temporary fixture
was removed. The fixture retained the base English game resources. German
voice, native Yes/No labels, dynamic status, other campaigns and the
repackaged Windows and Linux builds still need their own tests. /

Das lokal neu gebaute UO-Menü wurde unter Linux/Wine über den Eintrag
Co-op geöffnet. Beide Aufnahmen zeigen die sieben neuen Beschriftungen auf
Deutsch und Englisch. Der Test nutzte die Laufzeit von Kandidat 21 und
lokal neu gebaute Menü- und Spracharchive. Alle vier Profilprüfsummen
stimmen zwischen beiden Sprachen überein, beide Spielprozesse endeten
mit Code 0 und die Testumgebung wurde entfernt. Die englischen
Basis-Spieldateien blieben in der Testumgebung aktiv. Deutsche
Sprachausgabe, native Ja/Nein-Werte, dynamische Statusmeldungen,
weitere Kampagnen und die neu gebauten Windows- und Linux-Pakete
benötigen eigene Tests.
[Menu test / Menütest](../run/qa-mainline064-run21/evidence/native-coop-menu-locale-run2/result.json) ·
[Deutsch](../run/qa-mainline064-run21/evidence/native-coop-menu-locale-run2/de-coop.png) ·
[English](../run/qa-mainline064-run21/evidence/native-coop-menu-locale-run2/en-coop.png)

**Localized connection feedback after candidate 21.** The shared CoD1/UO
core selects dynamic host, address, Steam, lobby and reconnect messages
from the game language set by the installer. Local messages follow the
selected language of that process. Wire messages and remote error payloads
retain their existing format. A rebuilt core tested with local menu and
locale assets in United Offensive on Linux/Wine displayed German and
English hosting and UDP waiting messages. The game logs also verified the public IPv4 lookup
label, the prompt for a missing address and the invalid Steam-ID message
in both languages. Profile fingerprints matched across the two language
selections. The processes exited normally and the fixture was removed.
This run used a local address without a listening host to observe the wait.
Live Steam and lobby status transitions, campaign-switch feedback, actual
public IPv4 lookup and the final packages still need tests. The open popup
and the main menu both show the same waiting message. Suppress the duplicate
on the main menu while the popup is open. See the checked fix below. /

**Übersetzte Verbindungsmeldungen nach Kandidat 21.** Der gemeinsame
CoD1-/UO-Kern richtet dynamische Host-, Adress-, Steam-, Lobby- und
Wiederverbindungsmeldungen nach der im Setup gewählten Spielsprache
aus. Lokale Meldungen folgen der Sprache des jeweiligen Spielprozesses.
Netzwerkformat und empfangene Fehlermeldungen behalten ihr bisheriges
Format. Der lokal neu gebaute Kern zeigte unter Linux/Wine zusammen mit
den neuen Menü- und Sprachdateien in United Offensive die Host- und
UDP-Wartehinweise auf Deutsch und Englisch. Die Spielprotokolle bestätigen in beiden Sprachen
außerdem die IPv4-Schaltfläche, den Hinweis zur fehlenden Adresse und
die Meldung für eine ungültige Steam-ID. Die Profilprüfsummen blieben
beim Sprachwechsel gleich. Beide Spielprozesse endeten regulär und die
Testumgebung wurde entfernt. Für den Wartehinweis startete der Test
einen UDP-Beitrittsversuch über Loopback ohne lauschenden Host. Echte Steam-
und Lobby-Wechsel, Meldungen zum Kampagnenwechsel, der tatsächliche
Abruf der öffentlichen IPv4 und die finalen Pakete brauchen eigene
Tests. Im offenen Koop-Fenster und im Hauptmenü erscheint derselbe
Wartehinweis. Beim geöffneten Koop-Fenster die doppelte Meldung im
Hauptmenü ausblenden. Der geprüfte Fix steht unten.
[Runtime evidence / Laufzeitnachweis](../run/qa-mainline064-run21/evidence/native-coop-status-locale-run1/result.json) ·
[German waiting message / Deutscher Wartehinweis](../run/qa-mainline064-run21/evidence/native-coop-status-locale-run1/de-waiting.png) ·
[Source regression / Quelltests](../run/qa-mainline064-run21/evidence/native-coop-status-locale-run1/source-regression.log)

**Connection status visibility after candidate 21.** The main-menu
connection hint is hidden while the Co-op popup displays the same status.
United Offensive confirmed the popup copy and restored main-menu copy in
German after Escape and in English after clicking Back, using the rebuilt
source menu and core on Linux/Wine. The native popup flag changed from 1
to 0, both game processes exited normally and the fixtures were removed.
The first observers expected different console formatting or used an
inaccurate screen crop. One mouse probe also landed above Back. The final
result combines the German result from run 3 and the English result from
run 4. The source suite
passed 420 tests and skipped 47. Candidate 22 source intake captured 276
files, with six package input changes compared to candidate 21. Both
launcher builds completed and the updated menu overlays and locale banks
were rebuilt. Packaging and native Windows verification are pending. /

**Anzeige des Verbindungsstatus nach Kandidat 21.** Der Hinweis im
Hauptmenü ist ausgeblendet, während das Koop-Fenster dieselbe Meldung
anzeigt. United Offensive unter Linux/Wine bestätigte die Meldung im
Koop-Fenster und ihre Rückkehr ins Hauptmenü auf Deutsch nach Escape und
auf Englisch nach Klick auf Back. Der Test nutzte das neu gebaute Menü
und den neu gebauten Kern. Die native Menüvariable wechselte von 1 auf 0.
Beide Spielprozesse endeten regulär und die Testumgebungen wurden
entfernt. Frühe Prüfläufe erwarteten ein anderes Konsolenformat oder
nutzten einen ungenauen Bildausschnitt. Bei einem Versuch lag der
Mauszeiger oberhalb von Back. Der Nachweis kombiniert den deutschen
Lauf 3 und den englischen Lauf 4. 420 Quelltests
bestanden, 47 wurden übersprungen. Für Kandidat 22 wurden 276 Quelldateien
mit sechs geänderten Paketeingaben gegenüber Kandidat 21 erfasst.
Beide Launcher-Builds sind abgeschlossen und die aktualisierten
Menüarchive und Sprachpakete sind neu gebaut. Paketbau und native
Windows-Abnahme stehen aus.
[Runtime result / Laufzeitnachweis](../run/qa-mainline064-run21/evidence/native-coop-popup-status-result.json) ·
[German popup / Deutsches Koop-Fenster](../run/qa-mainline064-run21/evidence/native-coop-popup-status-run3/de-waiting-popup.png) ·
[German status in main menu / Deutscher Status im Hauptmenü](../run/qa-mainline064-run21/evidence/native-coop-popup-status-run3/de-waiting-main.png) ·
[English popup / Englisches Koop-Fenster](../run/qa-mainline064-run21/evidence/native-coop-popup-status-run4/en-waiting-popup.png) ·
[English main menu / Englisches Hauptmenü](../run/qa-mainline064-run21/evidence/native-coop-popup-status-run4/en-waiting-main.png) ·
[Source regression / Quelltests](../run/qa-mainline064-run21/evidence/native-coop-popup-status-source-regression.log) ·
[Candidate 22 inputs / Quellen von Kandidat 22](../run/qa-mainline064-run22/evidence/source-delta.json) ·
[Candidate 22 menu assets / Menüdateien von Kandidat 22](../run/qa-mainline064-run22/evidence/content-delta.json)

**Candidate 22 package assembly.** The first two core rebuilds selected
a different default PE image base because their output path differed from
the tested build. Both runs failed the digest check. The third
rebuild used the tested image base explicitly and matched the core DLL
used in the German and English menu tests byte for byte. Both staged
suites passed inventory validation. Eleven files changed from candidate 21
outside the runtime lock and platform launcher files. The Windows stage
contains 395 files and the Linux stage 554. The Windows setup executable
built successfully. Archive packaging and installed end-to-end tests
are tracked separately. /

**Paketbau für Kandidat 22.** Beim ersten und zweiten Neuaufbau erhielt
die Core-DLL wegen des anderen Ausgabepfads eine andere standardmäßige
PE-Ladeadresse. Beide Läufe scheiterten an der Prüfsummenprüfung. Der
dritte Build verwendete die Ladeadresse des geprüften Binaries und
entsprach der Core-DLL aus den deutschen und englischen Menütests
bytegenau. Beide vorbereiteten Paketinhalte bestanden die
Dateiprüfung. Außerhalb der Laufzeit-Prüfdatei und der
plattformspezifischen Launcher-Dateien änderten sich gegenüber
Kandidat 21 elf Dateien. Der Windows-Paketinhalt umfasst 395 Dateien,
der Linux-Paketinhalt 554. Das Windows-Setup wurde gebaut. Archivbau
und Tests nach der Installation werden separat nachgewiesen.
[Exact core rebuild / Bytegenauer Core-Build](../run/qa-mainline064-run22/evidence/runtime-core-rebuild.json) ·
[Verified suite contents / Geprüfte Paketinhalte](../run/qa-mainline064-run22/evidence/stage-verification.json) ·
[Windows setup build / Windows-Setup-Build](../run/qa-mainline064-run22/evidence/windows-setup-build.log)

Candidate 22's Windows ZIP and Linux AppImage were built and passed full
bundled-suite inventory and archive digest verification. The two archives contain
the staged runtime locks, the byte-exact tested core, and the expected
localized menus. SHA256SUMS also covers the standalone Windows setup and
the unchanged matching YAP source archive. The CoDCoop-Setup executable
has a different digest from the earlier scaling test. Its ABI check passed on 389 ELF files with GLIBC 2.35 as the highest
requirement. Installed lifecycle, setup scaling, gameplay, and redistribution
acceptance are tracked below and separately from archive checks. /

Das Windows-ZIP und das Linux-AppImage von Kandidat 22 wurden gebaut.
Beide bestanden die Prüfung der vollständigen Dateilisten ihrer
gebündelten Suites und ihrer Archivprüfsummen. Sie enthalten die Laufzeit-Prüfdateien der vorbereiteten
Pakete, den bytegenau geprüften Kern und die lokalisierten Menüs.
SHA256SUMS umfasst auch das separate Windows-Setup und das unveränderte
YAP-Quellarchiv. Die Programmdatei des Linux-Setups hat eine andere Prüfsumme als im
früheren Skalierungstest. Ihre ABI-Prüfung umfasste 389 ELF-Dateien
und bestätigte GLIBC 2.35 als höchste Anforderung. Die
Installations-, Skalierungs- und Spieltests sowie die Weitergabe
werden getrennt von der Archivprüfung bewertet.
[Archive verification / Archivprüfung](../run/qa-mainline064-run22/evidence/integrated-package-result.json) ·
[Checksums / Prüfsummen](../run/qa-mainline064-run22/installers/SHA256SUMS) ·
[Linux setup ABI / ABI des Linux-Setups](../run/qa-mainline064-run22/evidence/linux-setup-abi.json)

The exact candidate 22 Linux setup opening page also fit the three tested
private Xvfb screens. It was 720×580 at 100% on 1366×768 in English,
1440×1136 at 200% on 1920×1200 in German, and 1318×704 at 200% on
1366×768 in German. The bottom action row was visible in the compact
capture. The test did not interact with later steps or the desktop
compositor. The private settings directory was removed. /

Die Startseite des Linux-Setups von Kandidat 22 passte auf alle drei
geprüften privaten Xvfb-Bildschirme. Das Fenster maß 720×580 bei 100 %
auf 1366×768 auf Englisch, 1440×1136 bei 200 % auf 1920×1200 auf
Deutsch und 1318×704 bei 200 % auf 1366×768 auf Deutsch. In der
kompakten Aufnahme war die untere Schaltflächenreihe sichtbar. Der
Test bediente keine weiteren Schritte und erfasste keinen
Desktop-Compositor. Das temporäre Einstellungsverzeichnis wurde
entfernt.
[Exact setup scaling / Skalierung des exakten Setups](../run/qa-mainline064-run22/evidence/linux-setup-scaling/result.json) ·
[Compact German setup / Kompaktes deutsches Setup](../run/qa-mainline064-run22/evidence/linux-setup-scaling/1366x768-2-de.png)

The exact candidate 22 Linux AppImage backend passed a fresh install with
local inputs, repair, uninstall preview and uninstall. The launcher
verified all four profiles before removal. After uninstall, checks covered
551 managed paths, 45 original files and two personal fixture files.
The installer removed its menu entry and icon. The test game directory
was removed. The retained Linux fixture upgraded from 21 to 22 and
preserved all 13 recorded configuration and save digests. Its isolated
application menu contains one entry for the current launcher. /

Das Backend aus dem exakten Linux-AppImage von Kandidat 22 bestand
Erstinstallation mit lokalen Eingaben, Reparatur, Vorschau der
Deinstallation und Deinstallation. Der Launcher prüfte vor dem Entfernen
alle vier Profile. Nach der Deinstallation wurden 551 verwaltete Pfade,
45 Originaldateien und zwei persönliche Testdateien geprüft.
Der Installer entfernte seinen Menüeintrag und sein Symbol. Der
Testspielordner wurde entfernt. Beim Update der bestehenden
Linux-Testinstallation von Kandidat 21 auf 22 blieben alle 13 erfassten
Prüfsummen von Einstellungen und Spielständen gleich. Das isolierte
Anwendungsmenü enthält einen Eintrag für den aktuellen Launcher.
[Exact Linux lifecycle / Linux-Installationszyklus](../run/qa-mainline064-run22/evidence/linux-uninstall-package-result.json) ·
[Linux upgrade / Linux-Update](../run/qa-mainline064-run22/evidence/linux-update-result.json) ·
[Linux menu entry / Linux-Menüeintrag](../run/qa-mainline064-run22/evidence/linux-shortcuts.json)

The installed candidate 22 Linux launcher fit every tested private Xvfb
case at 100% or 200% in English and German, on 1366×768, 3840×2160 and
5120×1440. The compact German capture shows build 55e02476 and both
footer actions. The check covered launcher geometry and the initial view. /

Der installierte Linux-Launcher von Kandidat 22 passte in allen
geprüften privaten Xvfb-Konfigurationen bei 100 % oder 200 %, auf
Deutsch und Englisch und auf 1366×768, 3840×2160 und 5120×1440.
Die kompakte deutsche Aufnahme zeigt Build 55e02476 und beide
unteren Schaltflächen. Geprüft wurden Launcher-Fenstergröße und
Startansicht.
[Installed launcher scaling / Skalierung des installierten Launchers](../run/qa-mainline064-run22/evidence/linux-launcher-scaling/result.json) ·
[Compact view / Kompakte Ansicht](../run/qa-mainline064-run22/evidence/linux-launcher-scaling/1366x768-2-de.png)

The installed Windows launcher from the same source graph fit the
1280×752 QEMU desktop work area at Qt scale 1 in English (740×650)
and scale 2 in German (1232×688). The compact capture shows build
55e02476 and the main and verification actions. The test used the
application's Qt scale setting in the VM. /

Der installierte Windows-Launcher aus demselben Quellgraphen passte
in die 1280×752 große QEMU-Arbeitsfläche bei Qt-Skalierung 1 auf
Englisch (740×650) und 2 auf Deutsch (1232×688). Die kompakte Aufnahme
zeigt Build 55e02476 und die Schaltflächen zum Starten und Prüfen.
Der Test nutzte die Qt-Skalierung der Anwendung in der VM.
[Windows launcher scaling / Skalierung des Windows-Launchers](../run/qa-mainline064-run22/evidence/windows-launcher-scaling/result.json) ·
[German 200% / Deutsch bei 200 %](../run/qa-mainline064-run22/evidence/windows-launcher-scaling/de-2.png)

**Candidate 22 native Windows upgrade.** The Windows 11 QEMU setup from
the verified ZIP upgraded the candidate 21 QA installation. The staged
payload used 380 unchanged hardlinks and files extracted and hashed from
the new ZIP. Setup exited with code 0 and preserved all nine captured
configuration and save hashes. The game and Start menu shortcuts target
the installed candidate 22 launcher. The Start menu folders contain one
CoDCoop shortcut.
The core, loader, Steam library, suite checker and runtime lock matched
their exact package digests. The installed Windows and Linux launchers
report the same source graph and all four campaign fingerprints. This
was an upgrade with local inputs. A fresh Windows install and remote
download check on the exact candidate remain separate. /

**Natives Windows-Update auf Kandidat 22.** Das Setup aus dem geprüften
ZIP aktualisierte die Testinstallation von Kandidat 21 unter Windows 11
QEMU. Der vorbereitete Paketinhalt nutzte 380 unveränderte Hardlinks
und geprüfte Dateien direkt aus dem neuen ZIP. Das Setup endete mit
Code 0 und erhielt alle neun erfassten Prüfsummen von Einstellungen
und Spielständen. Die Verknüpfungen im Spielordner und Startmenü
zeigen auf den installierten Launcher von Kandidat 22. In den
Startmenüordnern wurde genau eine CoDCoop-Verknüpfung gefunden. Kern, Loader,
Steam-Bibliothek, Suite-Prüfer und Laufzeit-Prüfdatei stimmten mit den
Paketprüfsummen überein. Beide installierten Launcher melden denselben
Quellgraphen und dieselben vier Kampagnenprüfsummen. Geprüft wurde
ein Update mit lokalen Eingaben. Windows-Erstinstallation und
Online-Download mit diesem Kandidaten sind eigene Prüfpunkte.
[Windows update / Windows-Update](../run/qa-mainline064-run22/evidence/windows-update-result.json) ·
[Native installed runtime / Native Laufzeitdateien](../run/qa-mainline064-run22/evidence/windows-runtime-digests.json) ·
[Windows shortcuts / Windows-Verknüpfungen](../run/qa-mainline064-run22/evidence/windows-package-retry-shortcuts.json) ·
[Platform fingerprints / Plattformübergreifende Prüfsummen](../run/qa-mainline064-run22/evidence/windows-host-late-join/updated-install-coherence.json)

**Candidate 22 Linux online base install.** The exact candidate AppImage
ran its setup backend in a fresh temporary directory containing ten
verified original CoD1 data files and no UO installation. It downloaded
the 1,036,938,510-byte UO base ZIP from GitHub with an empty cache and
verified its published SHA-256. Setup exited with code 0, preserved all
ten original hashes and registered the launcher in the isolated
application menu. The installed launcher and runtime lock matched the
package. The suite checker passed all four campaign profiles, and the
test directory was removed. /

**Linux-Online-Erstinstallation mit Kandidat 22.** Das geprüfte AppImage
führte sein Setup in einem frischen Testordner mit zehn geprüften
originalen CoD1-Dateien aus. UO war dort noch nicht installiert. Bei
leerem Cache lud das Setup das 1.036.938.510 Byte große UO-Basispaket von
GitHub und prüfte dessen veröffentlichte SHA-256-Summe. Das Setup endete
mit Code 0, erhielt alle zehn ursprünglichen Prüfsummen und trug den
Launcher im isolierten Anwendungsmenü ein. Installierter Launcher und
Laufzeit-Prüfdatei stimmten mit dem Paket überein. Der Suite-Prüfer
bestätigte alle vier Kampagnenprofile. Der Testordner wurde entfernt.
[Linux online base result / Linux-Online-Erstinstallation](../run/qa-mainline064-run22/evidence/linux-online-base/result.json)

**Candidate 22 packaged Linux verification reuse.** The exact installed
launcher worker checked the isolated installation in 12.43 seconds with
an empty cache and reused the valid result in 0.38 seconds on the next
run. After a same-size edit to a managed weapon JSON, the quick check
rejected the change. The source fixture's file hash was preserved and
the temporary copy was removed. These timings are from a single Linux
worker test. The Qt button action is covered separately by its source
test. /

**Wiederverwendung der Installationsprüfung unter Linux mit Kandidat
22.** Der exakt installierte Launcher-Hilfsprozess prüfte die isolierte
Installation mit leerem Cache in 12,43 Sekunden. Beim nächsten Aufruf
nutzte er das gültige Ergebnis in 0,38 Sekunden erneut. Eine Änderung
an einer verwalteten Waffen-JSON bei gleicher Dateigröße erkannte und
meldete er. Die Prüfsumme der Quelldatei blieb erhalten. Die temporäre
Testkopie wurde entfernt. Die Zeiten stammen aus einem einzelnen
Linux-Test des Hilfsprozesses. Die Qt-Schaltfläche wird separat durch
ihren Quelltest geprüft.
[Packaged verification reuse / Wiederverwendung im paketierten Launcher](../run/qa-mainline064-run22/evidence/packaged-verification-cache/result.json)

**Candidate 22 Linux online German language pack.** A second fresh
installation used the same AppImage with verified CoD1 and UO data and
an empty language cache. It downloaded 657,419,767 bytes from GitHub,
matched the published German archive SHA-256 and installed the German
language marker. Setup exited with code 0, retained all 19 original
hashes and passed all four campaign profiles. The isolated application
menu entry was created and the test directory was removed. This test
covered installation and file verification. /

**Deutsches Online-Sprachpaket unter Linux mit Kandidat 22.** Eine zweite
Erstinstallation nutzte dasselbe AppImage mit geprüften CoD1- und
UO-Daten sowie leerem Sprachpaket-Cache. Das Setup lud 657.419.767 Byte
von GitHub, bestätigte die veröffentlichte SHA-256-Summe des deutschen
Archivs und setzte die Markierung für Deutsch. Es endete mit Code 0,
erhielt alle 19 ursprünglichen Prüfsummen und bestand die Prüfung aller
vier Kampagnenprofile. Der Launcher wurde im isolierten Anwendungsmenü
eingetragen und der Testordner entfernt. Geprüft wurden Installation
und Dateien.
[Linux German install result / Deutsche Linux-Installation](../run/qa-mainline064-run22/evidence/linux-online-german/result.json)

**Candidate 23 simulated home networks.** The development-workflow
probe on local commit `ff871d2f` passed both two-router UDP cases in
isolated Linux network namespaces. The direct case verified port
forwarding, host firewall behavior and source/destination translation.
The WireGuard case carried bidirectional game-port UDP through the
tunnel while its public game port remained blocked. These are
packet-only tests. Real Internet game joins and Tailscale remain open. /

**Simulierte Heimnetze für Kandidat 23.** Der Test aus dem
Entwicklungsworkflow zum lokalen Commit `ff871d2f` bestand beide
UDP-Fälle mit zwei Routern in isolierten Linux-Netzwerk-Namespaces.
Der direkte Fall prüfte Portweiterleitung, die Host-Firewall und die
Übersetzung von Quell- und Zieladressen. Der WireGuard-Fall transportierte
UDP auf dem Spielport in beide Richtungen durch den Tunnel. Der
öffentliche Spielport blieb gesperrt. Geprüft wurden UDP-Pakete.
Spielbeitritte über das Internet und Tailscale bleiben offen.
[Direct UDP / Direktes UDP](../run/qa-mainline064-run23/evidence/home-network-simulation/direct.json) ·
[WireGuard UDP / WireGuard-UDP](../run/qa-mainline064-run23/evidence/home-network-simulation/wireguard.json)

**Candidate 22 independent-uplink preflight.** The host had one active
IPv4 default route over wired Ethernet and its Wi-Fi was disconnected.
The Windows VM had one active QEMU Ethernet adapter and default route.
The check observed the current state without changing any routes. There
was no evidence of distinct public egress for this candidate, so the
external direct IPv4, Tailscale and Steam cases remain open. /

**Vorprüfung für getrennte Internetwege mit Kandidat 22.** Der Host hatte
eine aktive IPv4-Standardroute über Ethernet. WLAN war getrennt. Die
Windows-VM hatte einen aktiven QEMU-Ethernetadapter und eine Standardroute.
Die Prüfung erfasste den Zustand ohne Änderungen an den Routen. Getrennte
öffentliche Internetwege sind für diesen Kandidaten noch nicht belegt.
Die externen Tests für direkte IPv4, Tailscale und Steam bleiben offen.
[Uplink preflight / Vorprüfung der Internetwege](../run/qa-mainline064-run22/evidence/real-uplink-readiness.json)

**Candidate 22 Windows online-install preflight.** The running Windows
11 VM has one system disk and 2,950,012,928 bytes free. The staged setup
and runtime lock match the Windows package, and ten original CoD1 files
match the manifest. The UO ZIP and its expanded files account for about
2.07 GB together. Adding all staged suite files gives a conservative
estimate of 3.52 GB before filesystem overhead and backups. Some paths
overlap in the final installation. Use a separate disposable test volume
for the online install and preserve the existing Start menu shortcut.
The preflight only read the existing Windows installation. /

**Vorprüfung für die Windows-Online-Installation von Kandidat 22.** Die
laufende Windows-11-VM hat ein Systemlaufwerk mit 2.950.012.928 freien
Bytes. Setup und Laufzeit-Prüfdatei stimmen mit dem Windows-Paket überein.
Zehn originale CoD1-Dateien entsprechen dem Manifest. UO-ZIP und
entpackte Dateien belegen zusammen rund 2,07 GB. Mit allen Dateien der
bereitgestellten Suite ergibt die konservative Schätzung 3,52 GB vor
Dateisystem-Overhead und Sicherungen. Manche Pfade überschneiden sich
in der fertigen Installation. Für den Online-Test ein separates
temporäres Laufwerk verwenden und die bestehende Startmenüverknüpfung
sichern. Bei der Vorprüfung wurde die vorhandene Windows-Installation
nur gelesen.
[Native Windows preflight / Native Windows-Vorprüfung](../run/qa-mainline064-run22/evidence/windows-online-preflight.json)

Candidate 22 completed the English online install on Windows 11 QEMU.
A separate native observer confirmed the downloaded archive's pinned
size and SHA-256, all ten original CoD1 hashes, the installed launcher
and runtime lock, and all four campaign fingerprints. The game shortcut
targeted the packaged launcher and the existing Start menu shortcut was
restored. The installer exited. The PowerShell report worker stayed active
after the suite result was written, so it was stopped after the independent
verification. The QEMU test disk was detached and removed. The original
driver's failed return remains in the evidence. /

Kandidat 22 schloss die englische Online-Erstinstallation unter Windows 11
in QEMU ab. Eine separate native Prüfung bestätigte die festgelegte Größe
und SHA-256 des geladenen Archivs, alle zehn ursprünglichen CoD1-Prüfsummen,
den installierten Launcher, die Laufzeit-Prüfdatei und alle vier
Kampagnenprüfsummen. Die Verknüpfung im Spielordner zeigte auf den
paketierten Launcher. Die bestehende Startmenü-Verknüpfung wurde
wiederhergestellt. Der Installer war beendet. Der PowerShell-Testprozess
blieb nach dem Schreiben des Suite-Ergebnisses aktiv. Er wurde nach der
unabhängigen Prüfung beendet. Das QEMU-Testlaufwerk wurde getrennt und
entfernt. Der fehlgeschlagene Rückgabecode des ursprünglichen Testtreibers
bleibt im Nachweis erhalten.
[Native Windows online install / Native Windows-Online-Erstinstallation](../run/qa-mainline064-run22/evidence/windows-online-base/native-install-confirmed.json) ·
[Cleanup / Aufräumen](../run/qa-mainline064-run22/evidence/windows-online-base/cleanup-after-observer.json)

**Windows UO download recovery after candidate 22.** The installer
now uses its pinned UO archive URL in the German and English download
failure messages. It explains how to place the ZIP next to
`Install-CoD-Coop.exe` and retry. The previous message pointed to the
latest-release page. A local MinGW probe executed the actual download
failure branch under Wine without a network route in both languages.
Candidate 23 was assembled from this setup build. SHA-256 for every
ZIP member confirmed the setup EXE was the sole change. The other 395
members, Linux AppImage and YAP source archive are byte-identical to
candidate 22. Native setup acceptance for the updated EXE remains open. /

**Windows-Hilfe bei fehlgeschlagenem UO-Download nach Kandidat 22.**
Das Setup verwendet in der deutschen und englischen Fehlermeldung
jetzt dieselbe feste Archivadresse wie beim automatischen Download.
Es erklärt, dass das ZIP neben `Install-CoD-Coop.exe` gehört und das
Setup danach erneut gestartet werden kann. Zuvor verwies die Meldung
auf die Seite des neuesten Releases. Ein lokales MinGW-Testprogramm
erreichte unter Wine ohne Netzwerkroute in beiden Sprachen den
tatsächlichen Fehlerpfad. Die neue Setup-EXE steckt in Kandidat 23.
Die SHA-256-Prüfung jedes ZIP-Eintrags bestätigte, dass sich nur die
Setup-EXE geändert hat. Die übrigen 395 Einträge, das Linux-AppImage
und das YAP-Quellarchiv sind bytegleich zu Kandidat 22. Die native
Abnahme der neuen Setup-EXE steht noch aus.
[Download failure probe / Test des Download-Fehlerpfads](../run/qa-mainline064-run22/evidence/uo-download-help/test.log) ·
[Windows setup build / Build des Windows-Setups](../run/qa-mainline064-run23/evidence/windows-setup-build.log) ·
[Package comparison / Paketvergleich](../run/qa-mainline064-run23/evidence/integrated-package-result.json)

**Candidate 22 campaign evidence scope.** Three exact-package mixed-role
reports provide paired renderer and join evidence for `credits` in SP
Improved and `grave`, `intro` and `kuban1` in United Fronts. Each map was
matched to the frozen campaign inventory. Objective completion and a
complete campaign playthrough remain open. /

**Umfang der Kampagnennachweise für Kandidat 22.** Drei
plattformübergreifende Berichte mit den exakten Paketen belegen, dass
beide Spieler dieselbe Karte sahen und der Gast beigetreten war. Geprüft
wurden `credits` in SP Improved sowie `grave`, `intro` und `kuban1`
in United Fronts. Die Karten wurden mit
dem eingefrorenen Kampagneninventar abgeglichen. Missionsziele und ein
vollständiger Kampagnendurchlauf bleiben offen.
[Selected campaign coverage / Erfasste Kampagnennachweise](../run/qa-mainline064-run22/evidence/selected-campaign-coverage.json)

**Candidate 22 automatic UO credits handoff.** The exact installed
Windows 11 QEMU host and Linux/Wine guest rendered the UO credits
together over a local QEMU UDP forward. The credits reached their
natural end after 594.9 seconds. Both games launched United Fronts
within 12.3 seconds of the transition and were ready together on
`intro` after 24.8 seconds. The guest rejoined automatically. All four
game processes exited normally with code 0, and the temporary
fixtures were removed. The scenario entered at the credits map. /

**Automatischer Wechsel nach dem UO-Abspann in Kandidat 22.** Der
Windows-11-QEMU-Host und der Linux/Wine-Gast zeigten den Abspann mit
denselben geprüften Installationspaketen über eine lokale
QEMU-UDP-Weiterleitung. Der Abspann endete regulär nach 594,9 Sekunden.
Beide Spiele starteten United Fronts innerhalb von 12,3 Sekunden nach
dem Übergang. Nach 24,8 Sekunden waren beide auf `intro` spielbereit.
Der Gast trat automatisch erneut bei. Alle vier Spielprozesse endeten
regulär mit Code 0. Die temporären Testdateien wurden entfernt. Der
Test begann auf der Abspannkarte.
[Paired runtime result / Laufzeitnachweis beider Spieler](../run/qa-mainline064-run22/evidence/windows-host-credits/mixed-credits-reconnect.json)

**Candidate 22 repeat archive packaging.** Repacking the existing
Windows setup and staged files and the Linux AppDir produced the same
SHA-256 digests for the Windows ZIP and Linux AppImage. The check
reused the built setup binaries and bundled launchers. /

**Erneute Archivpaketierung von Kandidat 22.** Das erneute Verpacken der
vorhandenen Windows-Setup- und Paketdateien sowie des Linux-AppDir
ergab dieselben SHA-256-Prüfsummen für das Windows-ZIP und das
Linux-AppImage. Der Prüflauf verwendete die bereits gebauten Setups
und enthaltenen Launcher.
[Repeat packaging / Wiederholung der Paketierung](../run/qa-mainline064-run22/evidence/outer-repack-result.json)

**Candidate 22 mixed-platform late joins.** Windows 11 QEMU hosted
United Fronts `grave` and Linux/Wine joined through a QEMU loopback
UDP forward. In the reverse direction Linux/Wine hosted `kuban1` and
Windows joined through the QEMU user-mode NAT. In each test the guest
started SP Improved, selected the host's United Fronts chapter
automatically and joined the original host process. Both players had
rendered the same map 50.6 seconds after the guest launch request in
the Windows-host test and 55.2 seconds after it in the Linux-host test. All six game processes exited
normally and the temporary fixtures were removed. The test used local
QEMU networking. Separate Internet, Steam and Tailscale tests remain
open on candidate 22. /

**Plattformübergreifender später Beitritt mit Kandidat 22.** Windows 11
QEMU hostete in United Fronts `grave`. Linux/Wine trat über eine lokale
QEMU-UDP-Weiterleitung bei. In der Gegenrichtung hostete Linux/Wine
`kuban1`. Windows trat über QEMU-NAT bei. Beide Gäste starteten SP
Improved, wechselten automatisch zum United-Fronts-Kapitel des Hosts
und traten dem ursprünglichen Host-Prozess bei. Beide Spielinstanzen
zeigten dieselbe Karte 50,6 Sekunden nach der Startanforderung an
den Gast mit Windows-Host und nach 55,2 Sekunden mit Linux-Host an. Alle sechs Spielprozesse endeten
regulär und die temporären Testumgebungen wurden entfernt. Die Tests
verwendeten das lokale QEMU-Netz. Getrennte Internetanschlüsse, Steam
und Tailscale sind mit Kandidat 22 noch zu prüfen.
[Windows host / Windows als Host](../run/qa-mainline064-run22/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Linux host / Linux als Host](../run/qa-mainline064-run22/evidence/late-join-mixed/mixed-package-late-join.json)

**Candidate 22 archive metadata and upstream check.** The exact Windows
ZIP and Linux AppImage matched their recorded SHA-256 digests. The text
scan covered 170 Windows and 301 Linux entries, including notices and
Python metadata, and 13 generated menu and language members. It found
no matching private-key headers, token patterns or checkout paths. The
four selected binaries per platform also had no match for the tested
plaintext paths. Other binary and third-party nested contents are
outside this scan. This check does not establish redistribution rights.

The upstream fetch confirmed the previously reviewed heads for direct
CoDCoop (`5c88ff89`), YAP (`ec5c73ae`), Open CoD:UO (`adc3940a`) and
Co-op Anything (`836ec31f`). No new upstream change was integrated in
candidate 22. The bilingual changelog and release draft now include the
localized Co-op menu and the single waiting-message display. /

**Archivmetadaten und Upstream-Abgleich für Kandidat 22.** Das exakte
Windows-ZIP und Linux-AppImage stimmten mit ihren hinterlegten
SHA-256-Prüfsummen überein. Die Textprüfung umfasste 170 Windows- und
301 Linux-Einträge einschließlich Lizenzhinweisen und Python-Metadaten
sowie 13 Einträge der erzeugten Menü- und Spracharchive. Die geprüften
Muster für private Schlüssel, Tokens und Checkout-Pfade hatten keine
Treffer. Auch jeweils vier ausgewählte Binärdateien enthielten keinen
Treffer für die geprüften Klartextpfade. Weitere Binärdateien und
verschachtelte Drittanbieter-Inhalte lagen außerhalb der Prüfung.
Der Nachweis zur Weitergabe steht separat aus.

Der Upstream-Abgleich bestätigte die bereits geprüften Stände von
CoDCoop (`5c88ff89`), YAP (`ec5c73ae`), Open CoD:UO (`adc3940a`) und
Co-op Anything (`836ec31f`). Kandidat 22 enthält keine neu übernommene
Upstream-Änderung. Im zweisprachigen Änderungsprotokoll und Release-Entwurf
stehen jetzt das übersetzte Koop-Menü und der einmalig angezeigte
Wartehinweis.
[Selected archive content audit / Stichprobe der Archivinhalte](../run/qa-mainline064-run22/evidence/outer-text-content-audit.json) ·
[Upstream review / Upstream-Abgleich](../run/qa-mainline064-run22/evidence/upstream-review.log)

**Candidate 22 source reconciliation.** The 276 paths in the frozen
packaging input manifest still match the current working files. Git
HEAD is the same commit recorded at capture. Its tree differs from
the snapshot at 33 paths and lacks three captured inputs. The Git
index had no staged changes at the time of comparison. The snapshot
identifies the package inputs. A matching Git commit and CI result
remain open. The local Python/Qt test command completed with 420 passes
and 47 skips out of 467 tests. All 36 C++ fixtures selected from the
development workflow also passed locally under AddressSanitizer and
UndefinedBehaviorSanitizer. The temporary C++ binaries were removed.
These are local Linux source checks. /

**Quellstandabgleich für Kandidat 22.** Alle 276 Pfade aus dem
eingefrorenen Paketmanifest stimmen mit den aktuellen Arbeitsdateien
überein. Git-HEAD entspricht dem Commit zum Zeitpunkt der Erfassung.
Sein Dateibaum weicht an 33 Pfaden ab. Drei erfasste Eingaben fehlen
im Commit. Beim Abgleich lagen keine Änderungen im Git-Index. Der
Snapshot identifiziert die Paketeingaben. Ein übereinstimmender
Git-Commit und das zugehörige CI-Ergebnis stehen noch aus. Der lokale
Python-/Qt-Testlauf ergab 420 bestandene und 47 übersprungene Tests von
insgesamt 467. Auch alle 36 C++-Tests aus dem Entwicklungsworkflow
bestanden lokal mit AddressSanitizer und UndefinedBehaviorSanitizer.
Die temporären Testprogramme wurden entfernt. Geprüft wurden die
Quellen des Arbeitsbaums unter Linux.
[Source comparison / Quellstandabgleich](../run/qa-mainline064-run22/evidence/source-worktree-reconciliation.json) ·
[Local test log / Lokales Testprotokoll](../run/qa-mainline064-run22/evidence/local-source-regression/unittest.log) ·
[C++ sanitizer fixtures / C++-Sanitizer-Tests](../run/qa-mainline064-run22/evidence/local-engine-checks/result.json)

**Windows download test link fix.** A local reproduction of the
workflow failed to link the installer’s GDI functions into the WinINet
download probe.
The workflow now links the test probe with `gdi32`. The same local
MinGW build succeeded, then all ten HTTP loopback tests passed, including
five using the Windows probe under Wine. This change is confined to the
development workflow. The packaged setup was already linked. Native
Windows CI on the final commit remains open. /

**Linker-Korrektur für den Windows-Download-Test.** Beim lokalen
Nachstellen des Workflow-Builds ließen sich die vom Setup verwendeten
GDI-Funktionen nicht in das WinINet-Testprogramm linken.
Der Workflow linkt das Testprogramm jetzt mit `gdi32`. Derselbe lokale
MinGW-Build gelang. Anschließend bestanden alle zehn HTTP-Loopback-Tests,
davon fünf mit dem Windows-Testprogramm unter Wine. Die Änderung betrifft
den Entwicklungsworkflow. Das paketierte Setup war bereits gelinkt.
Der native Windows-CI-Lauf auf dem finalen Commit steht noch aus.
[Original linker output / Ursprüngliche Linker-Ausgabe](../run/qa-mainline064-run22/evidence/wininet-loopback/compiler.log) ·
[Passed loopback tests / Bestandene Loopback-Tests](../run/qa-mainline064-run22/evidence/wininet-loopback-run2/test.log)

**Candidate 22 installer interoperability under Wine.** The Windows
suite checker matched its packaged SHA-256. Running it with the native
identity probe under Wine passed 19 installer interoperability tests.
The optional test for a historical checker was skipped. The active
setup discovery probe also passed its AnkerGames, Steam, Unicode and
validation fixtures. The private Wine prefix was removed. These tests
cover the checker and discovery contracts. /

**Installer-Kompatibilität unter Wine mit Kandidat 22.** Die SHA-256-
Summe des Windows-Suite-Prüfers entsprach dem paketierten Stand. Unter
Wine bestanden damit und mit dem nativen Identitäts-Testprogramm 19
Kompatibilitätstests. Der optionale Test mit einem historischen
Suite-Prüfer wurde übersprungen. Die Setup-Suche bestand außerdem ihre
Testfälle für AnkerGames, Steam, Unicode und Validierung. Das private
Wine-Präfix wurde entfernt. Geprüft wurden der Suite-Prüfer und die
Installationssuche.
[Installer interoperability / Installer-Kompatibilität](../run/qa-mainline064-run22/evidence/native-interop-wine/interop-tests.log) ·
[Discovery probe / Test der Installationssuche](../run/qa-mainline064-run22/evidence/native-interop-wine/discovery-test.log)

**Candidate 22 distribution inventory.** The verified Windows ZIP
and Linux AppImage both retain all 21 previously selected third-party
files with the same locked digests. The selection totals 1,310,892,436
uncompressed bytes per platform. Neither suite contains the original
base content paths listed in the frozen `content/base-packages.json`.
Redistribution permission for the 21 selected files remains unresolved. /

**Dateiinventar für die Weitergabeprüfung von Kandidat 22.** Das
geprüfte Windows-ZIP und Linux-AppImage enthalten alle 21 zuvor
ausgewählten Fremddateien mit denselben Prüfsummen. Die Auswahl umfasst
unkomprimiert 1.310.892.436 Byte pro Plattform. Die in der eingefrorenen
`content/base-packages.json` aufgeführten Original-Grundspielpfade fehlen
in beiden Suites. Die Rechte zur Weitergabe der 21 ausgewählten Dateien
bleiben offen.
[Exact candidate distribution inventory / Inventar des exakten Kandidaten](../run/qa-mainline064-run22/evidence/selected-distribution-inputs.json)

**Candidate 22 outer package paths.** The Windows ZIP has 396 entries;
the exact AppImage extraction has 1,121 filesystem entries. Neither
inventory matched the checked development, debug, temporary or private
filenames. The ZIP had no duplicate or case-colliding member paths.
All 26 links in the Linux extraction resolve within the extracted tree.
This complements the earlier selected content scan. /

**Äußere Paketpfade in Kandidat 22.** Das Windows-ZIP enthält 396
Einträge. Das entpackte AppImage enthält 1.121 Dateisystemeinträge.
Kein Pfad entsprach den geprüften Mustern für Entwicklungsdateien,
Debug-Artefakte, temporäre oder private Dateien. Im ZIP gab es keine
doppelten Pfade, auch bei ignorierter Groß- und Kleinschreibung.
Alle 26 symbolischen Links im Linux-Paket führen innerhalb des
entpackten Verzeichnisses. Das ergänzt die frühere Inhaltsstichprobe.
[Outer package path audit / Prüfung der äußeren Paketpfade](../run/qa-mainline064-run22/evidence/outer-member-paths.json)

**Candidate 22 guide rebuild.** The current bilingual player guides
generated eight local HTML pages. The build checked 258 local references
without finding a broken file or fragment. The generated connection
pages show the localized host address and join labels. Headless Chromium
opened the German and English Linux guides, highlighted exactly one
clicked section, copied the exact command to its temporary browser
clipboard and opened the matching changed-files screenshot in the
localized viewer. Chromium decoded both 980 × 465 images and saved
viewer screenshots. Closing the viewer restored focus to the image link.
The private browser profile and generated pages were removed. This test
used a local build. GitHub Pages deployment and live release metadata
were outside this check. /

**Neubau der Anleitungen für Kandidat 22.** Die aktuellen zweisprachigen
Spieleranleitungen erzeugten acht lokale HTML-Seiten. Die Prüfung von
258 lokalen Verweisen fand keine fehlende Datei und keinen fehlenden
Anker. Die erzeugten Verbindungsseiten zeigen die Beschriftungen für
Host-Adresse und Beitreten in der jeweiligen Sprache. Chromium ohne
sichtbares Fenster öffnete die deutsche und englische Linux-Anleitung,
markierte genau einen angeklickten Abschnitt, kopierte den exakten
Befehl in seine temporäre Browser-Zwischenablage und zeigte die jeweils
passende Aufnahme zu geänderten Spieldateien im übersetzten
Bildbetrachter. Chromium dekodierte beide Bilder mit 980 × 465 Pixeln
und speicherte Aufnahmen der Bildbetrachter. Nach dem Schließen erhielt
der Bildlink wieder den Fokus.
Das private Browserprofil und die erzeugten Seiten wurden entfernt.
Geprüft wurde der lokale Build. GitHub-Pages-Veröffentlichung und
Live-Release-Metadaten lagen außerhalb dieser Prüfung.
[Local HTML build / Lokaler HTML-Build](../run/qa-mainline064-run22/evidence/public-guide-build.json) ·
[Browser interaction / Browserbedienung](../run/qa-mainline064-run22/evidence/public-guide-browser.json)

**Candidate 22 Linux setup guide images.** The German and English
installation guides now show the first page of this candidate's AppImage
setup with a recognized example game folder. Both 720 × 580 captures
were checked visually. A new local build passed all 258 link and anchor
checks and placed the exact image bytes in the matching guide. This
refresh covers the Linux folder-selection page. /

**Linux-Setup-Bilder für Kandidat 22.** Die deutsche und englische
Installationsanleitung zeigen jetzt die erste Seite des AppImage-Setups
dieses Kandidaten mit einem erkannten Beispiel-Spielordner. Beide
Aufnahmen mit 720 × 580 Pixeln wurden visuell geprüft. Der neue lokale
Build bestand alle 258 Verweis- und Ankerprüfungen. Die jeweilige
Anleitung enthält exakt die geprüfte Bilddatei. Aktualisiert wurde die
Linux-Seite zur Spielordnerauswahl.
[Setup captures / Setup-Aufnahmen](../run/qa-mainline064-run22/evidence/linux-guide-setup/result.json) ·
[Guide build / Anleitungs-Build](../run/qa-mainline064-run22/evidence/public-guide-build-setup-images.json)

**Candidate 22 Windows setup guide images.** Both guides now show the
folder and settings pages from the exact Windows setup EXE under Wine.
The four 698 × 506 captures use an isolated sample path and were
checked visually. The local build matched all four image digests to
their language pages and passed all 258 reference and anchor checks.
Both Wine prefixes were removed. /

**Windows-Setup-Bilder für Kandidat 22.** Beide Anleitungen zeigen
die Ordnerauswahl und die Einstellungsseite der exakten Windows-
Setup-EXE unter Wine. Die vier Aufnahmen mit 698 × 506 Pixeln zeigen
einen isolierten Beispielpfad und wurden visuell geprüft. Der lokale
Build bestätigte die vier Bildprüfsummen in den passenden
Sprachfassungen und bestand alle 258 Verweis- und Ankerprüfungen.
Beide Wine-Präfixe wurden entfernt.
[Windows setup captures / Windows-Setup-Aufnahmen](../run/qa-mainline064-run22/evidence/windows-guide-setup-run2/result.json) ·
[Bilingual guide build / Zweisprachiger Anleitungs-Build](../run/qa-mainline064-run22/evidence/public-guide-build-windows-setup-images.json)

**Candidate 22 launcher guide images.** The four host and join captures
now come from the exact installed Linux launcher in English and German.
The isolated view uses an example folder and the documentation address
`192.0.2.10:28960`. Both roles and their controls were checked visually.
The local eight-page build verified the exact image digests and all 258
local references. /

**Launcher-Bilder für Kandidat 22.** Die vier Host- und Beitrittsbilder
stammen jetzt aus dem exakten installierten Linux-Launcher auf Deutsch
und Englisch. Die isolierte Ansicht nutzt einen Beispielordner und die
Dokumentationsadresse `192.0.2.10:28960`. Beide Rollen und ihre
Bedienelemente wurden visuell geprüft. Der lokale Build mit acht Seiten
bestätigte die Bildprüfsummen und alle 258 lokalen Verweise.
[Launcher captures / Launcher-Aufnahmen](../run/qa-mainline064-run22/evidence/launcher-guide/result.json) ·
[Guide build / Anleitungs-Build](../run/qa-mainline064-run22/evidence/public-guide-build-launcher-images.json)

The tracked launcher packaging tests now cover copied license text and
excluded Python cache files. The new test fails with the candidate 20
collector and passes with the candidate 21 collector. The test does not
change the captured packaging inputs. /

Die Launcher-Paketierungstests prüfen jetzt, dass Lizenztexte erhalten
und Python-Cache-Dateien ausgelassen werden. Der neue Test schlägt mit
dem Sammler aus Kandidat 20 fehl und besteht mit Kandidat 21. Der Test
ändert die erfassten Build-Eingaben der Pakete nicht.
[Regression test / Regressionstest](../run/qa-mainline064-run21/evidence/notice-regression-test.log) ·
[Baseline reproduction / Reproduktion mit altem Stand](../run/qa-mainline064-run21/evidence/notice-regression-baseline.json)

The local source regression suite completed 465 cases, with 418 passing
and 47 environment-dependent skips. /

Die lokale Quelltestsuite führte 465 Fälle aus. 418 bestanden und 47 wurden
umgebungsbedingt übersprungen.
[Source regression / Quelltestsuite](../run/qa-mainline064-run21/evidence/source-regression.log)

[Candidate 20 package check / Paketprüfung für Kandidat 20](../run/qa-mainline064-run20/evidence/integrated-package-result.json) ·
[Candidate 20 archive checksums / Archivprüfsummen für Kandidat 20](../run/qa-mainline064-run20/installers/SHA256SUMS) ·
[Candidate 20 Linux lifecycle / Linux-Installationszyklus für Kandidat 20](../run/qa-mainline064-run20/evidence/linux-installed-lifecycle.json) ·
[Linux lifecycle / Linux-Installationszyklus](../run/qa-mainline064-run19/evidence/linux-uninstall-package-result.json) ·
[Windows lifecycle / Windows-Installationszyklus](../run/qa-mainline064-run19/evidence/windows-installed-lifecycle.json) ·
[UO credits transition / Wechsel nach dem UO-Abspann](../run/qa-mainline064-run19/evidence/windows-host-credits/mixed-credits-reconnect.json) ·
[Credits build identity / Build-Identität des Abspanntests](../run/qa-mainline064-run19/evidence/windows-host-credits/credits-run-identity.json)

**Candidate 20 Linux lifecycle identity.** The test installed, repaired
and removed the suite through the backend extracted from the candidate
20 AppImage, checked all four
profiles and verified 553 managed paths, 45 original inputs and two
personal files. The copied report template still said candidate 19.
The loaded suite lock and the AppImage digest identify candidate 20.
The raw report is retained and the copied template was corrected. /

**Identität des Linux-Installationszyklus für Kandidat 20.** Der Test
installierte, reparierte und entfernte die Suite mit dem aus dem AppImage
von Kandidat 20 entpackten Backend. Er prüfte alle vier Profile, 553 verwaltete Pfade, 45
Originaldateien und zwei persönliche Dateien. Die kopierte Berichtsvorlage
nannte noch Kandidat 19. Suite-Prüfliste und AppImage-Prüfsumme weisen
Kandidat 20 nach. Der Rohbericht bleibt erhalten und die kopierte Vorlage
ist korrigiert.
[Lifecycle identity / Identität des Installationszyklus](../run/qa-mainline064-run20/evidence/linux-installed-lifecycle.json) ·
[Raw lifecycle report / Rohbericht des Installationszyklus](../run/qa-mainline064-run20/evidence/linux-uninstall-package-result.json)

**Candidate 20 player-name check.** An update of the existing Linux test
installation used the extracted AppImage and retained all 13 tracked
configuration and save digests. A subsequent run used the installed core
in two Linux/Wine games with a local Steam API stub. Both lobby rosters
showed `Jäger` as the configured fallback and retained `François` from
the second persona. Both games exited normally and their temporary
fixtures were removed. Live Steam and the name labels in a mission
remain separate checks. /

**Spielernamenprüfung für Kandidat 20.** Die bestehende Linux-Testinstallation
wurde mit dem entpackten AppImage aktualisiert und behielt alle 13
geprüften Einstellungs- und Spielstandprüfsummen. Ein weiterer Lauf
verwendete den installierten Spielkern in zwei Linux/Wine-Instanzen mit
einer lokalen Steam-Testbibliothek. Beide Lobby-Listen zeigten `Jäger`
als eingestellten Ersatznamen und übernahmen `François` aus dem zweiten
Profil. Beide Spiele endeten regulär und ihre temporären Testordner
wurden entfernt. Echte Steam-Konten und Namensanzeigen in der Mission
bleiben eigene Prüfpunkte.
[Linux update and retained files / Linux-Update und erhaltene Dateien](../run/qa-mainline064-run20/evidence/linux-update-result.json) ·
[Steam stub roster test / Lobby-Test mit Steam-Testbibliothek](../run/qa-mainline064-run20/evidence/steam-name-stub/result.json)

**Candidate 20 Windows update.** The exact Windows setup updated the
existing Windows 11 QEMU installation through a staged delta verified
against the full ZIP. The launcher verified all four profiles and the
installed runtime digests matched the package. All nine tracked
configuration and save digests were retained, and both shortcuts pointed
to the packaged launcher. The fresh Windows install and uninstall remain
separate checks. /

**Windows-Aktualisierung für Kandidat 20.** Das genaue Windows-Setup
aktualisierte die bestehende Installation in Windows 11 QEMU. Übertragen
wurden die geänderten Dateien, geprüft gegen das vollständige ZIP.
Der Launcher bestätigte alle vier Profile. Die Prüfsummen der installierten
Laufzeit stimmten mit dem Paket überein. Alle neun geprüften Einstellungs-
und Spielstanddateien behielten ihre Prüfsummen. Beide Verknüpfungen
verwiesen auf den paketierten Launcher. Die frische Windows-Installation
und die Deinstallation bleiben eigene Prüfpunkte.
[Windows update / Windows-Aktualisierung](../run/qa-mainline064-run20/evidence/windows-update-result.json) ·
[Installed runtime / Installierte Laufzeit](../run/qa-mainline064-run20/evidence/windows-runtime-digests.json)

**Candidate 20 mixed-platform late joins.** A Linux/Wine guest started
SP Improved and automatically reopened in the Windows/QEMU host's
United Fronts mission `grave` over local QEMU UDP forwarding. In the
reverse direction the Windows/QEMU guest moved from SP Improved to the
Linux/Wine host's United Fronts mission `kuban1` over the local QEMU
gateway. Each host kept the same game process. All observed game processes
exited normally.
The first test harness attempt stopped before launching because the
new Windows test scripts had not been transferred. The retry staged and
verified both scripts before running. /

**Plattformübergreifende nachträgliche Beitritte mit Kandidat 20.** Der
Linux/Wine-Gast startete in SP Improved und wechselte über die lokale
QEMU-UDP-Weiterleitung automatisch in die United-Fronts-Mission
`grave` des Windows/QEMU-Hosts. In der Gegenrichtung wechselte der
Windows/QEMU-Gast von SP Improved in die United-Fronts-Mission `kuban1`
des Linux/Wine-Hosts über das lokale QEMU-Gateway. Beide Hosts behielten
ihren jeweiligen Spielprozess.
Alle beobachteten Spielprozesse endeten regulär. Der erste Testtreiber
stoppte vor dem Start, weil die neuen Windows-Testskripte fehlten.
Im Wiederholungslauf wurden beide Skripte zuerst übertragen und geprüft.
[Windows host late join / Nachträglicher Beitritt zum Windows-Host](../run/qa-mainline064-run20/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Linux host late join / Nachträglicher Beitritt zum Linux-Host](../run/qa-mainline064-run20/evidence/late-join-mixed/mixed-package-late-join.json)

**Candidate 20 Linux mouse focus.** In a private Xvfb/Openbox session, the
installed Windows game under Linux/Wine changed its yaw by 19.8° from
relative mouse input. With another Wine process in the foreground, its
yaw stayed unchanged during the same input. Returning focus left the
view unchanged until new relative motion changed yaw by 16.5°. The Win32
foreground process IDs confirmed both switches. The game exited normally
and logged version 0.6.4. This covers the windowed solo host with synthetic
relative input. Physical mouse capture, desktop shortcuts and the Windows
guest remain separate. /

**Linux-Mausfokus für Kandidat 20.** In einer privaten Xvfb/Openbox-Sitzung
änderte das installierte Windows-Spiel unter Linux/Wine die Blickrichtung
bei relativer Mausbewegung um 19,8°. Mit einem anderen Wine-Prozess im
Vordergrund blieb die Blickrichtung bei derselben Eingabe unverändert.
Nach der Rückkehr zum Spiel blieb der Blick zunächst unverändert und
reagierte dann wieder um 16,5° auf neue Mausbewegung. Die Win32-
Vordergrund-Prozessnummern bestätigten beide Wechsel. Das Spiel endete
regulär und meldete Version 0.6.4. Geprüft wurden ein einzelner Host im
Fenstermodus und synthetische relative Eingaben. Physische Mausbindung,
Desktop-Tastenkürzel und der Windows-Gast bleiben eigene Prüfpunkte.
[Focus and yaw / Fokus und Blickrichtung](../run/qa-mainline064-run20/evidence/installed-focus/1920x1080/focus-result.json) ·
[Native version / Native Version](../run/qa-mainline064-run20/evidence/installed-focus/runtime-version.log)

**Candidate 20 in-mission nameplate preference.** Two installed
Linux/Wine games ran United Offensive Training over local UDP. The
native renderer reported drawing a label on each side. Hiding names on the
guest left the host label enabled. The host stopped drawing the departed
guest, and the guest's preference survived a complete process restart
and rejoin. All three game processes exited normally. The first captures
were too early in the mission fade. The repeat shows `François` and
`Jäger` above the teammates at 1280 × 720, and the guest view before
and after re-enabling the label confirms the visible difference. /

**Namensanzeige in der Mission für Kandidat 20.** Zwei installierte
Linux/Wine-Spiele starteten United Offensive Training über lokales UDP.
Der native Renderer meldete auf beiden Seiten eine gezeichnete
Namensanzeige. Das Ausblenden beim Gast ließ die Anzeige beim Host
eingeschaltet. Nach dem Verlassen zeichnete der Host den Gast nicht
mehr. Die Einstellung des Gasts blieb nach einem vollständigen
Spielneustart und Wiederbeitritt erhalten. Alle drei Spielprozesse
endeten regulär. Die ersten Namensaufnahmen entstanden zu früh während
der Einblendung der Mission. Der Wiederholungslauf zeigt `François`
und `Jäger` bei 1280 × 720 über den Mitspielern. Aufnahmen vor und
nach dem Wiedereinschalten bestätigen den sichtbaren Unterschied beim Gast.
[Nameplate preference run / Test der Namensanzeige](../run/qa-mainline064-run20/evidence/nameplate-local/result.json) ·
[Visual repeat results / Ergebnisse der Sichtprüfung](../run/qa-mainline064-run20/evidence/nameplate-visual/result.json) ·
[Host view / Host-Ansicht](../run/qa-mainline064-run20/evidence/nameplate-visual/host-name.jpg) ·
[Guest view / Gast-Ansicht](../run/qa-mainline064-run20/evidence/nameplate-visual/guest-restored.jpg) ·
[Hidden / Ausgeblendet](../run/qa-mainline064-run20/evidence/nameplate-visual/guest-hidden.jpg)

**Candidate 20 Linux startup recovery.** A test of the installed launcher
under Wine started from a complete profile with old hardware values and
a synthetic unclean-exit marker. The launcher archived the marker and
reported the prior unclean exit. The game also logged that the hardware
comparison kept the current settings, refreshed the recorded hardware
values, reached Pathfinder and exited normally. The configured window
size, window mode and volume were retained. The first trial's minimal
profile did not take the hardware-dialog path. Native Windows and other
engine profiles are separate from this result. /

**Linux-Startwiederherstellung für Kandidat 20.** Der installierte
Launcher unter Wine startete mit einem vollständigen Profil, alten
Hardwarewerten und einer synthetischen Markierung für unsauberes Beenden.
Der Launcher archivierte die Markierung und meldete den früheren Abbruch.
Das Spiel protokollierte, dass es beim Hardwarevergleich die vorhandenen
Einstellungen beibehielt. Es aktualisierte die erkannten Hardwarewerte,
erreichte Pathfinder und endete regulär. Fenstergröße, Fenstermodus und
Lautstärke blieben erhalten. Das reduzierte Profil im ersten Versuch
löste den Hardwaredialog nicht aus. Natives Windows und weitere
Engine-Profile liegen außerhalb dieses Nachweises.
[Startup recovery / Startwiederherstellung](../run/qa-mainline064-run20/evidence/installed-startup-recovery-retry/1920x1080/result.json) ·
[Native log / Spielprotokoll](../run/qa-mainline064-run20/evidence/installed-startup-recovery-retry/1920x1080/native.log)

**Upstream review for this cycle.** `tools/upstream_check.sh` now covers the
direct CoDCoop fork, its YAP plugin and Open CoD:UO. The direct upstream is
still at `5c88ff8`. YAP master is `ec5c73a`, nine commits beyond the
`cfb01070` source pin. Its `9fb1b1e` change stops mouse raw input from
being delivered to an unfocused game window. Test it and the adjacent
`08fdd2a` cursor change in a separately built YAP plugin, using both native
Windows and Linux/Wine with a windowed host and guest. Compare focus loss
and recovery against the pinned plugin before replacing it. `32ad2e3`
addresses sound gain and needs its own test. The pinned binary and its
source archive are checked below. Open CoD:UO master
`adc3940` reconstructs the multiplayer client and dedicated server. Its
recent server-browser and renderer changes apply in its own engine. Use
the renderer behavior as a reference when diagnosing CoDCoop display
issues and verify source licensing before any reuse. This review did not
apply a gameplay patch. /

**Upstream-Abgleich für diesen Entwicklungszyklus.** `tools/upstream_check.sh`
erfasst jetzt den direkten CoDCoop-Upstream, das YAP-Plugin und Open CoD:UO.
Der direkte Upstream steht weiterhin bei `5c88ff8`. YAP master steht bei
`ec5c73a`, neun Commits nach dem festgelegten Quellstand `cfb01070`.
`9fb1b1e` verhindert, dass ein Spielfenster ohne Fokus Maus-Rohdaten
bekommt. Diese Änderung und die benachbarte Cursor-Korrektur `08fdd2a`
in einem separat gebauten YAP-Plugin unter nativem Windows und Linux/Wine
mit Host und Gast im Fenstermodus prüfen. Vor einer Übernahme das Verhalten
beim Fokusverlust und Zurückwechseln mit dem bisherigen Plugin vergleichen.
Die Lautstärkekorrektur `32ad2e3` braucht einen eigenen Test. Die Prüfung
des festgelegten YAP-Binarys und seines Quellarchivs steht unten.
Open CoD:UO master `adc3940` rekonstruiert Multiplayer-Client und Dedicated
Server. Die zuletzt geprüften Änderungen am Serverbrowser und Renderer
betreffen dessen eigene Engine. Das Renderer-Verhalten dient als Referenz
für CoDCoop-Anzeigeprobleme. Vor einer direkten Codeübernahme die
Quelllizenz prüfen. Dieser Abgleich hat keinen Spielpatch übernommen.
[Review log / Abgleichsprotokoll](../run/qa-mainline064-run13/evidence/upstream-review.log) ·
[YAP raw-input commit / YAP-Mauskorrektur](https://github.com/Clippy95/CoDUO-YAP/commit/9fb1b1e567d293263e06901217615a3e6b4a5571) ·
[Open CoD:UO comparison head / Open-CoD:UO-Vergleichsstand](https://github.com/opencoduo/coduomp/tree/adc3940ae534deb950e72801f0abffa3e6cbc5c3)

**YAP source correspondence for candidate 18.** An exact comparison against
the official r169 ZIP verified the packaged DLL on Windows and Linux. Its
embedded `cfb0107` and r171 revision count match the official tag
`cfb01070cea05ab7055684fa340070731026252b`. Its embedded build time falls
within the successful upstream x86 job for that commit. All five support
files match the Git tree after normalizing text line endings. The separate
source ZIP was checked file by file against that commit. The extras archive
matched the official asset digest. An independent MSBuild rebuild remains
open, as does the distribution assessment for other bundled components. /

**YAP-Quellnachweis für Kandidat 18.** Der Bytevergleich mit dem offiziellen
r169-ZIP bestätigt die in Windows und Linux gepackte DLL. Der eingebettete
Commit `cfb0107` und die Build-Nummer r171 passen zum offiziellen Tag
`cfb01070cea05ab7055684fa340070731026252b`. Die eingebettete Build-Zeit
liegt im erfolgreichen Upstream-x86-Build dieses Commits. Alle fünf
Begleitdateien stimmen nach Vereinheitlichung der Zeilenenden mit dem
Git-Quellstand überein. Das separate Quell-ZIP wurde Datei für Datei
gegen den Commit geprüft. Die Prüfsumme des Extras-Archivs entspricht
dem offiziellen Download. Ein unabhängiger Nachbau mit MSBuild und die
Prüfung der Weitergabe anderer Paketbestandteile stehen aus.
[Artifact and source comparison / Abgleich von Paket und Quellen](../run/qa-yap-source064-run1/evidence/provenance.json) ·
[Source archive / Quellarchiv](../run/qa-yap-source064-run1/artifacts/CoDUO-YAP-cfb01070-source.zip) ·
[Build instructions / Build-Anleitung](yap-compatibility.md#pinned-upstream-build)

**Candidate 18 distribution review and local generation.** Both QA packages
exclude the pinned complete base-game archives. They include ten game
executables and external runtime files, seven original English game
language archives, two full campaign-mod PK3s and two visual patches.
Those 21 files total 1,310,892,436 bytes before the outer package's
compression. The installers retain v0.5.4 download routes for the Ready
base pack, campaign extras and the German language ZIP. Those routes
were outside the offline test. A pinned digest or an existing upstream download establishes
identity. Permission to redistribute each relevant component needs its own
evidence. Keep this payload internal while that review is open.
Use supported local game data for game-file provisioning and verified mod
imports when bundling permission cannot be established. The existing
installers still require a complete staged suite for this candidate.
An offline test on an existing verified installation regenerated seven
campaign, trigger and credits overlays byte for byte. It accepted that
installation's already LAA-enabled UO executable. The scope excludes
fresh retail and Steam inputs and the installation flow for importing them.

The base CoD and UO menu generator wrote the current wall-clock time into
its PK3s. The source fix gives both ZIP entries fixed metadata. Two builds
of each menu gave identical archives, and both menu members matched
candidate 18. The 50 campaign tool tests passed. The full source run passed 410 tests
with 47 environment-dependent skips. Candidate 18 retains its
original menu archives. Regenerate both at the next package build and
verify the new locks and installed package. /

**Weitergabeprüfung für Kandidat 18 und lokale Erzeugung.** Die
QA-Pakete enthalten keine vollständigen Archive des Grundspiels aus der
festgelegten Dateiliste. Enthalten sind zehn Spiel-EXEs und externe
Laufzeitdateien, sieben englische Original-Spracharchive, zwei
vollständige Kampagnenmod-PK3s und zwei Grafikpatches. Diese 21 Dateien
belegen vor der Kompression im äußeren Paket 1.310.892.436 Bytes. Die
Installer können weiterhin das Ready-Basispaket, Kampagnenextras und
das deutsche Sprachpaket aus v0.5.4 abrufen. Diese Wege waren kein Teil
des Offline-Tests. Prüfsumme und Downloadquelle belegen die Dateiidentität. Für die Weitergabe
der betroffenen Komponenten sind eigene Nachweise erforderlich. Solange
diese Prüfung offen ist, bleibt das Paket intern. Sind die Rechte zur
Mitlieferung ungeklärt, auf unterstützte lokale Spielkopien und geprüfte
Mod-Importe zurückgreifen. In diesem Kandidaten erwarten beide Installer
noch eine vollständige vorbereitete Suite. Ein Offline-Test erzeugte aus
einer bestehenden geprüften Installation sieben Kampagnen-, Trigger- und
Abspann-Overlays bytegleich. Er akzeptierte die dort bereits LAA-fähige
UO-EXE. Frische Retail- und Steam-Installationen sowie deren Import durch
das Setup sind davon noch nicht abgedeckt.

Der Generator für die CoD- und UO-Hauptmenüs schrieb die jeweilige Uhrzeit
in die PK3s. Beide ZIP-Einträge erhalten jetzt feste Metadaten. Je zwei
Builds pro Menü lieferten identische Archive. Die Menüdaten selbst stimmten
mit Kandidat 18 überein. Alle 50 Tests der Kampagnenwerkzeuge bestanden.
Der vollständige Quellstandlauf bestand 410 Tests und übersprang 47
umgebungsabhängige Fälle. Kandidat 18 enthält weiterhin seine ursprünglichen Menüarchive. Beim
nächsten Paketbau beide neu erzeugen und die neuen Prüflisten sowie das
installierte Paket testen.
[Selected payload inventory and regeneration / Paketdateien und Erzeugung](../run/qa-release-payload064-run1/evidence/result.json) ·
[Base menu rebuilds / Hauptmenü-Neubauten](../run/qa-release-payload064-run1/evidence/base-menu-regeneration.json) ·
[Campaign tool tests / Tests der Kampagnenwerkzeuge](../run/qa-release-payload064-run1/evidence/campaign-tests.log) ·
[Full source test run / Vollständiger Quellstandlauf](../run/qa-release-payload064-run1/evidence/current-source-tests.log) ·
[Call of Duty store listing](https://store.steampowered.com/app/2620/) ·
[United Offensive store listing](https://store.steampowered.com/app/2640/) ·
[Steamworks SDK](https://partner.steamgames.com/doc/sdk/api) ·
[Bink licensing](https://www.radgametools.com/sales.htm)

**Local inputs for the English language bank.** The suite staging tool now
checks active language files and the existing English bank for the exact
reviewed size and SHA-256. The original content checks still run. The
pinned Ready ZIP remains a fallback for its three UO entries when exact
local bytes are unavailable. A real prepared test installation supplied
all seven files with the Ready ZIP absent. The output matched both candidate 18
runtime locks. The fixture already had reviewed English files. First installs
and the player-facing setup flow were outside this check. This change is
part of the launcher source graph and requires new builds on both
platforms before staging another candidate. The candidate 19 launcher
build started from the captured graph. The post-change source suite passed
412 tests with 47 environment-dependent skips. /

**Lokale Eingaben für das englische Sprachpaket.** Die Suite-Erzeugung
prüft aktive Sprachdateien und das vorhandene englische Sprachpaket auf
die festgelegte Größe und SHA-256-Prüfsumme. Die vorhandene Inhaltsprüfung
bleibt aktiv. Das festgelegte Ready-ZIP bleibt eine Ausweichquelle für
seine drei UO-Dateien, wenn lokal keine passenden Dateien vorhanden sind.
Eine vorbereitete Testinstallation lieferte alle sieben Dateien ohne das
Ready-ZIP. Die Ausgabe entsprach den Prüflisten beider Plattformen in
Kandidat 18. Die Testinstallation enthielt bereits geprüfte englische
Dateien. Erstinstallationen und der Ablauf im grafischen Setup waren
kein Teil dieser Prüfung. Die Änderung geht in den Quellnachweis des
Launchers ein. Vor dem nächsten Paketbau sind neue Launcher-Builds für
beide Plattformen nötig. Der Launcher-Build für Kandidat 19 startete
mit dem erfassten Quellstand. Danach bestand die Quelltestsuite 412 Tests
und übersprang 47 umgebungsabhängige Fälle.
[Exact English input check / Prüfung der englischen Dateien](../run/qa-release-payload064-run1/evidence/local-english-source-result.json) ·
[Localization tests / Sprachdateitests](../run/qa-release-payload064-run1/evidence/localization-source-tests.log) ·
[Source test suite / Quelltestsuite](../run/qa-release-payload064-run1/evidence/local-source-regression.log) ·
[Candidate 19 launcher source graph / Launcher-Quellstand für Kandidat 19](../run/qa-mainline064-run19/evidence/launcher-source-graph.json)

**Candidate 19 staging and Windows setup build.** The existing launcher
builders produced Linux and Windows binaries from the new captured source
graph. The production staging command then prepared both suites from
read-only local game inputs and the pinned YAP artifacts with no Ready ZIP.
A fresh Wine prefix did not yet have a flushed system registry on the
first attempt. The test driver now closes Wine after initialization and
checks the saved registry before staging. Both English banks match
candidate 18. Among shared game files only the two reproducibly generated
menu archives changed. The stage has 554 Linux and 393 Windows locked files.

The Windows setup builder can now take its three embedded game resources
directly from a staged suite using `--from-staged-suite`. It checks the
suite manifest digest and each resource's recorded SHA-256 before
compiling. The previous installed-source receipt mode is retained, and a
unit test verifies it can read a record from an older protocol. The actual
candidate 19 setup built from the staged Windows suite. Extracting its six
embedded game and runtime resources confirmed their exact staged pins.
A changed staged executable was rejected before either compiler was called.
A private Wine test at 96 and 192 DPI verified the visible setup actions
and both settings languages at 192 DPI. Native Windows system DPI remains
open. The Windows ZIP, Linux AppImage, setup EXE and YAP source archive
passed SHA-256 verification. Archive verification also matched the exact
bundled suite inventories and runtime digests on both platforms. Installed-package
checks are recorded separately. /

**Suite-Erzeugung und Windows-Setup-Build für Kandidat 19.** Die
vorhandenen Build-Werkzeuge erzeugten die Launcher für Linux und Windows
mit dem neu erfassten Quellstand. Der reguläre Paketbau erzeugte beide
Suites mit schreibgeschützt verwendeten lokalen Spieldateien und den
festgelegten YAP-Artefakten. Ein Ready-ZIP lag dabei nicht vor. Beim
ersten Versuch war die Systemregistrierung des neuen Wine-Präfixes noch
nicht auf die Platte geschrieben. Der Testtreiber beendet Wine nach der
Initialisierung und prüft die gespeicherte Registrierung vor der
Suite-Erzeugung. Beide englischen Sprachpakete entsprechen Kandidat 18.
Bei den gemeinsamen Spieldateien änderten sich nur die beiden
reproduzierbar erzeugten Menüarchive. Die Prüflisten umfassen 554 Dateien
für Linux und 393 für Windows.

Der Windows-Setup-Build kann seine drei eingebetteten Spielressourcen
mit `--from-staged-suite` direkt aus der vorbereiteten Suite übernehmen.
Vor dem Kompilieren prüft er die Prüfsumme des Manifests und die
SHA-256-Prüfsummen der Ressourcen. Für ältere Installationen bleibt der
Weg über deren Installationsnachweis erhalten. Ein Einzeltest bestätigte
das Lesen eines Nachweises aus einem älteren Protokoll. Das Setup von
Kandidat 19 wurde aus der vorbereiteten Windows-Suite gebaut. Alle sechs
aus der EXE extrahierten Spiel- und Laufzeitressourcen entsprechen den
Prüfsummen der Suite. Eine geänderte Spiel-EXE wurde vor beiden
Compileraufrufen abgelehnt. Im privaten Wine-Test waren die Setup-Aktionen
bei 96 und 192 DPI sichtbar. Die Einstellungen bestanden den Test bei
192 DPI auf Deutsch und Englisch. Die Systemskalierung unter nativem
Windows bleibt offen. Die SHA-256-Prüfsummen für Windows-ZIP, Linux-AppImage,
Setup-EXE und YAP-Quellarchiv stimmen. Die Inhaltsprüfung bestätigte die
genauen Dateilisten der eingebetteten Suites und deren Runtime-Prüfsummen. Die Prüfung
der installierten Pakete wird separat erfasst.
[Stage comparison / Suite-Vergleich](../run/qa-mainline064-run19/evidence/stage-verification.json) ·
[Setup provenance / Setup-Quellnachweis](../run/qa-mainline064-run19/installers/Install-CoD-Coop.provenance.json) ·
[Setup source tests / Quelltests zum Setup](../run/qa-mainline064-run19/evidence/setup-source-tests.log) ·
[Embedded setup resources / Eingebettete Setup-Ressourcen](../run/qa-mainline064-run19/evidence/setup-embedded-resources.json) ·
[Setup scaling / Setup-Skalierung](../run/qa-mainline064-run19/evidence/setup-dpi/result-candidate19-192-de.json) ·
[Artifact checksums / Archivprüfsummen](../run/qa-mainline064-run19/installers/SHA256SUMS)

**Candidate 19 Linux installation lifecycle.** The backend extracted from
the exact candidate 19 AppImage installed CoDCoop over verified original
game inputs in a disposable folder. The launcher verified all four
campaign profiles. The test player's settings and save retained their
hashes after repair and uninstall. The uninstall preview left the installed launcher and its installation
record unchanged. Uninstall restored the original or absent state for
553 managed paths across two completed transactions. All 45 original
input paths matched the recorded baseline. The test player's settings and
save survived, the managed menu entry and icon were removed and the test
folder was cleaned. The setup actions were invoked through the extracted
AppImage backend. The interactive GUI and Windows install lifecycle have
separate checks. /

**Linux-Installation bis zur Deinstallation mit Kandidat 19.** Das aus
dem AppImage von Kandidat 19 entpackte Backend installierte CoDCoop auf
geprüften Originaldateien in einem temporären Spielordner. Der Launcher
bestätigte alle vier Kampagnenprofile. Einstellungen und Spielstand des
Testspielers hatten nach Reparatur und Deinstallation dieselben Prüfsummen.
Die Vorschau der Deinstallation ließ
Launcher und Installationsnachweis unverändert. Die Deinstallation stellte
für 553 verwaltete Pfade den ursprünglichen Zustand vor zwei abgeschlossenen
Installationsvorgängen wieder her. Alle 45 ursprünglichen Dateipfade
entsprachen der Ausgangsliste. Einstellungen und Spielstand blieben
erhalten, Menüeintrag und Symbol wurden entfernt und der Testordner
aufgeräumt. Die Setup-Aktionen liefen über das entpackte AppImage-Backend.
Die interaktive Oberfläche und der Windows-Installationsablauf haben eigene
Prüfungen.
[Linux lifecycle / Linux-Installationsablauf](../run/qa-mainline064-run19/evidence/linux-uninstall-package-result.json) ·
[AppImage content verification / Inhaltsprüfung des AppImage](../run/qa-mainline064-run19/evidence/package-content.json) ·
[Installed campaign profiles / Installierte Kampagnenprofile](../run/qa-mainline064-run19/evidence/linux-uninstall-package-suite.json)

**Candidate 19 repair and launcher display checks.** The native Windows
repair in QEMU retained all nine tracked configuration and save hashes.
Linux repair retained all thirteen. Checks of launcher shortcuts passed
on both platforms. The Linux launcher extracted from the exact AppImage
was tested on isolated Xvfb. Its client window fit at 1366 × 768 with
Qt scaling at 100% in English and 200% in German. Both footer actions
were visible in the compact German screenshot. The window also fit
at 3840 × 2160 and 5120 × 1440 at 200%. These screenshots cover launcher
layout. An installed-game Pathfinder run is prepared to verify the
requested window sizes and the saved 800 × 600 profile after a restart.
It waits for the ongoing package gameplay and credits jobs. Physical
display and desktop-focus checks remain separate. /

**Reparatur und Launcher-Anzeige für Kandidat 19.** Die native
Windows-Reparatur in QEMU erhielt alle neun erfassten Prüfsummen von
Einstellungen und Spielständen. Unter Linux blieben alle dreizehn
erhalten. Die Verknüpfungsprüfungen bestanden auf beiden Plattformen.
Der aus dem geprüften AppImage entpackte Linux-Launcher wurde auf einem
isolierten Xvfb-Display geprüft. Seine Fensterfläche passte bei 1366 × 768
mit Qt-Skalierung bei 100 % auf Englisch und bei 200 % auf Deutsch.
In der kompakten deutschen Aufnahme waren beide unteren Aktionen sichtbar.
Das Fenster passte bei 200 % auch auf 3840 × 2160 und 5120 × 1440. Die
Aufnahmen zeigen das Launcher-Layout. Ein vorbereiteter Pathfinder-Test
prüft die Fenstergrößen im installierten Spiel und die erneute Verwendung
des gespeicherten 800-×-600-Profils. Er wartet auf die laufenden Spiel- und
Abspanntests. Physische Monitore und Desktop-Fokus bleiben eigene
Prüfungen.
[Linux launcher scaling / Linux-Launcher-Skalierung](../run/qa-mainline064-run19/evidence/linux-launcher-scaling/result.json) ·
[Compact German launcher / Kompakter deutscher Launcher](../run/qa-mainline064-run19/evidence/linux-launcher-scaling/1366x768-2-de.png) ·
[Windows repair / Windows-Reparatur](../run/qa-mainline064-run19/evidence/windows-update-result.json) ·
[Linux repair / Linux-Reparatur](../run/qa-mainline064-run19/evidence/linux-update-result.json)

**Candidate 19 mixed play and Windows uninstall.** Both local UDP
late-join directions passed on the exact installed package. Windows 11
in QEMU hosted `grave` and Linux/Wine hosted `kuban1`. Both guests
relaunched in United Fronts and joined their original host process.
All six game processes ended normally. Both local scratch directories
containing the test Wine prefixes were removed. The native Windows setup EXE matched its ZIP member.
In a separate QEMU fixture it previewed and removed two synthetic
installation transactions, restoring the original managed file and
preserving the two personal test files. The preview left the managed
file unchanged and the disposable fixture was removed. A full native
Windows install-to-uninstall cycle remains separate. /

**Plattformübergreifendes Spiel und Windows-Deinstallation mit Kandidat 19.**
Der lokale UDP-Beitritt bestand in beiden Richtungen mit dem installierten
Paket. Windows 11 in QEMU hostete `grave`, Linux/Wine hostete `kuban1`.
Beide Gäste starteten automatisch in United Fronts neu und traten dem
ursprünglichen Host-Prozess bei. Alle sechs Spielprozesse endeten regulär.
Beide lokalen Testordner mit den Wine-Präfixen wurden entfernt. Die native Setup-EXE
entsprach der Datei im Windows-ZIP. In einer separaten QEMU-Testinstallation
prüfte und entfernte sie zwei synthetische Installationsvorgänge, stellte
die ursprünglich verwaltete Datei wieder her und erhielt zwei persönliche
Testdateien. Die Vorschau änderte die verwaltete Datei nicht. Die
Testinstallation wurde entfernt. Ein vollständiger nativer Windows-Lauf
von der Erstinstallation bis zur Deinstallation bleibt eine separate Prüfung.
[Windows host / Windows als Host](../run/qa-mainline064-run19/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Linux host / Linux als Host](../run/qa-mainline064-run19/evidence/late-join-mixed/mixed-package-late-join.json) ·
[Native uninstall / Native Deinstallation](../run/qa-mainline064-run19/evidence/windows-exact-native-uninstall.json)

**Windows setup and ZIP reproducibility.** The second Windows setup build
used a different build directory and the same candidate 19 source and
resource pins. GCC 16.2.0 and GNU windres produced the identical EXE.
The Windows ZIP writer now streams validated entries with fixed timestamp
and permission metadata. It hashes each entry as written and removes
the incomplete ZIP if the source changes after validation. Unit tests
confirm matching ZIP bytes after changing source file modification times
and rejection of a changed staged DLL. The tests passed on Python 3.14
and on the pinned builder's Python 3.10. The original candidate 19 archive
was built before this ZIP writer change. Two full re-packages of those
inputs produced identical ZIP bytes. All 396 members matched the
original candidate's content. The source suite passed 416 tests and
skipped 47 environment-dependent cases. /

**Reproduzierbarer Windows-Setup- und ZIP-Bau.** Der zweite Windows-Setup-Build
verwendete ein anderes Build-Verzeichnis und dieselben festgelegten Quellen
und Ressourcen wie Kandidat 19. GCC 16.2.0 und GNU windres lieferten eine
bytegleiche EXE. Der Windows-ZIP-Bau schreibt geprüfte Dateien mit festen
Zeitstempeln und Dateirechten. Er berechnet die Prüfsumme jeder Datei beim
Schreiben und entfernt das unvollständige ZIP, wenn sich eine Quelldatei
nach der Prüfung ändert. Einzeltests bestätigen bytegleiche ZIPs nach
Änderung der Quellzeitstempel und lehnen eine nach der Prüfung geänderte
DLL ab. Die Tests bestanden unter Python 3.14 und unter Python 3.10 im
festgelegten Builder. Das ursprüngliche ZIP von Kandidat 19 entstand vor dieser Änderung.
Zwei vollständige Neuverpackungen derselben Eingaben ergaben bytegleiche
ZIPs. Alle 396 Einträge entsprachen inhaltlich dem ursprünglichen
Kandidaten. Die Quelltestsuite bestand 416 Tests und übersprang 47
umgebungsabhängige Fälle.
[Setup repeat build / Wiederholung des Setup-Builds](../run/qa-mainline064-run19/evidence/windows-setup-reproducibility.json) ·
[Packaging regression / Paketbau-Regression](../run/qa-mainline064-run19/evidence/windows-reproducible-zip-unit.log) ·
[Python 3.10 builder tests / Tests im Python-3.10-Builder](../run/qa-mainline064-run19/evidence/windows-reproducible-zip-pinned-python.log) ·
[Repeat ZIP build / Wiederholung des ZIP-Baus](../run/qa-mainline064-run19/evidence/windows-zip-reproducibility.json) ·
[Source tests / Quelltests](../run/qa-mainline064-run19/evidence/post-zip-source-tests.log)

**Linux AppImage reproducibility.** The packaging script sets fixed
SquashFS creation and entry times. Two complete re-packages of the same
candidate 19 AppDir in the pinned builder produced identical AppImage
bytes with SHA-256 `34230c4fa299995aa8f07c9cb2ba576f27668f0a45800eb5a5ecccaa35ac69ab`.
The two runs used different modification times for selected inputs and
different inherited `SOURCE_DATE_EPOCH` values. This comparison covers
the outer archive using the already-built AppDir. The original
candidate 19 AppImage was packaged before this change. All 1,127
extracted entries matched the original candidate's file contents,
permissions and symbolic link targets. /

**Reproduzierbarer Linux-AppImage-Bau.** Das Paketierungsskript setzt feste
Zeitstempel für die Erstellung des SquashFS-Dateisystems und seine Einträge.
Zwei vollständige Neuverpackungen desselben AppDir von Kandidat 19 im
festgelegten Builder ergaben bytegleiche AppImages mit der SHA-256-Prüfsumme
`34230c4fa299995aa8f07c9cb2ba576f27668f0a45800eb5a5ecccaa35ac69ab`.
Die Läufe verwendeten unterschiedliche Änderungszeiten für ausgewählte
Eingaben und unterschiedliche geerbte `SOURCE_DATE_EPOCH`-Werte. Der
Vergleich prüft das äußere Archiv auf Basis des bereits gebauten AppDir.
Das ursprüngliche AppImage von Kandidat 19 entstand vor dieser Änderung.
Alle 1.127 entpackten Einträge stimmten in Inhalt, Dateirechten und
Zielen symbolischer Links mit dem ursprünglichen Kandidaten überein.
[AppImage repeat build / Wiederholung des AppImage-Baus](../run/qa-mainline064-run19/evidence/appimage-repro-full.log) ·
[Extracted contents / Entpackter Inhalt](../run/qa-mainline064-run19/evidence/appimage-repro-full.json)

**Fresh Linux setup builds.** Two clean PyInstaller runs in the pinned
builder initially produced different AppImages. Among 466 AppDir entries,
the only difference was `base_library.zip`. The setup build now passes
a fixed Python hash seed to PyInstaller. Two further clean builds with
different inherited seeds produced identical base archives and identical
setup-only AppImages. The built setup also returned its backend command
help. This test used independent build directories and omitted the suite
payload. The candidate 19 package remains the earlier build. /

**Linux-Setup aus frischen Builds.** Zwei saubere PyInstaller-Builds im
festgelegten Builder ergaben zunächst unterschiedliche AppImages. Von
466 AppDir-Einträgen unterschied sich nur `base_library.zip`. Der
Setup-Build übergibt PyInstaller jetzt einen festen Python-Hash-Seed.
Zwei weitere saubere Builds mit unterschiedlichen geerbten Seeds ergaben
bytegleiche Basisarchive und Setup-AppImages. Das gebaute Setup gab auch
die Hilfe für den Backend-Befehl aus. Geprüft wurde mit getrennten
Build-Verzeichnissen und ohne das Suite-Paket. Kandidat 19 enthält
weiterhin den früheren Build.
[Fresh build comparison / Vergleich der frischen Builds](../run/qa-mainline064-run19/evidence/linux-setup-fresh-repro.json) ·
[Repeat builds with fixed seed / Wiederholungsbuilds mit festem Seed](../run/qa-mainline064-run19/evidence/linux-setup-fixed-repro.log) ·
[Backend command help / Backend-Befehlshilfe](../run/qa-mainline064-run19/evidence/linux-setup-rebuild-fixed-backend.log)

**Complete Linux package rebuild.** Two fresh setup builds including the
exact staged candidate 19 suite produced byte-identical AppImages. The
comparison against the original candidate covered all 1,127 extracted
entries. The only byte differences were the Python base archive and the
JSON package report. Sorting the report keys preserves its complete file
inventory and digests. The rebuilt AppImage returned its backend help.
The new runtime revision is being packaged separately. /

**Vollständiger Linux-Paketneubau.** Zwei frische Setup-Builds einschließlich
der vorbereiteten Suite von Kandidat 19 ergaben bytegleiche AppImages.
Der Vergleich mit dem ursprünglichen Kandidaten erfasste alle 1.127
entpackten Einträge. Unterschiede gab es nur im Python-Basisarchiv und
im JSON-Paketbericht. Die Sortierung der Schlüssel lässt die vollständige
Dateiliste und ihre Prüfsummen unverändert. Das neu gebaute AppImage gab
die Hilfe für den Backend-Befehl aus. Die neue Spiellaufzeit wird separat
paketiert.
[Full build proof / Vollständiger Build-Nachweis](../run/qa-mainline064-run19/evidence/linux-setup-suite-repro.json) ·
[Backend help from full bundle / Backend-Hilfe aus dem vollständigen Paket](../run/qa-mainline064-run19/evidence/linux-setup-suite-backend.log)

**Native game build identity.** Candidate 19's game-loader log still
showed the previous Git tag as part of its checkout description. The build
scripts now read the suite version from `content/variants.json` and put
the Git revision in a separate field. The loader no longer embeds the
compiler's build time. Two independent MinGW builds through `build.sh`
produced identical `ddraw.dll`, `codcoop_core.dll` and `suite-check.exe`.
The new loader contains version 0.6.4 and the distinct checkout revision.
Native Windows `cmd.exe` also passed the batch version and compiler-argument
quoting check. That test stopped before compilation and used the `local`
fallback because Git was unavailable. Candidate 19 retains its original
binaries. /

**Identität des nativen Spiel-Builds.** Im Log des Spiel-Loaders von
Kandidat 19 erschien noch der vorige Git-Tag als Teil der Quellstandangabe.
Die Build-Skripte lesen die Suite-Version jetzt aus `content/variants.json`
und führen den Git-Stand getrennt auf. Der Loader bettet die Uhrzeit des
Compilers nicht mehr ein. Zwei unabhängige MinGW-Builds über `build.sh`
lieferten bytegleiche `ddraw.dll`, `codcoop_core.dll` und
`suite-check.exe`. Der neue Loader enthält die Version 0.6.4 und den
separaten Quellstand. Die Prüfung der Versionsangabe und Anführungszeichen
in den Compilerargumenten bestand auch im nativen Windows-`cmd.exe`.
Der Test endete vor dem Kompilieren und nutzte `local` als Quellstand,
da Git fehlte. Kandidat 19 enthält weiterhin seine früheren Binärdateien.
[Native repeat build / Wiederholung des nativen Builds](../run/qa-mainline064-run19/evidence/native-rebuild-repro.log) ·
[Windows command arguments / Windows-Befehlsargumente](../run/qa-mainline064-run19/evidence/windows-batch-identity.json)

**Candidate 19 credits test identity.** The test started directly at the
UO credits with a Windows/QEMU host and a Linux/Wine guest over local QEMU
UDP forwarding. The driver observed the natural end of the credits 599.5
seconds after detecting the Windows game process start. From then, both
processes restarted automatically within 11 seconds, and both players
reached the United Fronts intro together within 31 seconds. All four game
process exits were clean and the test removed its temporary fixtures.
The copied driver overwrote the raw report's package
number with 13. The installed launcher graph, core digest, four matching
campaign fingerprints and transferred Windows test-driver digest identify
candidate 19. The raw report is retained and the duplicate driver assignment
was removed for subsequent runs. /

**Identität des Abspanntests für Kandidat 19.** Der Test startete direkt beim
UO-Abspann mit Windows als Host in QEMU und Linux/Wine als Gast über eine
lokale QEMU-UDP-Weiterleitung. Der Testtreiber erkannte das natürliche Ende
des Abspanns 599,5 Sekunden nach Erkennung des Windows-Spielstarts.
Danach starteten beide Spielprozesse
innerhalb von 11 Sekunden automatisch neu. Nach spätestens 31 Sekunden
waren beide Spieler gemeinsam im Intro von United Fronts. Alle vier
Spielprozesse wurden regulär beendet und der Test entfernte seine
temporären Dateien. Der kopierte Testtreiber
überschrieb die Paketnummer im Rohbericht mit 13. Der installierte
Launcher-Quellstand, der Spielkern-Hash, vier übereinstimmende
Kampagnenprüfsummen und der Hash des übertragenen Windows-Testtreibers
belegen Kandidat 19. Der Rohbericht bleibt erhalten. Die doppelte
Zuweisung im Testtreiber wurde für weitere Läufe entfernt.
[Credits build identity / Build-Identität des Abspanntests](../run/qa-mainline064-run19/evidence/windows-host-credits/credits-run-identity.json) ·
[Credits and reconnect / Abspann und erneuter Beitritt](../run/qa-mainline064-run19/evidence/windows-host-credits/mixed-credits-reconnect.json)

**Candidate 19 Windows launcher scaling.** The installed Windows launcher's
client area fit within the VM's 1280 × 752 work area at both tested Qt scale factors. The
English host view was 740 × 650 at 100%. The German host view was
1232 × 688 at 200%. The form showed a scrollbar and the installation-check
and campaign-start buttons were visible. The test forced Qt scaling and
did not change Windows display settings. /

**Windows-Launcher-Skalierung mit Kandidat 19.** Der Innenbereich des
installierten Launchers passte bei beiden getesteten Qt-Skalierungsfaktoren in den verfügbaren
Bereich von 1280 × 752 Pixeln. Die englische Host-Ansicht war bei 100 %
740 × 650 Pixel groß. Die deutsche Host-Ansicht war bei 200 %
1232 × 688 Pixel groß. Das Formular zeigte eine Bildlaufleiste. Die Schaltflächen
zum Prüfen der Installation und zum Kampagnenstart waren sichtbar.
Der Test setzte die Qt-Skalierung und änderte die Windows-Anzeigeeinstellungen
nicht.
[Windows launcher test / Windows-Launcher-Test](../run/qa-mainline064-run19/evidence/windows-launcher-scaling/result.json) ·
[English 100 % / Englisch 100 %](../run/qa-mainline064-run19/evidence/windows-launcher-scaling/en-1.png) ·
[German 200 % / Deutsch 200 %](../run/qa-mainline064-run19/evidence/windows-launcher-scaling/de-2.png)

**Candidate 19 Linux game display.** The installed launcher opened
Pathfinder in a window at 800 × 600, 1920 × 1080, 1920 × 1200, 2560 × 1440,
3440 × 1440, 3840 × 2160 and 5120 × 1440. Each run verified the requested
mode in the renderer log, reached the rendered mission briefing, retained
the configured size and volume, and exited normally. The 800 × 600 restart
also used the saved profile. These checks ran with Wine and Mesa software
rendering inside Xvfb. Gameplay HUD, focus changes, physical monitors and
GPU performance are outside this result. The first attempt exited with
code 53. The second logged a Miles initialization failure. Both attempts
preceded adding all original Miles sound files to the fixture. Their logs
are retained. The successful fixture and Wine prefix were removed. /

**Linux-Spielauflösungen mit Kandidat 19.** Der installierte Launcher öffnete
Pathfinder im Fenstermodus mit 800 × 600, 1920 × 1080, 1920 × 1200, 2560 × 1440,
3440 × 1440, 3840 × 2160 und 5120 × 1440. Das Renderer-Protokoll bestätigte
jeweils den eingestellten Modus. Jeder Lauf erreichte das sichtbare
Missionsbriefing, behielt die eingestellte Größe und Lautstärke und endete
regulär. Der Neustart mit 800 × 600 verwendete das gespeicherte Profil.
Geprüft wurde unter Wine mit Mesa-Software-Rendering in Xvfb. Das HUD
während des Spielens, Fokuswechsel, physische Monitore und GPU-Leistung
sind damit noch nicht abgenommen. Der erste Versuch endete mit Exitcode 53.
Im zweiten Protokoll steht ein Miles-Initialisierungsfehler. Beide Versuche
liefen, bevor alle Originaldateien der Miles-Soundbibliothek im Testordner
lagen. Beide Protokolle bleiben erhalten. Testordner und Wine-Präfix des
erfolgreichen Laufs wurden entfernt.
[Display test matrix / Auflösungsmatrix](../run/qa-mainline064-run19/evidence/installed-display-matrix.json) ·
[4K briefing / 4K-Briefing](../run/qa-mainline064-run19/evidence/installed-display/3840x2160/desktop.jpg) ·
[32:9 briefing / 32:9-Briefing](../run/qa-mainline064-run19/evidence/installed-display/5120x1440/desktop.jpg)

**Candidate 19 wide-screen HUD.** A follow-up with the installed Linux
launcher under Wine with Mesa software rendering in Xvfb dismissed the
Pathfinder briefing at 3440 × 1440, 3840 × 2160
and 5120 × 1440. The log shows the briefing pause clearing, and all three
game processes exited normally. Screenshots show the compass and health
bar at all three sizes. The 3440 × 1440 capture also shows the crosshair
and ammunition counter. In the initial run the 4K capture was still at
the briefing. In the repeat the test waited for the pause to clear before
capturing the HUD. Focus changes and physical equipment remain open. /

**Breitbild-HUD mit Kandidat 19.** Ein weiterer Lauf mit dem installierten
Linux-Launcher unter Wine mit Mesa-Software-Rendering in Xvfb schloss
das Pathfinder-Briefing bei 3440 × 1440,
3840 × 2160 und 5120 × 1440. Das Log bestätigt das Ende der Pause durch
das Briefing. Alle drei Spielprozesse endeten regulär. Auf den Aufnahmen
sind bei allen drei Auflösungen Kompass und Lebensanzeige sichtbar. Die
Aufnahme mit 3440 × 1440 zeigt außerdem Fadenkreuz und Munition. Im
ersten Lauf zeigte die 4K-Aufnahme noch das Briefing. Beim Wiederholungstest
wartete der Test vor der HUD-Aufnahme auf das Ende der Pause.
Fokuswechsel und physische Hardware bleiben offen.
[HUD test matrix / HUD-Testmatrix](../run/qa-mainline064-run19/evidence/installed-display-hud-matrix.json) ·
[Ultrawide](../run/qa-mainline064-run19/evidence/installed-display-hud-attempt2/3440x1440/after-click.jpg) ·
[4K](../run/qa-mainline064-run19/evidence/installed-display-hud-attempt2/3840x2160/after-click.jpg) ·
[32:9](../run/qa-mainline064-run19/evidence/installed-display-hud-attempt2/5120x1440/after-click.jpg)

**Candidate 19 native Windows installation lifecycle.** The packaged
Windows EXE and matching staged suite ran on Windows 11 in QEMU against a
fresh fixture seeded with reviewed original game files. Installation and
repair completed, and the installed launcher verified all four profiles.
Both shortcuts pointed to the packaged launcher. The uninstall preview
preserved the tracked files. Uninstall removed the managed shortcuts and
restored or retained all 36 original file digests and both personal file
digests. The previous QA Start menu shortcut and its digest were restored,
and the test fixture was removed. The initial WinRM launch reached the
host's default script policy. The retry used `RemoteSigned` in the test
PowerShell process only. /

**Windows-Installationszyklus mit Kandidat 19.** Die paketierte Windows-EXE
und die zugehörige vorbereitete Suite liefen unter Windows 11 in QEMU auf
einem frischen Testordner mit geprüften Originaldateien. Installation und
Reparatur wurden abgeschlossen. Der installierte Launcher prüfte alle vier
Profile. Beide Verknüpfungen verwiesen auf den paketierten Launcher. Die
Deinstallationsvorschau erhielt die geprüften Dateien. Die Deinstallation
entfernte die verwalteten Verknüpfungen und stellte alle 36 Prüfsummen
der Originaldateien wieder her oder erhielt sie. Beide persönlichen
Dateien behielten ihre Prüfsummen. Die vorherige Testverknüpfung im
Startmenü wurde mit identischer Prüfsumme wiederhergestellt. Der
Testordner wurde entfernt. Der erste WinRM-Start traf auf die
Standardrichtlinie für Skripte. Der Wiederholungslauf setzte
`RemoteSigned` ausschließlich für den PowerShell-Testprozess.
[Windows lifecycle / Windows-Installationszyklus](../run/qa-mainline064-run19/evidence/windows-installed-lifecycle.json)

**Co-op Anything review.** The project upstream check also compares Co-op
Anything `main` with the exact revision used by the QA relay. At reviewed head
`836ec31f`, the relay under `tools/chaos` and the inspected QA, sync-testing
and task-switch skills match pin `e83fc578`. Keep the relay pin for reproducible
runs. The playbook adds a relevant test preflight. Confirm that each real
game client has finished loading, cleared any blocking screens and can move
before attributing stalled state to the network or measuring a gameplay regression.
Use this with in-game state, movement and per-player evidence. /

**Co-op-Anything-Abgleich.** Der Upstream-Check des Projekts vergleicht jetzt
auch Co-op Anything `main` mit dem festgelegten Stand des QA-Relays.
Auf dem geprüften Stand `836ec31f` entsprechen `tools/chaos` und die
geprüften Skills für QA, Synchronisationstests und Aufgabenwechsel weiterhin
`e83fc578`. Der Relay-Stand bleibt für reproduzierbare Tests festgelegt.
Die neue Prüfanleitung empfiehlt, vor einem Netz- oder Regressionstest
jeweils die tatsächliche Spielbarkeit zu prüfen. Jeder Client muss den
Ladevorgang und blockierende Bildschirme hinter sich haben und die
Spielfigur bewegen können. Spielzustand und Bewegung für jeden Spieler
einzeln nachweisen.
[Upstream comparison / Upstream-Vergleich](https://github.com/cranebeaker/coop-anything/compare/e83fc578ad2c3d3bb30b06f98ba11d965d11e105...836ec31f0926ee64f52b4699ae7aa5c613d1a1f7) ·
[Review log / Abgleichsprotokoll](../run/qa-uf-campaigns064-run1/evidence/upstream-coop-anything-review.log)

**Selected upstream work.** The YAP focus fix `9fb1b1e` was cherry-picked
with origin tracking onto the pinned YAP source in an isolated worktree.
The resulting single-file patch is `876abc3`. Build the GPL plugin there and
compare it with the current package on native Windows and Wine. Lose game
focus, move the mouse in another window, then return. The background player
must keep its view stable, and mouse control must recover on return. Use both
host and guest roles. The current QA VM does not have the x86 MSBuild tools.
The optional cursor cleanup and side buttons are separate from this fix.
Open CoD:UO commit `e5f44dc7` provides a reference for testing the restoration of
desktop brightness when a game loses focus or minimizes. The project's monitor choice,
borderless window and widescreen presentation are behavior references for
the existing CoDCoop/YAP display path. The multiplayer server-browser changes
do not map to the campaign lobby. /

**Ausgewählte Upstream-Arbeit.** Der YAP-Fokusfix `9fb1b1e` wurde mit
Ursprungsvermerk auf den festgelegten YAP-Quellstand in einem isolierten
Worktree übernommen. `876abc3` ändert dort eine Datei. Das GPL-Plugin dort
bauen und mit dem aktuellen Paket unter nativem Windows und Wine vergleichen.
Aus dem laufenden Spiel in ein anderes Fenster wechseln, dort die Maus
bewegen und zum Spiel zurückwechseln. Die Sicht der Spielfigur im Hintergrund muss stabil bleiben.
Nach dem Zurückwechseln muss die Maus wieder greifen. Beide Rollen prüfen.
In der aktuellen Windows-Test-VM fehlen die x86-MSBuild-Werkzeuge.
Die optionale Cursor-Bereinigung und die Seitentasten sind separate Änderungen.
Open CoD:UO-Commit `e5f44dc7` dient als Vorlage für einen gezielten Test der
Wiederherstellung der Desktop-Helligkeit beim Fokusverlust und Minimieren.
Die Monitorwahl, das randlose Fenster und die Breitbilddarstellung des Projekts dienen als Referenz für
den vorhandenen CoDCoop-/YAP-Anzeigepfad. Die Änderungen am Multiplayer-Serverbrowser
passen funktional nicht zur Kampagnen-Lobby.
[YAP cherry-pick](../run/qa-yap-focus064-run1/evidence/focus-patch.txt) ·
[Open CoD:UO gamma focus change / Korrektur der Desktop-Helligkeit](https://github.com/opencoduo/coduomp/commit/e5f44dc738a2f9c29d8aeb46e85de14e2ff1e29e)

**Confirmed scope after the catalog review.** For 0.6.4, prioritize display,
mouse control and the integrated campaigns. Better Bangs is the first separate
content evaluation. The author's ModDB ZIP matched the published size and
MD5. It contains an installation note and a PK3 with 26 WAV files under
`sound/weapons/`. A static comparison found matching paths in the base
game and United Fronts as well as sound-alias references in all four profiles.
The next sound check needs actual local and remote playback and volume
comparison. The ZIP itself has no redistribution terms. Beyond Rostov and
Market Garden are the first additional campaign sections selected for co-op
verification inside United Fronts. /

**Bestätigter Umfang nach der Mod-Auswahl.** Für 0.6.4 haben Anzeige, Maus
und die integrierten Kampagnen Vorrang. Better Bangs kommt zuerst als
separater Inhaltskandidat dran. Das ModDB-ZIP des Autors entsprach der
veröffentlichten Größe und MD5-Prüfsumme. Es enthält eine Installationsnotiz
und ein PK3 mit 26 WAV-Dateien unter `sound/weapons/`. Der statische
Abgleich fand passende Pfade im Basisspiel und in United Fronts sowie
Sound-Referenzen in allen vier Profilen. Als Nächstes kommen die tatsächliche
Wiedergabe für eigene und entfernte Spieler und der Lautstärkevergleich.
Das ZIP enthält keine Bestimmungen zur Weitergabe. Beyond Rostov und
Market Garden wurden als erste Abschnitte für die zusätzliche Koop-Abnahme
innerhalb von United Fronts ausgewählt.
[Better Bangs file / Datei](https://www.moddb.com/mods/better-bangs-gun-sound-replacement/downloads/better-bangs) ·
[Archive inventory / Archivinventar](../run/qa-better-bangs-run1/evidence/archive-inventory.json) ·
[Static asset and alias overlap / Statische Soundpfade und -referenzen](../run/qa-better-bangs-run1/evidence/audio-and-campaign-overlap.json)

**United Fronts packaged mission checks.** In candidate 13, a Linux/Wine
host rendered Beyond Rostov's `kuban1`. A second Linux/Wine instance found the
host over IPv4 UDP loopback but stayed in the menu through the 150-second join window.
The host reported incomplete native model/weapon resources during bootstrap.
Both game processes exited cleanly and the temporary installations were removed.
The diagnostic build found an authored backslash in the halftrack model's
native config string. The archive contains the canonical slash form. The source
fix normalizes native engine names before resource export and renderer cache
comparison. The received manifest's validation still requires canonical paths.
The cross-build and the renderer and manifest regression tests passed. The
original core also timed out on Market Garden's `grave`. With corrected core
`1809acaa` on both Linux/Wine instances, the guest joined `kuban1` in 15.55
seconds and `grave` in 17.33 seconds. Both players rendered the same map,
all four processes exited cleanly, and both temporary installations were
removed. These were two-player local late-join checks. Rebuild the Windows
and Linux packages with this fix for cross-platform and campaign progression
acceptance. The first credits run recorded both players together in the UO credits.
The test driver exited with status 143 before the transition was observed. The
remaining Windows game exited cleanly during recovery, and the temporary Wine
prefix and QEMU loopback forward were removed. The retry succeeded with a
Windows 11 QEMU host and a Linux/Wine guest over the local QEMU UDP forward.
The UO credits ended naturally 593.6 seconds after the observed Windows game
start. Both players automatically resumed in United Fronts `intro` 24.2 seconds
later. All four game process
exits were clean. The temporary Wine prefix and the QEMU forward were removed. /

**United-Fronts-Missionen im Pakettest.** In Kandidat 13 lud der Linux/Wine-Host
`kuban1` aus Beyond Rostov. Der zweite Linux/Wine-Prozess fand den Host über
IPv4-UDP-Loopback, blieb aber 150 Sekunden bis zum Zeitlimit im Menü.
Der Host meldete beim Beitritt unvollständige native Modell- und Waffenressourcen.
Beide Spielprozesse wurden sauber beendet und die temporären Installationen
entfernt. Der Diagnose-Build fand einen Backslash im Modellpfad des
Halbkettenfahrzeugs, den die Engine so meldet. Das Archiv enthält denselben
Pfad mit Schrägstrich. Die Korrektur normalisiert die nativen Modellnamen
beim Ressourcenexport und beim Vergleich mit dem Renderer-Cache. Für empfangene
Manifeste gelten weiterhin die kanonischen Pfade. Der Cross-Build und die
Regressionstests für Renderer und Manifest bestanden. Mit dem bisherigen
Spielkern lief auch der Beitritt zu `grave` aus Market Garden ins Zeitlimit.
Mit dem korrigierten Kern `1809acaa` auf beiden Linux/Wine-Instanzen gelang
der Beitritt auf `kuban1` in 15,55 Sekunden und auf `grave` in 17,33 Sekunden.
Beide Spieler renderten jeweils dieselbe Karte. Alle vier Prozesse wurden
sauber beendet und die temporären Installationen entfernt. Die Läufe
prüften lokalen späteren Beitritt mit zwei Spielern. Anschließend die
Windows- und Linux-Pakete mit der Korrektur bauen und plattformübergreifend
sowie beim Kampagnenfortschritt prüfen. Im ersten Abspannlauf waren beide
Spieler gemeinsam im UO-Abspann. Der Testtreiber endete vor dem beobachteten
Wechsel mit Status 143. Bei der Wiederherstellung wurde das verbleibende
Windows-Spiel sauber beendet. Wine-Präfix und lokale QEMU-Portweiterleitung
wurden entfernt. Der Wiederholungslauf mit Windows 11 in QEMU als Host und
Linux/Wine als Gast bestand über die lokale QEMU-UDP-Weiterleitung. Der
UO-Abspann endete 593,6 Sekunden nach dem beobachteten Windows-Spielstart.
Beide Spieler waren 24,2 Sekunden später automatisch wieder in United Fronts
`intro` zusammen. Alle vier
Spielprozesse wurden sauber beendet. Das temporäre Wine-Präfix und die
QEMU-Weiterleitung wurden entfernt.
[Original kuban1 check / kuban1 mit bisherigem Kern](../run/qa-uf-campaigns064-run1/evidence/result.json) ·
[Original grave check / grave mit bisherigem Kern](../run/qa-uf-campaigns064-run2/evidence/result.json) ·
[Patched kuban1 / kuban1 mit Korrektur](../run/qa-uf-resource064-run2/evidence/result.json) ·
[Patched grave / grave mit Korrektur](../run/qa-uf-resource064-run3/evidence/result.json) ·
[Model path diagnosis / Diagnose des Modellpfads](../run/qa-uf-resource064-run1/evidence/kuban1-host-kuban1-host-codcoop.log) ·
[Regression tests / Regressionstests](../run/qa-uf-resource064-run2/evidence/unit-tests.log) ·
[Interrupted credits test / Unterbrochener Abspanntest](../run/qa-mainline064-run13/evidence/windows-host-credits/mixed-credits-reconnect.json) ·
[Successful credits retry / Erfolgreicher Abspann-Wiederholungslauf](../run/qa-mainline064-run13/evidence/windows-host-credits-retry/mixed-credits-reconnect.json)

**Candidate 14 archive acceptance.** The Windows ZIP and Linux AppImage use
the exact core `1809acaa` from both successful local map checks. Per-platform
runtime locks differ from candidate 13 only at the core digest. The Windows
setup executable was rebuilt with that core. The Linux package uses the
verified candidate 13 setup executable and a fresh payload inventory. All
three archive checksums passed. The extracted Linux setup opened at 720 × 580
pixels in English at 100% and 1440 × 1160 in German at 200% on private Xvfb.
The Linux setup ABI scan passed for 389 ELF files at the glibc 2.35 limit.
Installation and cross-platform gameplay checks are separate. /

**Archivabnahme für Kandidat 14.** Das Windows-ZIP und das Linux-AppImage
enthalten exakt den Spielkern `1809acaa` aus den beiden erfolgreichen lokalen
Kartentests. In der festgelegten Dateiliste der jeweiligen Plattform änderte
sich gegenüber Kandidat 13 nur die Prüfsumme des Spielkerns. Die Windows-Setup-EXE
wurde mit diesem Kern neu gebaut. Das Linux-Paket nutzt das geprüfte Setup aus
Kandidat 13 und eine aktualisierte Paketdateiliste. Alle drei Archivprüfsummen
stimmen. Das aus dem Linux-Paket extrahierte Setup öffnete auf einem privaten
Xvfb-Display bei 100 % mit 720 × 580 Pixeln auf Englisch und bei 200 % mit
1440 × 1160 Pixeln auf Deutsch. Die ABI-Prüfung von 389 ELF-Dateien bestand
mit glibc 2.35 als Obergrenze. Installation und plattformübergreifendes Spiel
werden separat geprüft.
[Package inventory / Paketdateien](../run/qa-mainline064-run14/evidence/package-content.json) ·
[Archive checksums / Archivprüfsummen](../run/qa-mainline064-run14/installers/SHA256SUMS) ·
[Packaged Linux setup scaling / Skalierung des paketierten Linux-Setups](../run/qa-mainline064-run14/evidence/linux-setup-frozen-scaling.json)

**Candidate 14 installation and Market Garden finding.** The Windows 11
QEMU and Linux AppImage repairs passed with eight and eleven preserved config
and save hashes respectively. The launcher shortcuts passed on both systems.
In the mixed test over the local QEMU UDP forward, the packaged Windows host
loaded `grave`. Linux automatically selected United Fronts and verified the host resource manifest.
It then showed `Hunk_AllocAlign failed` while loading the map. The console
reported a 128 MiB game memory pool. The successful local map tests had used
256 MiB explicitly. The existing 512 MiB launcher setting for Windows software
OpenGL is now applied to United Fronts on both systems. The launch and session
unit tests passed. In the follow-up, the packaged Windows 11 QEMU host and
the Linux/Wine guest using the corrected source launcher both rendered
`grave`, with the host reporting two active players. The Linux game
reported 512 MiB and all three game process exits were clean. Candidate 15
uses freshly built launchers on both platforms. Its archive and installed
runtime checks remain separate. /

**Installation und Market-Garden-Befund für Kandidat 14.** Die Reparatur in
Windows 11 unter QEMU und aus dem Linux-AppImage bestand. Acht Konfigurations-
und Spielstandsdateien unter Windows und elf unter Linux behielten ihre
Prüfsummen. Die Launcher-Verknüpfungen stimmten auf beiden Systemen. Der
Windows-Host lud `grave` im gemischten Test mit lokaler QEMU-UDP-Weiterleitung.
Linux wählte
automatisch United Fronts und prüfte das Ressourcenmanifest des Hosts. Beim
Kartenladen erschien dann `Hunk_AllocAlign failed`. Laut Konsole standen dem
Spiel 128 MiB zur Verfügung. Die erfolgreichen lokalen Kartentests hatten
explizit 256 MiB genutzt. Der bisherige Launcher-Wert von 512 MiB für Windows
mit Software-OpenGL gilt jetzt für United Fronts auf beiden Systemen.
Die Unit-Tests für Start und Sitzung bestanden. Im gemischten Gegenlauf
renderten der paketierte Windows-11-Host in QEMU und der Linux/Wine-Gast
mit dem korrigierten Launcher aus dem Quellcode beide `grave`. Der Host
meldete zwei aktive Spieler, Linux bestätigte 512 MiB und alle drei
Spielprozesse wurden sauber beendet. Kandidat 15 nutzt neu gebaute
Launcher auf beiden Plattformen. Archivprüfung und Laufzeittest mit den
installierten Paketen stehen separat an.
[Windows repair / Windows-Reparatur](../run/qa-mainline064-run14/evidence/windows-update-result.json) ·
[Linux repair / Linux-Reparatur](../run/qa-mainline064-run14/evidence/linux-update-result.json) ·
[Linux log excerpts / Linux-Protokollauszüge](../run/qa-mainline064-run14/evidence/windows-host-late-join/linux-guest-failure-observation.log) ·
[Linux game error / Linux-Spieldialog](../run/qa-mainline064-run14/evidence/windows-host-late-join/linux-guest-stall.png) ·
[Mixed test / Gemischter Test](../run/qa-mainline064-run14/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Source fix retest / Gegenlauf mit korrigiertem Launcher aus dem Quellcode](../run/qa-mainline064-run14/evidence/windows-host-hunk-proof/mixed-package-late-join.json)

**Launcher scaling on a small work area.** The built Linux candidate 15
launcher at 200% scaled a 740 × 650 logical window to 1480 × 1300
physical pixels on a private 1366 × 768 Xvfb screen, hiding the launch
actions below the display. The launcher now bounds its initial size by the
screen's available logical work area and leaves the central form scrollable.
The source retest showed a 1318 × 704 window with the action bar visible
at 200%. At 100%, both the 1366 × 768 German and 1920 × 1080 English
checks retained 740 × 650. All 39 Qt launcher tests passed. Candidate 16
includes this change and aligns the embedded setup README with the combined
campaign workflow. Windows and exact-package scaling still need runtime checks. /

**Launcher-Skalierung auf kleinem Arbeitsbereich.** Der gebaute Linux-Launcher
aus Kandidat 15 skalierte bei 200 % das Fenster von 740 × 650 logischen
Einheiten auf 1480 × 1300 Bildpunkte. Auf dem privaten Xvfb-Display mit
1366 × 768 lagen die Startaktionen außerhalb der Anzeige. Der Launcher
begrenzt seine Anfangsgröße jetzt am verfügbaren logischen Arbeitsbereich.
Der mittlere Bereich lässt sich scrollen. Die Quellstandprüfung zeigte bei
200 % ein Fenster mit 1318 × 704 Pixeln und sichtbarer Aktionsleiste.
Bei 100 % blieben die Fenster auf Deutsch bei 1366 × 768 und auf Englisch
bei 1920 × 1080 jeweils 740 × 650 Pixel groß. Alle 39 Qt-Launchertests
bestanden. Kandidat 16 enthält diese Änderung und passt die eingebettete
Setup-README an den Ablauf der gemeinsamen Kampagne an. Die Laufzeitprüfung
unter Windows und mit den neuen Paketen steht aus.
[Scaling comparison / Skalierungsvergleich](../run/qa-launcher-scaling064-run1/evidence/result.json) ·
[German at 200% / Deutsch bei 200 %](../run/qa-launcher-scaling064-run1/evidence/fixed-source/1366x768-2-de.png)

**Candidate 15 installed cross-platform acceptance.** Both archives passed
their exact runtime inventories. Windows 11 QEMU repair preserved nine
config/save hashes and Linux AppImage repair preserved eleven. Both installed
launchers were used in the mixed tests. Windows hosted Market Garden
`grave` over the local QEMU UDP forward and Linux joined after 74.9 seconds.
Linux hosted Beyond Rostov `kuban1` and the Windows guest joined through
local QEMU user-mode NAT after 50.9 seconds. In both cases the guest started
with SP Improved and selected the host's chapter automatically. The game
exits and temporary prefix cleanup passed. Campaign progression, WAN and
Steam still have their own acceptance. /

**Plattformübergreifende Abnahme des installierten Kandidaten 15.** Beide
Archive bestanden den exakten Dateiabgleich. Die Reparatur unter Windows 11
in QEMU erhielt neun Prüfsummen von Einstellungen und Spielständen.
Die Reparatur aus dem Linux-AppImage erhielt elf. Windows hostete
Market Garden `grave` über die lokale QEMU-UDP-Weiterleitung. Linux trat
nach 74,9 Sekunden bei. Linux hostete Beyond Rostov `kuban1`. Windows trat
nach 50,9 Sekunden über die lokale QEMU-NAT-Verbindung bei. Beide Gäste
starteten in SP Improved und wählten den Abschnitt des Hosts automatisch.
Alle Spielprozesse endeten sauber. Die temporären Präfixe wurden entfernt.
Kampagnenfortschritt, WAN und Steam brauchen ihre eigene Abnahme.
[Windows host, Linux guest / Windows-Host, Linux-Gast](../run/qa-mainline064-run15/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Linux host, Windows guest / Linux-Host, Windows-Gast](../run/qa-mainline064-run15/evidence/late-join-mixed/mixed-package-late-join.json)

**Linux setup scaling.** Candidate 15's extracted setup also exceeded the
1366 × 768 private display at 200%. It opened at 1440 × 1160 pixels. The
modified Linux setup scrolls each page above persistent navigation and fits
the available work area. Under private Xvfb, the corrected source fit in
1318 × 704 physical pixels and showed the German Continue and Install
actions on the first two pages. The English 100% control retained 720 × 580.
The geometry test used a synthetic game folder and stopped before installation.
In the candidate 16 AppImage, the extracted setup also fit in 1318 × 704.
Selecting Continue opened the settings page with Back and Install visible. /

**Skalierung des Linux-Setups.** Bei 200 % passte auch das aus Kandidat 15
extrahierte Linux-Setup mit 1440 × 1160 Pixeln nicht auf den privaten
1366 × 768-Bildschirm. Das korrigierte Setup begrenzt die Fenstergröße und
zeigt die Navigation unter der jeweils scrollbar eingerichteten Seite. Unter privatem
Xvfb passte der Quellstand bei 200 % in 1318 × 704 Pixel und zeigte
„Weiter“ und „Installieren“ auf den ersten beiden Seiten. Das englische
Fenster bei 100 % blieb bei 720 × 580 Pixeln. Der Geometrietest nutzte
einen synthetischen Spielordner und endete vor der Installation. Auch das
aus Kandidat 16 extrahierte Setup passte in 1318 × 704 Pixel. Ein Klick auf
„Weiter“ öffnete die Einstellungen mit sichtbaren Knöpfen für „Zurück“ und
„Installieren“.
[German at 200% / Deutsch bei 200 %](../run/qa-launcher-scaling064-run1/evidence/setup-source-de-2.json) ·
[English at 100% / Englisch bei 100 %](../run/qa-launcher-scaling064-run1/evidence/setup-source-en-1.json) ·
[Packaged compact setup / Kompaktes Setup aus dem Paket](../run/qa-mainline064-run16/evidence/linux-setup-compact/result.json)

**Candidate 16 installed checks.** The archives passed exact file and
checksum checks. Both repair installations passed, with nine Windows and
thirteen Linux settings/save hashes preserved. The Windows 11 QEMU host
in `grave` and Linux/Wine host in `kuban1` both accepted the opposite
platform using the installed launcher and automatic chapter selection.
These were local QEMU IPv4 tests. The game processes exited cleanly, the
temporary profiles were removed and the Qt launcher displays passed at
100% and 200%. At 200%, the installed Linux launcher fit in 1318 × 704 of
1366 × 768 on private Xvfb. The native Windows launcher in QEMU fit in
1232 × 688 of a 1280 × 752 work area with the test Qt scaling factor.
In both captures the installation check and campaign action were visible.
This covers startup and the Linux setup's first two compact pages.
Windows installer system DPI and desktop focus require separate tests. /

**Abnahme des installierten Kandidaten 16.** Die vollständigen Datei- und
Prüfsummenabgleiche beider Archive bestanden. Beide Reparaturinstallationen
bestanden. Neun Prüfsummen von Einstellungen und Spielständen unter Windows
und dreizehn unter Linux blieben erhalten. Der Windows-11-Host in QEMU auf
`grave` und der Linux/Wine-Host auf `kuban1` akzeptierten jeweils einen
Mitspieler der anderen Plattform mit dem installierten Launcher und
automatischer Kapitelauswahl. Die Tests liefen über lokale QEMU-IPv4-Wege.
Die Spielprozesse endeten sauber und die temporären Profile wurden entfernt.
Beide installierten Launcher bestanden die Fensterprüfung bei 100 % und
200 %. Bei 200 % passte Linux mit 1318 × 704 in das private Xvfb-Display
mit 1366 × 768. Unter Windows in QEMU passte der Launcher mit dem
Qt-Testskalierungsfaktor in 1232 × 688 von 1280 × 752 Pixeln. Die Knöpfe
für Installationsprüfung und Kampagnenstart waren in beiden Aufnahmen
sichtbar. Das belegt den Start der Launcher und die ersten beiden kompakten
Seiten des Linux-Setups. Die System-DPI des Windows-Installers und der
Desktop-Fokus brauchen eigene Tests.
[Windows host / Windows als Host](../run/qa-mainline064-run16/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Linux host / Linux als Host](../run/qa-mainline064-run16/evidence/late-join-mixed/mixed-package-late-join.json) ·
[Native Windows launcher / Nativer Windows-Launcher bei 200 %](../run/qa-mainline064-run16/evidence/windows-launcher-scaling/de-2.png) ·
[Linux launcher / Linux-Launcher bei 200 %](../run/qa-mainline064-run16/evidence/linux-launcher-scaling/1366x768-2-de.png) ·
[Python test log / Python-Testprotokoll](../run/qa-mainline064-run16/evidence/current-source-tests.log)

**Windows setup on a compact, high-DPI display.** The candidate 17 setup
placed its primary action below a private 1366 × 768 desktop at 192 DPI in
a Win32/Wine test. The corrected setup fits the dialog to the monitor work
area when necessary. At 96 DPI the original bounds still matched. At
192 DPI the window measured 990 × 744 and the primary action was visible.
With a test installation selected at 192 DPI, clicking Next opened the
settings page with the name and resolution fields and the Back and Install
buttons visible in English and German. The resolution list opened in the
German layout. Three invalid names were rejected with examples and focus
returned to the name field. The test ended before installation and cleaned
up its temporary Wine prefix. A system-DPI check on native Windows remains
open. Candidate 18 uses this setup and reuses the byte-identical Linux
AppImage from candidate 17. The candidate 18 archive inventory and SHA-256
checks passed. Its installed-package checks started after candidate 17 released the
shared test fixtures. /

**Windows-Setup auf kleinem Bildschirm mit hoher Skalierung.** Das Setup
aus Kandidat 17 platzierte die Hauptaktion bei 192 DPI im Win32/Wine-Test
unterhalb des privaten Desktops mit 1366 × 768 Pixeln. Das korrigierte Setup
passt den Dialog bei Bedarf an die verfügbare Bildschirmfläche an. Bei
96 DPI stimmten die ursprünglichen Abmessungen weiterhin überein. Bei
192 DPI war das Fenster 990 × 744 Pixel groß und die Hauptaktion sichtbar.
Mit ausgewählter Testinstallation öffnete „Weiter“ bei 192 DPI die
Einstellungen. Namens- und Auflösungsfeld sowie „Zurück“ und „Installieren“
waren auf Deutsch und Englisch sichtbar. Die Auflösungsliste ließ sich im
deutschen Layout öffnen. Bei drei ungültigen Namen zeigte das Setup Beispiele
und setzte den Fokus zurück in das Namensfeld. Der Test endete vor der
Installation und entfernte sein temporäres Wine-Präfix. Die Prüfung der
Systemskalierung unter nativem Windows steht aus. Kandidat 18 verwendet
dieses Setup und das bytegleiche Linux-AppImage aus Kandidat 17. Dateiinventar
und SHA-256-Prüfsummen von Kandidat 18 wurden erfolgreich geprüft. Die
Tests mit installierten Paketen begannen nach Abschluss von Kandidat 17
in denselben Testinstallationen.
[Baseline / Ausgangszustand](../run/qa-win-setup-dpi064-run1/evidence/result-candidate17-192.json) ·
[Fixed initial dialog / Korrigierter Startdialog](../run/qa-win-setup-dpi064-run2/evidence/result-fixed-192.json) ·
[English settings](../run/qa-win-setup-dpi064-run2/evidence/setup-validated-settings-192.png) ·
[Deutsche Einstellungen](../run/qa-win-setup-dpi064-run2/evidence/setup-validated-settings-192-de.png) ·
[Validation log / Prüfprotokoll](../run/qa-win-setup-dpi064-run2/evidence/name-validation-validated-settings-192.log) ·
[Candidate 18 archive inventory / Archivinventar](../run/qa-mainline064-run18/evidence/package-content.json) ·
[Candidate 18 checksums / Prüfsummen](../run/qa-mainline064-run18/installers/SHA256SUMS)

**Installed candidate 17.** The Windows 11 QEMU and Linux repairs passed
using the packaged Steam name-conversion core. Windows preserved nine
configuration and save hashes, Linux preserved thirteen, and both shortcut
checks passed. A Linux/Wine guest joined a Windows host on `grave` and a
Windows guest joined a Linux/Wine host on `kuban1`. Both guests started in
SP Improved, opened United Fronts automatically and joined an active game
over local QEMU UDP paths. All game processes exited normally and the
temporary game-test state was removed. Candidate 18 has started its own
installed-package check with the corrected Windows setup. /

**Installierter Kandidat 17.** Die Reparatur unter Windows 11 in QEMU und
unter Linux bestand mit dem paketierten Spielkern samt Steam-Namenskorrektur.
Unter Windows blieben neun Prüfsummen von Einstellungen und Spielständen
erhalten, unter Linux dreizehn. Beide Verknüpfungsprüfungen bestanden.
Linux/Wine trat dem Windows-Host auf `grave` bei und Windows dem Linux/Wine-Host
auf `kuban1`. Beide Gäste starteten in SP Improved, öffneten automatisch
United Fronts und traten dem laufenden Spiel über lokale QEMU-UDP-Wege bei.
Alle Spielprozesse endeten regulär. Die temporären Spieltestdaten wurden
entfernt. Der nachfolgende Block erfasst die Prüfung von Kandidat 18 mit dem
korrigierten Windows-Setup.
[Windows repair / Windows-Reparatur](../run/qa-mainline064-run17/evidence/windows-update-result.json) ·
[Linux repair / Linux-Reparatur](../run/qa-mainline064-run17/evidence/linux-update-result.json) ·
[Windows host / Windows als Host](../run/qa-mainline064-run17/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Linux host / Linux als Host](../run/qa-mainline064-run17/evidence/late-join-mixed/mixed-package-late-join.json)

**Candidate 18 repair and gameplay driver restart.** The packaged Windows
setup and unchanged Linux AppImage both passed repair and shortcut checks.
Nine Windows and thirteen Linux configuration and save hashes were preserved.
The first gameplay job stopped during driver staging because a local evidence
directory was missing. It had already transferred and parsed the Windows
host script and had not launched a game. The corrected drivers create their
evidence directories before staging, verify the saved script and report the
candidate number. The isolated gameplay job resumed from the successful
repairs. /

**Reparatur und Neustart des Spieltests für Kandidat 18.** Das paketierte
Windows-Setup und das unveränderte Linux-AppImage bestanden die Reparatur
und die Prüfung der Verknüpfungen. Neun Prüfsummen für Einstellungen und
Spielstände unter Windows und dreizehn unter Linux blieben erhalten. Der
erste Spieltest endete während der Vorbereitung des Testtreibers, weil
lokal ein Nachweisordner fehlte. Das Windows-Host-Skript war bereits
übertragen und auf Syntax geprüft. Ein Spiel war noch nicht gestartet.
Die korrigierten Treiber legen den Nachweisordner vor der Vorbereitung an,
prüfen das übertragene Skript und erfassen die richtige Kandidatennummer.
Der isolierte Spieltest setzt auf den erfolgreichen Reparaturen auf.
[Windows repair / Windows-Reparatur](../run/qa-mainline064-run18/evidence/windows-update-result.json) ·
[Linux repair / Linux-Reparatur](../run/qa-mainline064-run18/evidence/linux-update-result.json) ·
[First test job log / Protokoll des ersten Testlaufs](../run/qa-mainline064-run18/evidence/first-installed-test-driver.log)

**Candidate 18 reciprocal gameplay.** The resumed installed-package job
passed both directions. Windows 11 in QEMU hosted `grave` over the local
UDP forward. Linux/Wine hosted `kuban1` over the QEMU user-mode NAT path.
On each run the guest started in SP Improved, automatically reopened in
United Fronts and joined the running host. All six game processes exited
normally and temporary profiles were removed. These runs cover two-player
local UDP, automatic selection when joining a running chapter and process
shutdown. Live external transports and the complete campaign progression
have separate acceptance criteria. /

**Spieltest in beiden Richtungen mit Kandidat 18.** Der fortgesetzte
Pakettest bestand in beiden Richtungen. Windows 11 in QEMU hostete `grave`
über die lokale UDP-Weiterleitung. Linux/Wine hostete `kuban1` über
QEMU-NAT. Beide Gäste starteten in SP Improved, öffneten automatisch
United Fronts und traten dem laufenden Host bei. Alle sechs Spielprozesse
endeten regulär. Die temporären Profile wurden entfernt. Die Läufe decken
lokales UDP mit zwei Spielern, die automatische Kapitelauswahl beim
Beitritt und das Spielende ab. Verbindungen über getrennte Anschlüsse
und der vollständige Kampagnenverlauf haben eigene Abnahmekriterien.
[Windows host / Windows als Host](../run/qa-mainline064-run18/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Linux host / Linux als Host](../run/qa-mainline064-run18/evidence/late-join-mixed/mixed-package-late-join.json)

**Steam player names.** The CoD1/UO Steam display conversion now validates
UTF-8 before mapping it to the engine's single-byte display. Printable ASCII
and Latin-1 glyphs are retained. Unsupported parts are omitted, and a wholly
unsupported or invalid Steam name falls back to the configured name for the local player. If that is unavailable, or for a remote host
whose Steam name cannot be shown, it uses the existing role label. Steam IDs, lobby
serialization and the 31-byte display limit are unchanged. The native lobby
test under Wine covered accents, an intentional question mark, mixed
unsupported characters, malformed UTF-8 and control filtering.
Two actual game instances under Wine with the QA Steam stub returned the
same lobby values, `Jäger` for a Japanese-only persona with that configured
name and `François` for a guest persona with an extra unsupported star.
The first observer failed to extract both names from the console dump and
reported an assertion. The retained native logs verify the values
independently, and both game processes exited cleanly. The corrected observer retest verified both lobby rosters and clean
exits. Candidate 17 rebuilds both packages with this exact core. Live Steam
accounts and in-mission glyphs still need acceptance. /

**Steam-Spielernamen.** Die Namenskonvertierung für CoD1/UO prüft UTF-8,
bevor sie Namen auf den Einbyte-Zeichensatz der Engine abbildet. Druckbare
ASCII- und Latin-1-Zeichen bleiben erhalten. Nicht darstellbare Teile
entfallen. Bei einem ganz undarstellbaren oder ungültigen Steam-Namen
wird der eingestellte Name angezeigt, andernfalls greift die vorhandene
Rollenbezeichnung. Steam-IDs, das Lobby-Paketformat und die Grenze von
31 Byte für die Anzeige bleiben erhalten. Der native Lobby-Test unter
Wine prüfte Akzente, ein absichtliches Fragezeichen, gemischte Zeichen,
ungültiges UTF-8 und gefilterte Steuerzeichen.
Zwei echte Spielinstanzen unter Wine mit der Steam-Testbibliothek meldeten
dieselben Lobby-Namen. Das japanische Profil nutzte den eingestellten Namen
`Jäger`. Beim Gast blieb von `François ★` der darstellbare Name `François`.
Der erste Testtreiber konnte die Namen aus dem Konsolendump nicht auslesen.
Die gesicherten nativen Konsolenausgaben belegen die Werte separat. Beide
Spiele endeten sauber. Der Gegenlauf mit korrigierter Auswertung bestätigte
beide Lobby-Listen und saubere Spielenden. Kandidat 17 baut beide Pakete
mit diesem geprüften Spielkern neu. Echte Steam-Konten und die Darstellung
in Missionen bleiben separat abzunehmen.
[Native unit check / Nativer Einzeltest](../run/qa-steam-name064-run1/evidence/lobbytest-literal.log) ·
[Paired lobby cvars / Lobby-Werte beider Spieler](../run/qa-steam-name064-run1/evidence/verified-lobby-name-values.json) ·
[First test driver outcome / Erster Testtreiber](../run/qa-steam-name064-run1/evidence/result.json) ·
[Retest with corrected observer / Gegenlauf mit korrigierter Auswertung](../run/qa-steam-name064-run2/evidence/result.json)

**Additional mod candidates / Weitere Mod-Kandidaten.** The Nexus Mods, ModDB
and GameBanana Call of Duty catalogs were reviewed. These are design and
integration candidates. CoDCoop already stages SP Improved and United Fronts
and pins two small visual patches. The existing combined campaign is the
baseline for comparison. /

Die Call-of-Duty-Kataloge von Nexus Mods, ModDB und GameBanana wurden gesichtet.
Die folgenden Einträge sind Kandidaten zur Prüfung. CoDCoop integriert bereits
SP Improved, United Fronts und zwei gezielt geprüfte visuelle Patches.
Die bestehende gemeinsame Kampagne ist der Vergleichsstand.

- **Priority / Vorrang:** Use the Simple Resolution Patcher's workflow as a
  reference. Its author documents automatic aspect/FOV and Windows DPI
  configuration for CoD and UO. Adapt the relevant behavior to our existing
  launcher, keeping each player's own settings. Test switching back to the
  desktop and compare HUD/menu at 4:3, 16:9 and ultrawide.
  / Den Ablauf des Simple Resolution Patcher als Vorlage nutzen. Der Autor
  beschreibt automatische Seitenverhältnis-/Sichtfeld-Konfiguration und
  Windows-DPI für CoD und UO. Geeignetes Verhalten in den bestehenden Launcher
  übernehmen. Jeder Spieler behält seine Einstellungen. Rückkehr zum Desktop,
  HUD und Menüs in 4:3, 16:9 und Ultrawide prüfen.
  [Simple Resolution Patcher](https://www.nexusmods.com/callofduty/mods/1688)
- **First bundled-content evaluation / Erster Kandidat zum Mitliefern:** Better
  Bangs is described as a base-weapon sound replacement. Inspect the files
  and distribution terms. If it is an audio-only overlay, test equivalent
  local and remote weapon sounds and mixing across chapters.
  / Better Bangs wird als Austausch der Original-Waffensounds beschrieben.
  Dateiinhalte und Weitergabe prüfen. Wenn das Paket ausschließlich Audio
  ersetzt, Schussgeräusche für eigene und entfernte Spieler sowie die Mischung
  in allen Kampagnenabschnitten testen.
  [Better Bangs](https://www.moddb.com/mods/better-bangs-gun-sound-replacement)
- **Visual evaluation / Grafikprüfung:** HD Texture Enhancement uses 4×
  upscaling. Trial a small reviewed texture subset and compare 32-bit
  memory headroom, image quality and loading behavior on both platforms
  before considering a larger overlay.
  / HD Texture Enhancement skaliert Texturen auf das Vierfache. Zuerst eine
  kleine geprüfte Auswahl unter Windows und Linux vergleichen. Bildqualität,
  Ladeverhalten und Speicherreserve der 32-Bit-Engine messen.
  [HD Texture Enhancement](https://www.nexusmods.com/callofduty/mods/1669)
- **Co-op feature idea / Idee für ein Koop-Feature:** Achievements is a
  reference for our own group milestones. The original warns that old saves may not
  track progress. Design progress around confirmed host mission completion
  and stable player IDs. Test reconnect and checkpoint replay for duplicates.
  / Der Achievements-Mod ist eine Vorlage für eine eigene Umsetzung gemeinsamer Meilensteine.
  Der Autor warnt vor Lücken bei alten Spielständen. Fortschritt an den
  bestätigten Missionsabschluss des Hosts und die Spielerkennung binden.
  Wiederbeitritt und Checkpoint auf doppelte Vergabe testen.
  [Achievements](https://www.nexusmods.com/callofduty/mods/1694)
- **Campaigns / Kampagnen:** Candidate 13 already contains nine Operation
  Market Garden maps and the five Beyond Rostov missions with intro/outro,
  all inside United Fronts. Prioritize verifying these in the integrated
  campaign. RUSSIAN MOD changes mission scripts and faction roles. Its
  checked ModDB file list did not contain a download. Campaign acceptance
  needs two- and four-player checks for triggers, objectives, deaths, saves,
  late joins and mission transitions.
  / Kandidat 13 enthält bereits neun Karten aus Operation Market Garden und
  die fünf Beyond-Rostov-Missionen samt Intro und Outro, jeweils in United
  Fronts. Zuerst diese Abschnitte in der integrierten Kampagne abnehmen.
  RUSSIAN MOD tauscht Rollen und Missionsskripte. Beim Abruf war auf ModDB
  kein Download gelistet. Die Kampagnenabnahme prüft Trigger, Ziele, Tod,
  Spielstände, späteren Beitritt und Missionswechsel mit zwei und vier Spielern.
  [Package maps / Karten im Paket](../run/qa-mainline064-run13/evidence/embedded-campaign-maps.json) ·
  [United Fronts credits](https://www.moddb.com/mods/call-of-duty-united-fronts/downloads/united-fronts-11) ·
  [RUSSIAN MOD](https://www.moddb.com/mods/russian-mod)
- **GameBanana:** HOB Border Town is categorized as a Deathmatch map.
  Extra Weapons is described as adding three weapons. Adapting that Deathmatch
  map for a campaign would require new objectives and scripts. A weapon pack would require a verified
  equipment and animation integration. Neither is a priority for the default
  campaign.
  / HOB Border Town ist als Deathmatch-Karte eingeordnet. Extra Weapons
  ergänzt laut Projektseite drei Waffen. Ein Kampagnenumbau dieser
  Deathmatch-Karte bräuchte eigene Ziele und Skripte. Für ein Waffenpaket müssten Ausrüstung und Animationen
  geprüft integriert werden. Beide haben für die Standardkampagne geringe Priorität.
  [HOB Border Town](https://gamebanana.com/mods/145264) ·
  [Extra Weapons](https://gamebanana.com/mods/38129)

**Package candidate 13.** Both frozen launchers completed
with the same source graph, `43ed1ef3`. The package driver rebuilt the native
binaries and verified both staged inventories and launcher capability probes.
It retained known run 12 campaign files through hardlinks and rebuilt the
changed components. The Core produced by the standard build has different
bytes from the earlier isolated late-join test, so that test does not certify
the package Core. Both archives passed full inventory and hash comparison
and the exact Linux setup was checked at 100% and 200% scaling. The source
suite ran 454 cases with 47 skipped. Repair passed on Windows 11/QEMU
and Linux. The installers preserved eight Windows and eleven Linux settings
and save hashes and installed the current launcher shortcuts. In a packaged
late-join run over local QEMU UDP, Linux/Wine already hosted United Fronts
Training and Windows initially opened SP Improved. The Windows worker
recognized the active chapter, restarted once and joined without a manual
chapter choice. The host process stayed active. Both rendered the mission
after 64.1 seconds and all three game processes exited normally. The test
prefix was removed. The first driver attempt read a stale state before the
host process existed. The retry required a fresh state from the new process.
The opposite direction also passed on the same installed package Core.
Windows 11/QEMU hosted United Fronts Training and the Linux/Wine guest
reopened the game once, reaching the same mission in 42.6 seconds over
loopback UDP. All three processes stopped normally and the private prefix
and temporary QEMU UDP forwarding were removed. /

**Paketkandidat 13.** Beide gebündelten Launcher wurden
mit demselben Quellstand `43ed1ef3` gebaut. Der Paketlauf hat die nativen
Binärdateien neu gebaut und beide vorbereiteten Paketinventare und
Launcher-Fähigkeiten geprüft. Er behielt geprüfte Kampagnendateien aus Lauf
12 per Hardlink und baute die geänderten Bestandteile neu. Der Core aus dem
Standardbuild unterscheidet sich byteweise vom früheren isolierten Spieltest
zum späteren Beitritt. Deshalb gilt dessen Ergebnis nur für den damals
getesteten Core. Bei beiden Archiven stimmen die kompletten Dateiinventare
und Prüfsummen. Der exakte Linux-Installer wurde bei 100 % und 200 %
Skalierung geprüft. Die Quellcode-Tests umfassten 454 Fälle, davon wurden 47
übersprungen. Die Reparatur aus den Paketen war unter Windows 11/QEMU und
Linux erfolgreich. Sie erhielt acht Windows- und elf Linux-Prüfsummen von
Einstellungen und Spielständen und installierte die aktuellen Verknüpfungen.
Beim späteren Beitritt über lokales QEMU-UDP hostete Linux/Wine bereits
United Fronts Training. Windows öffnete zuerst SP Improved, erkannte den
laufenden Abschnitt, startete das Spiel einmal neu und trat ohne manuelle
Abschnittswahl bei. Der Hostprozess blieb dabei aktiv. Beide Spiele zeigten
die Mission nach 64,1 Sekunden. Alle drei Spielprozesse endeten regulär.
Der temporäre Wine-Prefix wurde entfernt. Der erste Testtreiber las einen
alten Zustand, bevor der Hostprozess lief. Der Wiederholungstest prüfte
einen frischen Zustand des neuen Prozesses.
Die Gegenrichtung bestand mit demselben installierten Paket-Core. Windows
11/QEMU hostete United Fronts Training. Linux/Wine öffnete das Spiel einmal
neu und erreichte dieselbe Mission nach 42,6 Sekunden über lokales UDP.
Alle drei Prozesse endeten regulär. Der private Wine-Prefix und die
temporäre QEMU-UDP-Weiterleitung wurden entfernt.
[Source checksums / Quellprüfsummen](../run/qa-mainline064-run13/evidence/source.sha256) ·
[Frozen launcher and staged package checks / Launcher- und Staging-Prüfungen](../run/qa-mainline064-run13/evidence/staged-pair.json) ·
[Core comparison / Core-Abgleich](../run/qa-mainline064-run13/evidence/core-live-comparison.txt) ·
[Archive inventories / Archivinventare](../run/qa-mainline064-run13/evidence/package-content.json) ·
[Source regression / Quellstandtests](../run/qa-mainline064-run13/evidence/full-python-regression.log) ·
[Windows repair / Windows-Reparatur](../run/qa-mainline064-run13/evidence/windows-update-result.json) ·
[Linux repair / Linux-Reparatur](../run/qa-mainline064-run13/evidence/linux-update-result.json) ·
[Linux host, Windows guest / Linux-Host, Windows-Gast](../run/qa-mainline064-run13/evidence/late-join-mixed/mixed-package-late-join.json) ·
[Windows host, Linux guest / Windows-Host, Linux-Gast](../run/qa-mainline064-run13/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[First driver attempt / Erster Testtreiberlauf](../run/qa-mainline064-run13/evidence/late-join-mixed-stale-state-attempt/mixed-package-late-join.json)

**Current package checks.** Run 10 passed all three artifact checksum checks
and byte-level inventory checks against the runtime locks. The inventories
contain 554 locked Linux files and 393 locked Windows files, with 136
shared files that have identical hashes. Each package also contains one
approved localization outside its lock. The Linux setup inside the AppImage
matched the executable used for the scaling checks. The packaged Linux
setup backend rejected an invalid player name before installation and
preserved the existing profile byte for byte.
Linux package repair passed in the owned fixture. All four campaign
variants verified, the five existing configuration and save file hashes
matched, and the isolated application menu contained one CoDCoop entry
with the correct target. Repair in the Windows 11 VM also passed. Eight
existing configuration and save file hashes matched. One Start-menu entry
and the game-folder shortcut both pointed to the installed launcher. The
repaired Windows and Linux launchers reported the same source graph and
all four campaign fingerprints. Both players loaded the credits map over
QEMU loopback UDP with Windows hosting. The credits completion event was
observed 623 seconds after Windows game launch. Both launchers restarted and resumed
automatically. Both players reached United Fronts Intro 24.1 seconds
after the observed completion event. All four game processes exited normally.
The memory trace includes 215 Windows samples over 655.1 seconds.
This result covers the run 10 packages and this host direction. /

**Aktuelle Paketprüfung.** Lauf 10 hat die Prüfsummen aller drei Artefakte
bestätigt und die Dateiinventare auf Byte-Ebene mit den
Laufzeit-Manifesten abgeglichen.
Die Manifeste erfassen 554 Linux-Dateien und 393 Windows-Dateien. Darunter
sind 136 gemeinsame Dateien mit identischen Prüfsummen. Pro Plattform liegt
eine freigegebene Sprachdatei außerhalb des Manifests. Der Linux-Installer
im AppImage stimmte mit der für die Skalierungstests verwendeten Programmdatei
überein. Das Backend des Linux-Installers aus dem Paket wies einen ungültigen
Spielernamen vor der Installation ab und ließ das vorhandene Profil bytegenau
unverändert.
Die Reparatur mit dem Linux-Paket im dafür vorgesehenen Testordner war
erfolgreich. Alle vier Kampagnenvarianten wurden geprüft. Die Prüfsummen
der fünf vorhandenen Konfigurations- und Spielstandsdateien blieben gleich.
Im isolierten Anwendungsmenü gab es genau einen CoDCoop-Eintrag mit dem
korrekten Ziel. Die Reparatur in der Windows-11-VM war ebenfalls erfolgreich.
Die Prüfsummen von acht vorhandenen Konfigurations- und Spielstandsdateien
blieben gleich. Ein Startmenüeintrag und die Verknüpfung im Spielordner
zeigten auf den installierten Launcher. Die reparierten Launcher meldeten
auf Windows und Linux denselben Quellstand und dieselben Prüffingerabdrücke
für alle vier Varianten. Beide Spieler luden die Abspannkarte über die
lokale UDP-Weiterleitung von QEMU, mit Windows als Host. Das Abschlusssignal
des Abspanns wurde 623 Sekunden nach dem beobachteten Windows-Spielstart
erfasst. Beide Launcher starteten das Spiel neu
und setzten die Sitzung automatisch fort. Beide Spieler erreichten das
Intro von United Fronts 24,1 Sekunden nach dem beobachteten Abschlusssignal. Alle vier
Spielprozesse endeten regulär. Die Speicheraufzeichnung umfasst 215
Windows-Messungen über 655,1 Sekunden. Das Ergebnis gilt für die Pakete
aus Lauf 10 und diese Rollenverteilung.
[Package inventories / Paketinventare](../run/qa-mainline064-run10/evidence/package-content.json) ·
[Name preflight / Namensprüfung](../run/qa-mainline064-run10/evidence/linux-packaged-name-preflight.json) ·
[Linux repair / Linux-Reparatur](../run/qa-mainline064-run10/evidence/linux-update-result.json) ·
[Linux shortcut / Linux-Verknüpfung](../run/qa-mainline064-run10/evidence/linux-shortcuts.json) ·
[Windows repair / Windows-Reparatur](../run/qa-mainline064-run10/evidence/windows-update-result.json) ·
[Windows shortcuts / Windows-Verknüpfungen](../run/qa-mainline064-run10/evidence/windows-package-retry-shortcuts.json) ·
[Installed suite comparison / Vergleich der installierten Suiten](../run/qa-mainline064-run10/evidence/updated-install-coherence.json) ·
[Credits and automatic reconnect / Abspann und automatischer Wiederbeitritt](../run/qa-mainline064-run10/evidence/mixed-credits-reconnect.json) ·
[Paired Intro state / Gemeinsamer Stand im Intro](../run/qa-mainline064-run10/evidence/mixed-intro-paired-state.json) ·
[Windows memory samples / Windows-Speichermessungen](../run/qa-mainline064-run10/evidence/mixed-credits-memory-summary.json)

**Windows setup name field.** The exact installer from the run 10 Windows
archive rejected three invalid inputs while editing an existing profile.
The wizard explained the allowed characters with examples and returned focus
to the name field. Setup did not start and the configuration was unchanged
byte for byte. This was a Win32 GUI test under Wine on a private Xvfb display.
The same negative-input check on native Windows is pending. /

**Namensfeld im Windows-Installer.** Der Installer aus dem Windows-Archiv
von Lauf 10 wies drei ungültige Eingaben beim Bearbeiten eines bestehenden
Profils ab. Der Assistent erklärte die erlaubten Zeichen anhand von
Beispielen und setzte den Fokus zurück ins Namensfeld. Die Installation
blieb aus und die Konfiguration blieb bytegenau erhalten. Der Win32-GUI-Test
lief unter Wine auf einer isolierten Xvfb-Anzeige. Derselbe Test mit
ungültigen Eingaben unter nativem Windows steht noch aus.
[Packaged Windows GUI result / GUI-Ergebnis des Windows-Pakets](../run/qa-setup-name-gui-run1/evidence/result.json)

**Package candidates.** Run 11 was staged from the verified run 10
payloads. The runtime delta consists of the Core DLL and the four campaign
menu overlays with the tested host label. All three artifacts built and
passed their checksum checks. The AppImage setup passed the glibc 2.35
ceiling check. The archive inventory check passed for both platforms,
including the hash of the AppImage setup used in the scaling test. Run 12
changes only the Core DLL within the runtime to include the source-tested
player name filter. Its three artifact checksums and both archive
inventories passed. The Linux AppImage repair verified all four campaigns,
retained five configuration and save hashes and restored the correct menu
entry. For the Windows VM repair, the test reconstructed the candidate
suite using unchanged hardlinks and verified files from the current ZIP.
The Windows repair retained eight configuration and save hashes and
verified the canonical shortcuts. With Linux hosting and Windows joining
over local QEMU NAT, both players started in Pathfinder and automatically
reconnected in United Fronts Training 39.8 seconds after the host
requested the change. The installed Core digests matched the candidate
on both platforms. The source regression run covered 453 cases, with 406 passes and
47 skips. /

**Paketkandidaten.** Lauf 11 basiert auf den geprüften Paketdateien
aus Lauf 10. Geändert wurden die Core-DLL und die vier Kampagnenmenüs mit
der getesteten Host-Kennzeichnung. Der Paketbau und die anschließende
Prüfsummenkontrolle waren für alle drei Artefakte erfolgreich. Der
AppImage-Installer liegt innerhalb der Obergrenze von glibc 2.35.
Der Abgleich der Archivdateien war auf beiden Plattformen erfolgreich.
Auch die Prüfsumme des AppImage-Installers aus dem Skalierungstest
stimmte mit dem archivierten Installer überein. Lauf 12 aktualisiert in
der Laufzeit nur die Core-DLL mit dem auf Quellebene geprüften Namensfilter.
Die Prüfsummen aller drei Artefakte und der Abgleich beider Archivinventare
waren erfolgreich. Die AppImage-Reparatur unter Linux bestätigte alle vier
Kampagnen, erhielt fünf Konfigurations- und Spielstandsdateien bytegenau
und stellte den korrekten Menüeintrag wieder her. Für die Reparatur in
der Windows-VM stellte der Test die Suite aus unveränderten Hardlinks und
geprüften Dateien aus dem aktuellen ZIP zusammen. Die Windows-Reparatur
erhielt acht Konfigurations- und Spielstandsdateien und bestätigte die
richtigen Verknüpfungen. Mit Linux als Host und Windows als Gast
starteten beide über das lokale QEMU-NAT in Pathfinder und verbanden
sich 39,8 Sekunden nach der Wechselanforderung automatisch in United
Fronts Training. Beide installierten Core-Prüfsummen stimmten mit dem
Paketkandidaten überein.
Der vollständige Quellstandtest umfasste 453 Fälle. Davon bestanden 406,
47 wurden übersprungen.
[Runtime file changes / Geänderte Laufzeitdateien](../run/qa-mainline064-run11/evidence/lobby-runtime-delta.json) ·
[Package checksums / Paketprüfsummen](../run/qa-mainline064-run11/evidence/package-checksums.log) ·
[AppImage ABI check / ABI-Prüfung des AppImage](../run/qa-mainline064-run11/evidence/linux-setup-abi.json) ·
[Run 11 archive inventories / Archivinventare für Lauf 11](../run/qa-mainline064-run11/evidence/package-content.json) ·
[Run 12 name filter delta / Namensfilter in Lauf 12](../run/qa-mainline064-run12/evidence/name-filter-runtime-delta.json) ·
[Run 12 archive inventories / Archivinventare für Lauf 12](../run/qa-mainline064-run12/evidence/package-content.json) ·
[Run 12 package checksums / Paketprüfsummen für Lauf 12](../run/qa-mainline064-run12/evidence/package-checksums.log) ·
[Run 12 Linux repair / Linux-Reparatur für Lauf 12](../run/qa-mainline064-run12/evidence/linux-update-result.json) ·
[Windows staging evidence / Vorbereitung der Windows-Reparatur](../run/qa-mainline064-run12/evidence/windows-repair-delta-stage.json) ·
[Windows repair / Windows-Reparatur](../run/qa-mainline064-run12/evidence/windows-update-result.json) ·
[Linux-host gameplay / Spieltest mit Linux-Host](../run/qa-mainline064-run12/evidence/reverse-mixed/mixed-package-reconnect.json) ·
[Source regression / Quellstandtest](../run/qa-mainline064-run12/evidence/full-python-regression.log)

**Integrated campaign source changes after run 12.** The shared launcher
starts the combined CoDCoop campaign and no longer lists the original
standalone campaigns in its usual controls. Explicit legacy command-line
entries still open their existing profiles. Both installers now generate
only the CoDCoop shortcut scripts for new installations. The technical
variant manifests, installed saves and prior shortcuts remain compatible.
The advanced chapter choice remains available for joining an already
active United Fronts session. Automatic chapter detection for a late
join is implemented in source. Live and packaged retests remain open.
The website uses the updated
English and German player guides and offers copy controls on code blocks. /

**Integrierte Kampagne nach Lauf 12.** Der gemeinsame Launcher startet die
CoDCoop-Kampagne und bietet die einzelnen Originalkampagnen im üblichen
Ablauf nicht mehr an. Bestehende explizite Kommandozeilenaufrufe öffnen
ihre bisherigen Profile. Beide Installer erzeugen bei Neuinstallationen
nur noch die CoDCoop-Startskripte. Die technischen Variantenmanifeste,
vorhandene Spielstände und bisherige Verknüpfungen bleiben kompatibel.
Für den Beitritt zu einer laufenden United-Fronts-Partie steht der
Kampagnenabschnitt weiterhin in den erweiterten Optionen. Die automatische
Abschnittserkennung beim späteren Beitritt ist im Quellcode umgesetzt.
Der Spieltest und der Test der fertigen Pakete stehen noch aus.
Die Website nutzt die aktualisierten deutschen und englischen Anleitungen
und bietet Schaltflächen zum Kopieren von Befehlsblöcken.
[Launcher source tests / Launcher-Quellstandtests](../run/qa-mainline064-run12/evidence/integrated-campaign-gui-source.log) ·
[Linux shortcut generation / Linux-Startskripte](../run/qa-mainline064-run12/evidence/integrated-campaign-linux-launchers-source.log)

**Bilingual website preview.** The setup and connection guides illustrate the
Windows and Linux installers, hosting, joining, and a two-player United
Offensive test. The setup captures use 0.6.4 preview builds and sample folders.
The download page reads per-installer counters and localized notes from the
published stable GitHub Release. The full changelog is linked. All local asset
links and anchors resolve in the eight-page build. The preview browser
confirmed live v0.6.3 download data, the German release excerpt, and image
viewer keyboard behavior. When changing setup, the launcher or in-game menus,
check the guide steps and screenshots in both languages against that build.
This also applies to a future Rust port. The GitHub Pages deployment remains pending. /

**Zweisprachige Website-Vorschau.** Die Anleitungen zeigen die Installation
unter Windows und Linux, das Hosten und Beitreten sowie einen Test mit zwei
Spielern in United Offensive. Die Setup-Bilder zeigen Vorschau-Builds von
0.6.4 mit Beispielordnern. Im Downloadbereich stammen die Zähler pro
Installationspaket und der lokalisierte Auszug vom veröffentlichten stabilen
GitHub-Release. Die vollständige Änderungsliste ist verlinkt. Im Build
mit acht Seiten stimmen die lokalen Links, Bildpfade und Sprungmarken.
Die Browserprüfung bestätigte die Live-Downloadzahlen für v0.6.3, den
deutschen Versionsauszug und die Tastaturbedienung des Bildbetrachters.
Bei Änderungen an Setup, Launcher oder Spielmenüs die Anleitungsschritte
und Screenshots in beiden Sprachen mit dem jeweiligen Build abgleichen.
Das gilt auch für eine spätere Rust-Portierung. GitHub Pages steht noch zur
Veröffentlichung aus.
The Linux guide illustrates the changed-files dialog with actual English and
German captures from Anker Launcher 0.1.30 using an isolated test profile.
The guide's section list tracks anchor navigation and scrolling. /
Die Linux-Anleitung zeigt die Dateiwarnung mit echten deutschen und englischen
Aufnahmen aus Anker Launcher 0.1.30 in einem isolierten Testprofil. Das
Inhaltsverzeichnis markiert beim Springen und Scrollen den aktuellen Abschnitt.
[Changed-files screenshots / Screenshots der Dateiwarnung](../run/qa-project-site-run3/evidence/screenshot-sha256.txt) ·
[Setup screenshot build evidence / Build-Nachweis der Setup-Bilder](../run/qa-project-site-run2/evidence/published-image-source.sha256)

**Late join by host address.** The next source change lets the current host
signal the other mainline chapter in its existing compatibility response.
The joining supervisor checks that chapter against the verified local
campaign fingerprint and retries at most once with the same host address.
The native Core built, and the protocol, supervisor and launcher checks
passed. In run 2, a United Fronts Training host stayed in its original
process while the guest opened SP Improved, detected the host chapter once,
and automatically joined in United Fronts over local IPv4 UDP. Both rendered
the mission after 24.27 seconds from guest start. All three game processes
exited cleanly and the temporary fixtures were removed. This run used
Linux/Wine on both sides with the current native Core and source supervisor.
Run 13 confirms both host directions with the packaged build over local UDP.
Late join via Steam and across separate internet connections remains pending. /

**Späterer Beitritt über die Host-Adresse.** Der nächste Quellstand
übermittelt den anderen Kampagnenabschnitt in der vorhandenen
Kompatibilitätsantwort des Hosts. Der Launcher vergleicht dessen
Prüffingerabdruck mit der geprüften lokalen Installation und versucht
höchstens einmal, mit derselben Host-Adresse im passenden Abschnitt
beizutreten. Der native Core wurde gebaut. Protokoll-, Supervisor- und
Launcher-Tests waren erfolgreich. In Lauf 2 blieb der Host in United
Fronts Training im selben Prozess. Der Gast startete in SP Improved,
erkannte den Abschnitt einmal und trat unter United Fronts automatisch
über lokales IPv4/UDP bei. Nach 24,27 Sekunden ab Start des Gasts lief
die Mission auf beiden Seiten. Alle drei Spielprozesse endeten regulär,
und die temporären Testordner wurden entfernt. Auf beiden Seiten liefen
Linux/Wine, der aktuelle Core und der Supervisor aus dem Quellstand.
Lauf 13 bestätigt den lokalen UDP-Beitritt mit den Paketen in beiden
Host-Richtungen. Offen sind spätere Beitritte über Steam und getrennte Netze.
[Protocol test / Protokolltest](../run/qa-chapter-autojoin064-run1/evidence/protocol-test.log) ·
[Supervisor tests / Supervisor-Tests](../run/qa-chapter-autojoin064-run1/evidence/supervisor-tests.log) ·
[Live UDP test / UDP-Spieltest](../run/qa-chapter-autojoin064-run2/evidence/result.json)

This is the current CoDCoop handoff under the native release workflow. The
intake compared the available CoDCoop chat context and the local checkout,
including uncommitted source and QA records. The working directory originally
pointed to the neighboring `home-cleanup` project. The checkout below is the
source of truth for CoDCoop. The older checkpoints document their own
builds and environments. /

Dies ist die aktuelle CoDCoop-Übergabe im bestehenden Release-Ablauf.
Die Bestandsaufnahme hat den verfügbaren CoDCoop-Chatkontext mit dem lokalen
Checkout, den uncommitteten Quellen und den QA-Nachweisen abgeglichen.
Das anfängliche Arbeitsverzeichnis gehörte zum Nachbarprojekt
`home-cleanup`. Maßgeblich für CoDCoop ist der unten genannte Checkout.
Ältere Zwischenstände dokumentieren ihren jeweiligen Build und ihre
jeweilige Testumgebung.

**Checkout and release scope.** The active checkout is
`/mnt/intern-1tb/.cod-work/CoDCoop`, on `master` at `629ea8f`, eight
commits ahead of the local `origin/master` ref at `45561d1`. The latest local
release tag is `v0.6.3`. The suite manifest specifies 0.6.4 and protocol 9.
The 0.6.4 changelog is unreleased. The committed work covers the setup
wizards and shortcuts, launcher dropdowns and windowed start, the optional
preliminary check and placement of Co-op controls. The working tree also
contains changes in the runtime, launcher, setup, tests, CI workflow and
bilingual guides. At intake the nameplate header and its C++ test were
untracked. Include them when assembling the eventual release changes.
Remote release and exact-revision CI status were outside this local audit. /

**Checkout und Releaseumfang.** Der aktive Checkout ist
`/mnt/intern-1tb/.cod-work/CoDCoop` auf `master` bei `629ea8f`. Er liegt
acht Commits vor der lokalen Referenz `origin/master` bei `45561d1`.
Der neueste lokale Release-Tag ist `v0.6.3`. Das Paketmanifest legt 0.6.4
und Protokoll 9 fest. Im Changelog steht 0.6.4 als unveröffentlicht.
Die Commits enthalten die Installationsassistenten und Verknüpfungen,
Korrekturen an den Auswahllisten und den Fensterstart, die optionale
Vorprüfung sowie die Position der Coop-Bedienelemente. Im Arbeitsbaum
liegen weitere Änderungen an Laufzeit, Launcher, Setup, Tests, CI-Workflow
und zweisprachigen Anleitungen. Der Header für Spielernamen und sein
C++-Test waren bei der Bestandsaufnahme noch unversioniert. Beide gehören
in die späteren Release-Änderungen. Der aktuelle Stand der Veröffentlichung
und der CI auf dem exakten Release-Commit war nicht Teil dieser lokalen Prüfung.

**Project map.** `src/loader.cpp`, `src/core.cpp` and
`src/session_switch.inc` implement the 32-bit engine integration, in-game
networking and campaign changes. `ui/` and the menu builders provide the
Co-op menus. Both operating systems use the shared Qt launcher in
`tools/launch-gui.py`. `tools/coop_session.py` manages game processes and
campaign recovery, and `tools/coop_suite.py` verifies installed content and
prepares launches. Windows uses the native setup in `installer/`; Linux
uses `tools/install-gui.py` and `tools/install-linux.py` with an AppImage.
The manifests in `content/` pin assets and versions. The project uses
`tests/`, `tools/qa_*.py` and `.github/workflows/development.yml` for QA.
Orqen coordinates the audit through this project workflow. /

**Projektstruktur.** `src/loader.cpp`, `src/core.cpp` und
`src/session_switch.inc` enthalten die 32-Bit-Spielintegration, den
Netzwerkcode im Spiel und den Kampagnenwechsel. `ui/` und die
Menügeneratoren liefern die Coop-Menüs. Beide Betriebssysteme nutzen
denselben Qt-Launcher in `tools/launch-gui.py`. `tools/coop_session.py`
steuert Spielprozesse und Wiederverbindungen bei Kampagnenwechseln.
`tools/coop_suite.py` prüft installierte Inhalte und bereitet Starts vor.
Windows nutzt das native Setup in `installer/`. Linux verwendet
`tools/install-gui.py` und `tools/install-linux.py` mit einem AppImage.
Die Manifeste unter `content/` legen Inhalte und Versionen fest.
Für die Qualitätssicherung nutzt das Projekt `tests/`, `tools/qa_*.py`
und `.github/workflows/development.yml`. Orqen koordiniert die Prüfung
über diesen Projektablauf.

**Product decisions.** The reported fixes belong to 0.6.4. Both launchers
should guide first-time players through installation, hosting and joining
with equivalent actions and instructions. Use private IPv4 on a shared LAN.
For separate networks the launcher guides users through Tailscale setup,
device sharing and copying the game address with its port. Creating and
accepting a device share happen in the signed-in browser. Direct public IPv4
requires separate router and firewall setup. Steam is an independent route.
The combined campaign follows CoD with SP Improved, then United Offensive
and then United Fronts. The standalone United Fronts entry starts there
directly. Per-player equipment preferences are visible for United Fronts
but application of individual starting kits is still gated in this build.
An all-campaign improvement suite remains a future idea. /

**Produktentscheidungen.** Die gemeldeten Korrekturen gehören in 0.6.4.
Beide Launcher sollen Erstnutzer mit gleichwertigen Aktionen und Hinweisen
durch Installation, Hosten und Beitreten führen. Im gleichen Heimnetz gilt
die private IPv4. Für getrennte Netze führt der Launcher durch die
Tailscale-Einrichtung, die Gerätefreigabe und das Kopieren der Spieladresse
mit Port. Die Freigabe wird im angemeldeten Browser erstellt und angenommen.
Direkte öffentliche IPv4 erfordert eine eigene Router- und
Firewall-Einrichtung. Steam ist ein eigenständiger Verbindungsweg.
In der kombinierten Kampagne folgen auf CoD mit SP Improved zuerst United
Offensive und dann United Fronts. Der separate Eintrag startet direkt in
United Fronts. Persönliche Ausrüstungswünsche sind dort sichtbar. Individuelle
Startausrüstung lässt sich in diesem Build weiterhin nicht anwenden.
Ein durchgängiges Verbesserungspaket für alle Kampagnen bleibt eine spätere Idee.

**Prior fresh-install candidate.** The current `9256bdc2` package
candidate is documented below with its own checks. The earlier local
package with launcher graph `876a1c62` includes the
hardware-prompt fix, nameplate options and reuse of verification during a
campaign switch. The Windows ZIP and Linux AppImage carry the same 136
shared files, including the freshly compiled Loader, Core and native checker.
All 393 Windows and 554 Linux locked entries matched their package contents.
The Linux setup and launcher require at most glibc 2.35. The AppImage
installed on pinned original inputs and all four profiles passed verification.
Windows 11 verified the transferred ZIP digest, installed the package in an
owned fresh game directory and verified all four profiles. Both installed
workers reported the expected launcher graph. The installed Linux launcher then bypassed the forced UO hardware prompt,
loaded Pathfinder, kept the configured volume at 0.37 and shut down normally.
The isolated Wine/Xvfb probe needed explicit 640×480 renderer settings.
The first attempt with the setup's configured 800×600 mode showed an OpenGL
error. The second rendered but did not trigger the hardware prompt until the
test also seeded the older profile's configuration checksum. That leaves the
CoD 1 hardware prompt still to verify. The UO prompt check on Windows 11
in QEMU and the Linux graphics follow-up are recorded below. /

**Früherer Paketstand für die Neuinstallation.** Der aktuelle Kandidat
`9256bdc2` ist unten mit seinen eigenen Prüfungen dokumentiert. Das
frühere lokale Paket mit dem Launcher-Graphen `876a1c62` enthält die
Korrektur der Hardware-Abfrage, die Optionen für Spielernamen und die
Wiederverwendung der Installationsprüfung beim Kampagnenwechsel. Windows-ZIP
und Linux-AppImage enthalten dieselben 136 gemeinsamen Dateien, einschließlich
der neu kompilierten Loader- und Core-DLLs und des nativen Prüfers. Alle
393 erfassten Windows- und 554 Linux-Dateien entsprachen ihren Paketprüfsummen.
Linux-Setup und Launcher benötigen höchstens glibc 2.35. Das AppImage wurde
auf geprüften Originaldateien installiert. Alle vier Kampagnenprofile bestanden
die Prüfung. Windows 11 prüfte den Hash der übertragenen ZIP, installierte
das Paket in einem eigenen frischen Spielordner und bestätigte alle vier
Profile. Beide installierten Launcher meldeten den erwarteten Graphen.
Der installierte Linux-Launcher fing die gezielt ausgelöste
UO-Hardware-Abfrage ab, lud Pathfinder, behielt die Lautstärke 0,37 und
beendete das Spiel regulär. Die isolierte Wine/Xvfb-Probe benötigte
explizite Grafikeinstellungen mit 640 × 480. Beim ersten Versuch mit den
im Setup eingestellten 800 × 600 erschien ein OpenGL-Fehler. Der zweite
Versuch zeigte das Spiel. Erst die zusätzlich gesetzte Konfigurationsprüfsumme
des alten Profils löste die Hardware-Abfrage aus. Die gezielte Auslösung
der Hardware-Abfrage in CoD 1 steht noch aus. Die Abschnitte unten
dokumentieren die UO-Nachprüfung unter Windows 11 in QEMU und den
Linux-Grafikstart.

[Artifact checksums / Paketprüfsummen](../run/qa-release064-run4/installers/SHA256SUMS) ·
[Package integrity / Paketintegrität](../run/qa-release064-run4/evidence/package-content.json) ·
[Installed Linux suite / Installierte Linux-Suite](../run/qa-release064-run4/evidence/linux-package-validated.json) ·
[Installed Windows suite / Installierte Windows-Suite](../run/qa-release064-run4/evidence/windows-package-retry-validated.json) ·
[Installed UO startup / Installierter UO-Start](../run/qa-release064-run4/evidence/linux-packaged-startup.json) ·
[First OpenGL result / Erster OpenGL-Befund](../run/qa-release064-run4/evidence/linux-startup-first-attempt/linux-packaged-startup-screen.jpg)

**Mixed package recovery retest.** With this package, a Windows 11 QEMU
host and a Linux/Wine guest joined Pathfinder over forwarded QEMU UDP.
Both reported render readiness with two players present on the host.
The Windows host started with the QA Mesa renderer. Its log showed no
hardware-prompt hook invocation. The host requested United Fronts Training.
Linux completed preparation. Windows remained in verification and both
launchers reported that the change was waiting. The 180-second harness
deadline elapsed before either game restarted. Both original processes
exited normally on request. The sampled Windows memory log and test
driver recorded no memory failure in this run. The initial join passed.
The first campaign-change attempt failed. After stopping the games, the
Windows worker's independent file check spent 16 of 18 seconds hashing
files. It found the target map in 0.11 seconds. Two subsequent checks
reused the file snapshot and took 0.67 and 0.71 seconds. This established
the idle baseline. In the retry, both game workers restarted 10.0 seconds
after the switch request. At 72.8 seconds both were ready in United
Fronts Training, and the Linux guest had rejoined the Windows host
automatically. All four game process exits returned code 0 and required
no forced termination.
The Windows UO log also confirmed that the loader intercepted the seeded
hardware-change prompt. The saved volume was still 0.37 afterwards.
The initial verification stall remains unexplained.
The host selected the switch in both runs. The separate campaign-completion
trigger still needs end-to-end acceptance. /

**Nachprüfung des plattformübergreifenden Paketwechsels.** Mit diesem
Paket erschienen ein Windows-11-Host in QEMU und ein Linux/Wine-Gast
über die QEMU-UDP-Weiterleitung gemeinsam in Pathfinder. Beide meldeten
eine spielbereite Darstellung. Der Host sah zwei Spieler. Windows startete
mit dem Mesa-Renderer der Testumgebung. Sein Protokoll enthält keinen
Aufruf der abgefangenen Hardware-Abfrage. Der Host wählte die
Trainingsmission in United Fronts. Linux schloss die Vorbereitung ab.
Windows blieb bei der Prüfung, und beide Launcher meldeten den
Wartezustand. Bis zum Ablauf des 180-Sekunden-Tests startete keines der
Spiele neu. Beide ursprünglichen Prozesse endeten auf Anforderung
regulär. Die Windows-Speicherstichproben und der Testtreiber erfassten in
diesem Lauf keinen Speicherfehler. Der erste Beitritt bestand. Der
erste Wechselversuch scheiterte. Nach dem Beenden der Spiele verbrachte
der separate Windows-Prüfer 16 von 18 Sekunden mit dem Hashen der
Dateien. Die Zielmission fand er in 0,11 Sekunden. Zwei folgende Prüfungen
nutzten die gespeicherten Dateimerkmale wieder und dauerten 0,67 und
0,71 Sekunden. Damit ist die Dauer ohne laufendes Spiel erfasst. Beim
erneuten Versuch starteten beide Spielprozesse 10,0 Sekunden nach der
Wechselanforderung neu. Nach 72,8 Sekunden waren beide in der
Trainingsmission von United Fronts spielbereit, und der Linux-Gast war dem
Windows-Host automatisch wieder beigetreten. Alle vier Spielprozesse
endeten regulär mit Exitcode 0.
Das Windows-UO-Protokoll bestätigte, dass der Loader die gezielt ausgelöste
Hardware-Abfrage abgefangen hat. Die gespeicherte Lautstärke betrug danach
weiterhin 0,37. Die Ursache des ersten Wartens bei der Prüfung bleibt
offen. Der Host löste den Wechsel in beiden Läufen aus.
Die Abnahme des automatischen Auslösers nach Kampagnenende steht separat unten.

[Cross-platform installer identity / Vergleich der installierten Plattformpakete](../run/qa-release064-run4/evidence/cross-platform-install-coherence.json) ·
[First mixed recovery attempt / Erster plattformübergreifender Wechselversuch](../run/qa-release064-run4/evidence/mixed-run2-mixed-package-reconnect.json) ·
[Windows events / Windows-Ereignisse](../run/qa-release064-run4/evidence/mixed-run2-mixed-host-events.jsonl) ·
[Windows memory samples / Windows-Speicherstichproben](../run/qa-release064-run4/evidence/mixed-run2-mixed-host-memory.jsonl) ·
[File and map timings / Datei- und Missionsprüfung](../run/qa-release064-run4/evidence/windows-payload-verification-profile.json) ·
[Cached timings / Dauer mit Wiederverwendung](../run/qa-release064-run4/evidence/windows-cache-comparison.json) ·
[Successful retry / Bestandener Wiederholungslauf](../run/qa-release064-run4/evidence/mixed-package-reconnect.json) ·
[Windows hardware prompt / Windows-Hardware-Abfrage](../run/qa-release064-run4/evidence/mixed-host-pathfinder-startup.log) ·
[Saved Windows settings / Gespeicherte Windows-Einstellungen](../run/qa-release064-run4/evidence/mixed-host-settings-after-retry.log)

**Automatic transition after the UO credits.** The installed `876a1c62`
Linux/Wine launcher started a host directly in the stock UO credits.
The real credits script completed and emitted the completion event.
The launcher restarted the game as United Fronts Training. Its automatic
request used the generic default map, which resolves to Training.
The current source requests `intro`, the map selected by United Fronts'
New Game menu. The supervisor test verifies a single request for Intro
with the current difficulty. Explicit manual map choices are preserved.
With the rebuilt standalone launcher graph `9256bdc2`, two separate
Linux/Wine processes connected over local UDP in the stock UO credits
with CoDCoop’s completion overlay. The host completion event was observed
589.06 seconds after its session worker started.
Both game processes restarted, the guest rejoined automatically, and both
were ready in United Fronts Intro 20.44 seconds after the completion event
was observed. Both session workers reported that play resumed, and all four
game processes exited with code 0 without force. The run started at the
credits. The preceding missions, a complete playthrough and the automatic
transition with a Windows host require separate runs. /

**Automatischer Wechsel nach dem UO-Abspann.** Der installierte
Linux/Wine-Launcher `876a1c62` startete den Host direkt im
UO-Abspann. Das echte Abspannskript lief bis zum Ende und meldete
den Abschluss. Der Launcher startete das Spiel in der Trainingsmission
von United Fronts neu. Die automatische Anfrage verwendete das
allgemeine Standardziel, das auf die Trainingsmission verweist.
Der aktuelle Quellstand fordert `intro` an. Diese Karte lädt auch das
Menü „Neues Spiel“ von United Fronts. Der Test des Sitzungshelfers prüft
genau eine Anfrage für Intro mit dem aktuellen Schwierigkeitsgrad.
Explizite Kartenauswahlen bei manuellen Wechseln bleiben erhalten.
Mit dem neu gebauten eigenständigen Launcher `9256bdc2` verbanden sich
zwei getrennte Linux/Wine-Spielprozesse per lokalem UDP im regulären
UO-Abspann mit der CoDCoop-Erweiterung für das Abschlusssignal. Das
Abschlusssignal wurde 589,06 Sekunden nach Start des Host-Sitzungshelfers
beobachtet.
Beide Spielprozesse starteten neu und der Gast trat automatisch wieder bei.
20,44 Sekunden nach dem beobachteten Abschlusssignal waren beide im Intro
von United Fronts spielbereit. Beide Sitzungshelfer meldeten die Fortsetzung,
und alle vier Spielprozesse endeten regulär mit Exitcode 0. Der Lauf begann
beim Abspann. Die vorangehenden Missionen, ein vollständiges Durchspielen
und der automatische Wechsel mit einem Windows-Host erfordern eigene Läufe.

[Installed reference route / Installierter Referenzablauf](../run/qa-mainline064-run1/evidence/result.json) ·
[Supervisor regression / Regressionstest des Sitzungshelfers](../run/qa-mainline064-run1/evidence/supervisor-tests.log) ·
[Two-player Linux/Wine run / Zweispielerlauf unter Linux/Wine](../run/qa-mainline064-run2/evidence/result.json) ·
[Full source suite / Vollständiger Quelltestlauf](../run/qa-mainline064-run2/evidence/source-suite.log)

The first mixed run with the repaired `9256bdc2` packages started a
Windows game process, but no ready credits state appeared within the
combined scheduling and startup timeout. The harness forced that process
to exit and the Linux guest had not launched. The sampled Windows memory
figures showed free commit capacity. The repeat measures scheduled
startup and game readiness separately. The Windows-host automatic
transition remains open. /

Beim ersten gemischten Lauf mit den reparierten Paketen `9256bdc2`
startete ein Windows-Spielprozess. Innerhalb des gemeinsamen Zeitlimits
für Aufgabenplanung und Spielstart lag kein spielbereiter Abspann vor.
Der Testtreiber beendete den Prozess zwangsweise. Der Linux-Gast war noch
nicht gestartet. Die Windows-Speicherstichproben zeigten noch freien
zugesicherten Speicher. Der Wiederholungslauf misst Aufgabenstart und
Spielbereitschaft getrennt. Der automatische Wechsel mit Windows als Host
steht noch zur Abnahme aus.

[First mixed run / Erster gemischter Lauf](../run/qa-mainline064-run2/evidence/mixed-credits-reconnect.json) ·
[Windows process events / Windows-Prozessereignisse](../run/qa-mainline064-run2/evidence/mainline-host-events.jsonl) ·
[Memory samples / Speicherstichproben](../run/qa-mainline064-run2/evidence/mainline-host-memory.jsonl)

The repeat expired before the old Windows worker launched the game. A
process sample showed about 1.85 GB read with no game process or ready
state. Another sample found roughly 2.98 GB read after the stop request.
The worker had not yet acknowledged shutdown when the driver exited. A
later probe confirmed the worker exited with code 0 after refreshing the
verification cache. The source supervisor now performs the required check once during launch
preparation. A stop request is checked between files and while hashing
large files. The source tests verify that cancellation during content verification
exits the session without starting the game or writing a new cache. This
change still needs a packaged Windows run. /

Der Wiederholungslauf überschritt das Zeitlimit, bevor der bisherige
Windows-Sitzungshelfer das Spiel startete. Eine Prozessstichprobe zeigte
rund 1,85 GB Lesezugriffe ohne Spielprozess oder Spielbereitschaft. Eine
weitere Stichprobe erfasste rund 2,98 GB nach der Abbruchanforderung.
Als der Testtreiber endete, hatte der Sitzungshelfer das Beenden noch
nicht bestätigt. Eine spätere Stichprobe bestätigte Exitcode 0 nach der
Aktualisierung des Prüfcaches. Der Sitzungshelfer aus dem aktuellen
Quellstand führt
die erforderliche Prüfung einmal in der Startvorbereitung durch.
Zwischen Dateien und beim Hashen großer Dateien prüft er auf einen
Abbruch. Die Quelltests bestätigen, dass ein Abbruch während der
Inhaltsprüfung die Sitzung beendet, ohne das Spiel zu starten oder
einen neuen Prüfcache zu speichern.
Die Laufzeitprüfung im Windows-Paket steht aus.

[Repeat outcome / Wiederholungslauf](../run/qa-mainline064-run3/evidence/mixed-credits-reconnect.json) ·
[Startup sampling / Stichprobe beim Start](../run/qa-mainline064-run3/evidence/windows-startup-observation.log) ·
[Sampling after stop / Stichprobe nach Abbruch](../run/qa-mainline064-run3/evidence/windows-startup-after-timeout.log) ·
[Final worker observation / Abschluss des Sitzungshelfers](../run/qa-mainline064-run3/evidence/windows-startup-final-observation.log) ·
[Cancellation tests / Abbruchtests](../run/qa-mainline064-run3/evidence/cancellable-launch-tests.log)

**Windows verification cache across Python runtimes.** A native Windows
probe found a cache miss on 420 files caused by differing volume serial
representations in Python 3.11.9 and 3.12.10. Rebuilding the cache in the
probe took 25.79 seconds and the next check reused it in 0.59 seconds.
The source now uses the native volume serial number, 128-bit file ID and
Windows write and change timestamps from the opened handle. The two
runtimes produced an identical snapshot of the 420 installed files with
the new code. Both also detected a same-size replacement of file contents
with the previous modification time restored in a private fixture.
Existing incompatible cache entries cause a full check. This is a native
source probe. The rebuilt packages and the mixed credits run still need
their own acceptance. /

**Windows-Prüfcache bei unterschiedlichen Python-Laufzeiten.** Eine native
Windows-Probe fand bei 420 Dateien einen Cache-Fehltreffer, weil Python
3.11.9 und 3.12.10 die Laufwerkskennung unterschiedlich darstellten.
Das Erneuern des Caches dauerte im Test 25,79 Sekunden. Die nächste
Prüfung nutzte ihn nach 0,59 Sekunden. Der Quellstand verwendet jetzt die
native Laufwerkskennung, die 128-Bit-Dateikennung und die Windows-Zeitwerte
für Schreiben und Änderungen aus dem geöffneten Dateihandle. Beide
Laufzeiten erzeugten damit dieselbe Bestandsaufnahme der 420 installierten
Dateien. In einer eigenen Testdatei erkannten beide auch eine Änderung bei
gleicher Größe und wiederhergestellter Änderungszeit. Vorhandene
inkompatible Cache-Einträge führen zu einer vollständigen Prüfung. Dieser
Nachweis stammt aus einer nativen Quellstandprobe. Neu gebaute Pakete und
der gemischte Abspann-Test brauchen ihre eigene Abnahme.

[Cache rebuild baseline / Messung des Cache-Aufbaus](../run/qa-mainline064-run3/evidence/windows-cache-comparison.json) ·
[Native cross-runtime check / Native Prüfung beider Python-Laufzeiten](../run/qa-mainline064-run3/evidence/native-cache-cross-runtime.json)

The corrected standalone Windows and Linux launchers now report the same
source graph `bedc4275` and protocol 9. Windows capabilities were checked
under Wine. The Linux build also passed its GLIBC 2.35 check. The package
build and native game acceptance for this graph follow separately. /

Die korrigierten eigenständigen Windows- und Linux-Launcher melden jetzt
denselben Quellgraphen `bedc4275` und Protokoll 9. Die Windows-Version
meldete ihre Fähigkeiten unter Wine. Der Linux-Build bestand außerdem
die Prüfung gegen GLIBC 2.35. Paketbau und native Spielabnahme dieses
Quellstands folgen separat.

[Updated launcher builds / Aktualisierte Launcher-Builds](../run/qa-mainline064-run4/evidence/build-result.json) ·
[Linux ABI check / Linux-ABI-Prüfung](../run/qa-mainline064-run4/evidence/linux-launcher-abi.json)

**Candidate packages for the corrected transition.** The Linux AppImage
and Windows ZIP both contain launcher graph `9256bdc2` and suite version
0.6.4. Container checksums passed. Direct checks of the extracted payloads
verified 554 locked Linux files, 393 locked Windows files and 136 identical
shared files, including the native runtime. The AppImage setup met its
GLIBC 2.35 ABI limit. Repairing the isolated Linux installation installed
the new launcher graph, validated all four variants and preserved both
existing configuration files byte-for-byte. A separate Linux repair also
preserved a real UO credits save, its Co-op ownership sidecar, thumbnail
and both configuration files byte-for-byte. Loading that saved game
was outside this check. Native Windows setup in QEMU also repaired the
existing test installation. It preserved five configuration files and three
saved games byte-for-byte. The installed Linux and Windows launchers
reported the same graph and the same fingerprints for all four variants.
The Windows test used unattended setup. The new mixed runtime test is
tracked separately. /

**Paketkandidaten für den korrigierten Wechsel.** Linux-AppImage und
Windows-ZIP enthalten den Launcher mit Quellgraph `9256bdc2` und die
Paketversion 0.6.4. Die Paketprüfsummen stimmten. Die direkte Prüfung
der entpackten Inhalte bestätigte die im Paket-Lock erfassten Hashes von
554 Linux-Dateien und 393 Windows-Dateien. 136 Dateien waren auf beiden
Plattformen identisch, darunter die native Laufzeit. Das AppImage-Setup
hielt sein ABI-Limit von GLIBC 2.35 ein. Die Reparatur der isolierten Linux-Installation installierte
den neuen Launcher, bestätigte alle vier Varianten und erhielt beide
vorhandenen Konfigurationsdateien bytegenau. Eine separate Linux-Reparatur
erhielt außerdem einen echten Spielstand aus dem UO-Abspann, seine
Coop-Zuordnungsdatei, das Vorschaubild und beide Konfigurationsdateien
bytegenau. Das Laden des Spielstands war kein Teil dieses Tests.
Das native Windows-Setup in QEMU reparierte ebenfalls die bestehende
Testinstallation. Es erhielt fünf Konfigurationsdateien und drei
Spielstände bytegenau. Die installierten Launcher unter Linux und Windows
meldeten denselben Quellgraphen und dieselben Prüfsummen für alle vier
Varianten. Der Windows-Test nutzte das unbeaufsichtigte Setup. Der neue
plattformübergreifende Spieltest wird separat erfasst.

[Package checksums / Paketprüfsummen](../run/qa-mainline064-run2/installers/SHA256SUMS) ·
[Exact payload checks / Prüfung der Paketdateien](../run/qa-mainline064-run2/evidence/package-content.json) ·
[Linux setup ABI / ABI des Linux-Setups](../run/qa-mainline064-run2/evidence/linux-setup-abi.json) ·
[Linux repair and update / Linux-Reparatur und -Update](../run/qa-mainline064-run2/evidence/linux-update-result.json) ·
[Linux save preservation / Erhalt des Spielstands unter Linux](../run/qa-mainline064-run2/evidence/linux-save-repair-verified.log) ·
[Windows repair and update / Windows-Reparatur und -Update](../run/qa-mainline064-run2/evidence/windows-update-result.json) ·
[Installed campaign fingerprints / Prüfsummen der installierten Kampagnen](../run/qa-mainline064-run2/evidence/updated-install-coherence.json)

**Staged payload inventory.** Both package builders now verify the staged
file inventory and emit only those files. Locked files must match their
hashes. Approved locale files remain eligible. The regression tests cover
an unexpected player configuration and a file added after inventory
validation. The inventory audit of the existing `9256bdc2` QA payloads
found 395 Windows and 556 Linux suite files, all accounted for. Both
contain pinned original engine files. Permission to redistribute the
original engine inputs remains an independent release gate. /

**Dateiinventar für die Paketierung.** Beide Paketbauer prüfen das
Dateiinventar des vorbereiteten Paketinhalts und übernehmen ausschließlich
die erfassten Dateien. Einträge im Paket-Lock müssen ihren Prüfsummen
entsprechen. Freigegebene Sprachdateien bleiben zulässig. Regressionstests
decken eine unerwartete Spielerkonfiguration und eine nach der Prüfung
hinzugefügte Datei ab. Der Inventarabgleich der bisherigen QA-Pakete
`9256bdc2` erfasste alle 395 Windows- und 556 Linux-Dateien der Suite.
Beide enthalten festgelegte Originaldateien der Engine. Die Klärung der
Weitergaberechte an diesen Dateien bleibt ein eigener Release-Prüfpunkt.

[Payload inventory / Dateiinventar](../run/qa-mainline064-run3/evidence/package-inventory.json) ·
[Packaging regression / Regressionstests der Paketierung](../run/qa-mainline064-run3/evidence/packaging-inventory-tests.log) ·
[New packagers over verified stage / Neue Paketbauer mit dem geprüften Staging](../run/qa-mainline064-run3/evidence/repack-inventory-result.json)

**Initial join feedback in the launcher.** The previous launcher marked a
session active as soon as the game process started. The shared Windows and
Linux launcher now shows a connection message and an indeterminate indicator
during initial join. The session helper confirms the join once the game
reports a connected guest and a ready mission for the active campaign.
The guest can leave during the wait. The status points to the in-game Co-op
menu for network details that the engine currently exposes there. After
confirmation, the launcher stops the indicator. The same change stops the
indicator when a recovered session
resumes. Source tests cover the engine-state sequence and the bilingual Qt
status. This work is newer than package candidate `9256bdc2` and needs
packaged runtime acceptance. /

**Rückmeldung beim ersten Beitritt über den Launcher.** Bisher zeigte der
Launcher eine laufende Sitzung an, sobald der Spielprozess startete. Der
gemeinsame Launcher für Windows und Linux zeigt beim Beitritt jetzt einen
Verbindungshinweis und eine laufende Anzeige ohne Prozentwerte an. Der
Sitzungshelfer bestätigt den Beitritt, sobald das Spiel einen verbundenen
Gast und eine spielbereite Mission für die aktive Kampagne meldet. Der Gast
kann die Sitzung währenddessen verlassen. Für Netzwerkdetails, die das
Spiel derzeit dort anzeigt, verweist der Hinweis auf das Coop-Menü im
Spiel. Mit der Bestätigung endet die Anzeige. Sie endet auch, wenn eine wiederhergestellte Sitzung fortgesetzt
wird. Quellstandtests prüfen die Abfolge der Engine-Zustände und die
zweisprachige Qt-Anzeige. Die Änderung ist jünger als der Paketkandidat
`9256bdc2` und muss noch im Spiel mit den Paketen geprüft werden.

[Supervisor tests / Tests des Sitzungshelfers](../run/qa-mainline064-run2/evidence/join-feedback-supervisor.log) ·
[Qt launcher tests / Qt-Launchertests](../run/qa-mainline064-run2/evidence/join-feedback-ui.log) ·
[Full source suite / Vollständige Quelltests](../run/qa-mainline064-run2/evidence/join-feedback-final-source.log)

**Shared launcher visual direction.** The user asked for purposeful color
and icons for Windows and Linux and proposed a sidebar with content or tabs
on the right. The first implementation pairs success, warning and error
text with a color and a matching Qt icon. The primary action also has a
disabled appearance during a session. For the wider layout pass, prototype
a sidebar with labeled icons for Play, Settings and Help, with one content
area. Use tabs inside an area only when its sections need distinct views.
Keep hosting and joining easy to reach under Play, and keep status and the
available session action visible while browsing. Check German and English,
keyboard focus, smaller windows and high DPI on both platforms before
adopting the layout. Qt offscreen spot checks under Linux covered the
source launcher at 740 × 650 and the German error state at 590 × 460.
A separate offscreen check used the German interface of the built Linux
launcher `bedc4275` at 100% and 200% scaling. Native Windows and wider size and DPI coverage
remain open. /

**Gemeinsame Gestaltung für den Launcher.** Der Nutzer wünscht gezielte
Farben und Icons für Windows und Linux und schlägt eine Seitenleiste
mit Inhalt oder Tabs rechts vor. Die erste Umsetzung ergänzt Erfolgs-,
Warn- und Fehlermeldungen um eine passende Farbe und ein Qt-Symbol.
Die Hauptaktion ist während der Sitzung auch optisch deaktiviert. Für
die größere Überarbeitung eine Seitenleiste mit beschrifteten Icons
für Spielen, Einstellungen und Hilfe und einem Inhaltsbereich erproben.
Tabs innerhalb eines Bereichs sind sinnvoll, wenn seine Abschnitte eigene
Ansichten brauchen. Hosten und Beitreten bleiben unter Spielen direkt
erreichbar. Status und verfügbare Sitzungsaktion bleiben beim Navigieren
sichtbar. Vor der Übernahme Deutsch und Englisch, Tastaturfokus, kleine
Fenster und hohe DPI unter beiden Betriebssystemen prüfen. Die
Qt-Offscreen-Stichprobe des Linux-Quellstands lief bei 740 × 650 und für
den deutschen Fehlerzustand auch bei 590 × 460. Die Sichtprüfung unter
Windows sowie breitere Prüfungen der Fenstergrößen und DPI stehen noch aus.
Eine separate Offscreen-Prüfung nutzte die deutsche Oberfläche des
gebauten Linux-Launchers `bedc4275` bei 100 % und 200 % Skalierung.

[Joining / Verbindungsaufbau](../run/qa-mainline064-run2/evidence/launcher-joining_host-en.png) ·
[Success / Erfolg](../run/qa-mainline064-run2/evidence/launcher-joined_host-de.png) ·
[Error / Fehler](../run/qa-mainline064-run2/evidence/launcher-failed-de.png) ·
[Error at 590 × 460 / Fehler bei 590 × 460](../run/qa-mainline064-run2/evidence/launcher-failed-de-narrow.png) ·
[Status text contrast / Textkontrast der Statusmeldungen](../run/qa-mainline064-run2/evidence/launcher-status-text-contrast.log) ·
[Linux frozen launcher scaling / Skalierung des gebauten Linux-Launchers](../run/qa-mainline064-run4/evidence/linux-frozen-gui-scale.json)

**Package repair checkpoint.** SHA-256 verification passed for the local
Windows setup executable, Windows ZIP and Linux AppImage. The extracted
payloads matched their locked inventories of 393 Windows files and 554
Linux files. The check also confirmed 136 identical shared files.
The Linux AppImage repaired an existing isolated installation. Its launcher reported
source graph `bedc4275`, and the suite check verified all four campaign
variants. Five existing configuration and save files kept their hashes.
The isolated application menu contained one managed CoDCoop entry pointing
to the repaired installation. The Windows VM transfer initially hit WinRM
HTTP 500. The resumed run reached the expected byte count and started
extraction, which the driver permits only after the guest archive hash
matches. The original guest extraction survived the lost WinRM response.
A second driver exited when the stage already existed. Recovery waited
for the first extraction to finish and confirmed the digests of the setup
and runtime lock against the local package. The Windows repair exited
successfully with launcher graph `bedc4275`. All eight captured config
and save hashes matched. The independent runtime check passed and
Windows reported the same four variant fingerprints as Linux.
The native shortcut probe found the correct game-folder link and a stale
Start menu link pointing to the earlier QA script. This package predates
the shared shortcut update for unattended setup. The mixed-platform
credits test reached the scheduled Windows task after comparing the
installed builds and fingerprints. It timed out before observing a game
process. A later probe found that the worker started after the deadline,
handled the test's stop command and exited. The retry stages a driver that
starts the launcher before sampling memory and records both startup events.
The retry recorded the native supervisor but also timed out before the
game process. This time the supervisor cancelled verification and exited
with code 0. Native metadata from the 420-file installation showed one
changed stamp, the NTFS change time of `ddraw.dll`. The package rehashed
the full installation on that single difference. The current source
checks only changed files when the cache, receipt and inventory match.
If the files change while checking, it reads the updated inventory for
a full check. A native Windows source probe hashed only `ddraw.dll`
in 1.55 seconds and reused the refreshed cache in 0.705 seconds.
The mixed replay uses the verified cache with the older packaged launcher.
It observed the native Windows game process after 11.1 seconds and the
render-ready UO credits 100 seconds after that observation. The Linux guest
joined over the QEMU loopback UDP forward. The credits completed naturally
708.6 seconds after Windows game start was observed, and both game processes
were observed restarted about 28 seconds after the recorded completion. Both supervisors
reported resuming in United Fronts. The local test observer exited with code
143 before saving the paired final sample. The saved Linux runtime state
shows the guest joined and rendered Intro. The subsequent Windows runtime
sample shows Intro rendered with one player after the guest exited.
The test's simultaneous two-player and terminal acceptance remains open.
Follow-up cleanup confirmed Windows worker exit with code 0 and removed the
temporary scheduled task, UDP forward and isolated Wine prefix.
The new Windows and Linux launchers were built from frozen source graph
`be2cacd1`. Their executable hashes match the build receipts. The Windows
setup EXE, Windows ZIP and Linux AppImage passed archive checksum checks.
The unpacked inventories match 393 locked files on Windows and 554 on Linux,
including 136 identical shared files. The Linux launcher and setup passed
the glibc 2.35 limit across 200 and 389 ELF files, respectively. The exact
packaged Linux setup matched the binary captured in English at 100% and in
German at 200% on private Xvfb. The Linux AppImage repaired the isolated
installation and verified all four campaign variants, five unchanged
configuration and save files, and one managed application menu entry.
The installed launcher opened in English at 100% and German at 200% with
the correct build identifier and a visible primary action. In the host
view the Tailscale button is clipped at the bottom by the scroll area's lower
edge at the default window size. The native Windows 11 repair passed and
preserved eight configuration and save files. Both shortcuts target the
updated launcher and exactly one CoDCoop entry appears in the Start menu.
The repeat campaign test used both repaired installations after verification
of the same launcher graph and all four campaign fingerprints. Both players
were live in the credits, which completed naturally after 843.5 seconds from
the observed Windows game start. The Linux guest restarted into United Fronts.
The test's Windows observer received HTTP 500 from WinRM before it could
confirm the new host and save a paired Intro sample. All three observed game
processes exited with code 0 without force during the transition and teardown.
The next observer retries transient
read-only failures and collects Windows memory samples separately from the
runtime polling. A test with simulated responses verifies that an HTTP 500 is retried and that
subsequent acceptance uses fresh paired state.
On a separate prepared Linux base installation, the earlier `bedc4275`
AppImage installed all four variants. Rollback
passed checks of 559 journal entries and 45 original files, preserved two test
files edited after installation and removed the managed menu entry. The
icon and rollback records remained on disk. Both setup entry points expose
rollback of an installation transaction. Full uninstall after one or more
updates still requires implementation and its own acceptance. /

**Stand der Paketreparatur.** Die SHA-256-Prüfung der lokalen Windows-Setup-EXE,
des Windows-ZIP und des Linux-AppImage war erfolgreich. Die entpackten
Pakete entsprachen den festgelegten Dateilisten mit 393 Windows- und 554
Linux-Dateien. Auch die 136 gemeinsamen Dateien waren identisch.
Das Linux-AppImage reparierte eine vorhandene isolierte Installation. Ihr Launcher
meldete den Quellstand `bedc4275`, und die Paketprüfung bestätigte alle vier
Kampagnenvarianten. Fünf vorhandene Konfigurations- und Spielstanddateien
behielten ihre Prüfsummen. Im isolierten Anwendungsmenü zeigte genau ein
verwalteter CoDCoop-Eintrag auf die reparierte Installation. Bei der
Übertragung in die Windows-VM meldete WinRM zunächst HTTP 500. Nach dem
Fortsetzen erreichte die Kopie im Gast die erwartete Dateigröße und das
Entpacken begann. Der Test startet das erst bei übereinstimmendem
Archiv-Hash im Gast. Das erste Entpacken lief im Gast nach dem
WinRM-Ausfall weiter. Ein zweiter Aufruf endete, weil der Zielordner
schon existierte. Der Wiederaufnahmelauf wartete auf das erste Entpacken
und bestätigte die Prüfsummen der entpackten EXE und der Runtime-Dateiliste
gegen das lokale Paket. Die Windows-Reparatur wurde erfolgreich beendet
und der Launcher meldete den Quellstand `bedc4275`. Alle acht erfassten
Konfigurations- und Spielstanddateien behielten ihre Prüfsummen. Die
separate Paketprüfung war erfolgreich. Windows meldete dieselben vier
Kampagnenprüfsummen wie Linux. Die Prüfung der Verknüpfungen fand den
korrekten Starter im Spielordner und einen alten Startmenüeintrag zum
früheren QA-Skript. Dieses Paket stammt aus der Zeit vor der gemeinsamen
Verknüpfungslogik für das unbeaufsichtigte Setup. Nach dem Abgleich der
installierten Builds und Prüfsummen startete die geplante Windows-Aufgabe
für den Abspannwechsel. Das Zeitlimit verstrich, bevor der Test einen
Spielprozess meldete. Die Nachprüfung bestätigte, dass der Worker erst
danach startete, den Stoppbefehl verarbeitete und sich beendete. Der
Wiederholungslauf verwendet
ein Skript, das den Launcher vor der Speichermessung startet und beide
Startschritte protokolliert. Der zweite Lauf meldete den nativen
Supervisor, erreichte das Zeitlimit aber ebenfalls vor dem Spielstart.
Der Supervisor brach die Prüfung ab und endete mit Exitcode 0. In der
Windows-Installation mit 420 Dateien änderte sich genau ein
Metadatenwert, der NTFS-Änderungszeitpunkt von `ddraw.dll`. Das Paket
prüfte dadurch alle Dateien erneut. Der aktuelle Quellstand hasht nur
Dateien mit geänderten Metadaten, wenn Cache, Installationsnachweis und
Dateiliste zusammenpassen. Ändert sich der Bestand während der Prüfung,
wird die aktualisierte Dateiliste für die Vollprüfung erfasst. Im
nativen Windows-Quelltest wurde nur `ddraw.dll` neu gehasht. Das dauerte
1,55 Sekunden. Die Folgeprüfung nutzte den aktualisierten Cache in
0,705 Sekunden. Der gemischte Lauf verwendet den geprüften Cache mit
dem bisherigen Paketlauncher. Der native Windows-Spielprozess wurde
nach 11,1 Sekunden beobachtet. Weitere 100 Sekunden später war der
UO-Abspann spielbereit. Der Linux-Gast trat über die lokale
QEMU-UDP-Weiterleitung bei. Der Abspann endete 708,6 Sekunden nach
Beobachtung des Windows-Spielstarts regulär. Rund 28 Sekunden nach dem
erfassten Ende wurden beide neu gestarteten Spielprozesse beobachtet. Beide Launcher-Worker
meldeten, dass sie in United Fronts fortgesetzt hatten. Der lokale
Testbeobachter endete mit Exitcode 143, bevor er den gemeinsamen Endzustand
gespeichert hatte. Der gespeicherte Linux-Spielstatus zeigt, dass der Gast
bei Intro beigetreten war und die Mission angezeigt wurde. Die nachträgliche
Windows-Probe zeigt Intro mit einem Spieler nach dem Ende des Gasts.
Die gleichzeitige Bestätigung beider Spieler und die reguläre Testabnahme
sind noch offen. Beim Aufräumen endete der Windows-Worker nachweislich mit
Exitcode 0. Die geplante Testaufgabe, die UDP-Weiterleitung und der isolierte
Wine-Prefix wurden entfernt. Beide neuen Launcher wurden aus dem
festgehaltenen Quellstand `be2cacd1` gebaut. Ihre Programmdateien stimmen
mit den Build-Prüfsummen überein. Beim Linux-Launcher hielten alle 200
ELF-Dateien die glibc-Grenze 2.35 ein. Beim Linux-Setup hielten 389
ELF-Dateien dieselbe Grenze ein. Die Windows-Setup-EXE, das Windows-ZIP
und das Linux-AppImage bestanden die Archiv-Prüfsummenprüfung. Die
entpackten Dateilisten stimmen mit 393 festgelegten Dateien unter Windows
und 554 unter Linux überein. Darunter sind 136 identische gemeinsame
Dateien. Das paketierte Linux-Setup stimmt mit der auf einem privaten
Xvfb-Bildschirm erfassten Programmdatei überein, auf Englisch bei 100 %
und auf Deutsch bei 200 %. Das Linux-AppImage reparierte die isolierte
Installation. Die Prüfung bestätigte alle vier Kampagnenvarianten,
fünf unveränderte Konfigurations- und Spielstanddateien und einen
verwalteten Anwendungsmenüeintrag. Der installierte Launcher öffnete
sich auf Englisch bei 100 % und auf Deutsch bei 200 % mit korrekter
Buildkennung und sichtbarer Hauptaktion. In der Host-Ansicht schneidet
der untere Rand des Scrollbereichs den Tailscale-Knopf bei Standardgröße
unten an. Die native Reparatur unter Windows 11 war erfolgreich. Acht
Konfigurations- und Spielstanddateien blieben unverändert. Beide
Verknüpfungen führen zum aktualisierten Launcher. Im Startmenü steht
genau ein CoDCoop-Eintrag. Für den erneuten Kampagnentest bestätigten beide
reparierten Installationen denselben Launcher-Build und alle vier
Kampagnenprüfsummen. Beide Spieler waren im Abspann verbunden. Der Abspann
endete regulär 843,5 Sekunden nach Beobachtung des Windows-Spielstarts.
Der Linux-Gast startete United Fronts. Beim Auslesen meldete WinRM HTTP 500,
bevor der Test den neuen Host und den gemeinsamen Zustand in Intro
bestätigen konnte. Alle drei beobachteten Spielprozesse endeten beim Wechsel
und Aufräumen regulär mit Exitcode 0. Der nächste Test wiederholt vorübergehend fehlgeschlagene
Leseabfragen und liest die Windows-Speicherwerte getrennt vom Spielstatus aus.
Ein Test mit simulierten Antworten prüft, dass nach HTTP 500 neue Daten beider Spieler zur Abnahme
verwendet werden. In einer separaten vorbereiteten
Linux-Basisinstallation installierte das frühere AppImage `bedc4275`
alle vier Varianten. Nach dem Rollback
wurden 559 Journaleinträge und 45 Originaldateien überprüft. Die zwei
nach der Installation bearbeiteten Testdateien blieben erhalten, und der
verwaltete Menüeintrag wurde entfernt. Das Symbol und die Rollback-Daten
blieben auf dem Datenträger. Beide Installer bieten das Zurücksetzen einer
Installationstransaktion an. Die vollständige Deinstallation nach einem
oder mehreren Updates braucht noch eine Umsetzung und eine eigene Abnahme.

[Package checksums / Paketprüfsummen](../run/qa-mainline064-run4/evidence/package-checksums.log) ·
[Package inventories / Paketdateilisten](../run/qa-mainline064-run4/evidence/package-content.json) ·
[Linux repair / Linux-Reparatur](../run/qa-mainline064-run4/evidence/linux-update-result.json) ·
[Linux application menu / Linux-Anwendungsmenü](../run/qa-mainline064-run4/evidence/linux-shortcuts.json) ·
[Linux fresh install and rollback / Linux-Neuinstallation und Rollback](../run/qa-mainline064-run4/evidence/linux-clean-rollback-result.json) ·
[Initial Windows transfer / Erster Windows-Transfer](../run/qa-mainline064-run4/evidence/windows-update-driver.log) ·
[Windows archive extraction / Entpacken des Windows-Archivs](../run/qa-mainline064-run4/evidence/windows-extract-process-recheck.log) ·
[Recovered Windows package / Wiederaufgenommenes Windows-Paket](../run/qa-mainline064-run4/evidence/windows-package-retry-transfer-reattached.json) ·
[Native repair / Native Reparatur](../run/qa-mainline064-run4/evidence/windows-package-retry-repair.log) ·
[Windows runtime validation / Windows-Runtime-Prüfung](../run/qa-mainline064-run4/evidence/windows-package-retry-validated.json) ·
[Windows shortcut probe / Prüfung der Windows-Verknüpfungen](../run/qa-mainline064-run4/evidence/windows-package-retry-shortcuts.json) ·
[Mixed startup timeout / Zeitlimit beim gemischten Spielstart](../run/qa-mainline064-run4/evidence/mixed-credits-reconnect.json) ·
[Windows cleanup probe / Windows-Nachprüfung](../run/qa-mainline064-run4/evidence/mixed-windows-terminal-probe.log) ·
[Late worker exit / Beendeter verspäteter Worker](../run/qa-mainline064-run6/evidence/windows-draining-prior-worker.log) ·
[Retry startup events / Startereignisse der Wiederholung](../run/qa-mainline064-run6/evidence/mainline-candidate-host-events.jsonl) ·
[Actual native cache stamps / Metadaten des nativen Prüfcaches](../run/qa-mainline064-run6/evidence/native-start-cache-snapshot.json) ·
[Native incremental check / Native Einzeldateiprüfung](../run/qa-mainline064-run6/evidence/native-incremental-verification.json) ·
[Incremental verification regressions / Regression der Einzeldateiprüfung](../run/qa-mainline064-run6/evidence/incremental-verification-source-tests.log) ·
[Launcher startup feedback / Launcher-Rückmeldung beim Start](../run/qa-mainline064-run6/evidence/launch-progress-gui-tests.log) ·
[Mixed replay with verified cache / Gemischter Lauf mit geprüftem Cache](../run/qa-mainline064-run7/evidence/mixed-credits-reconnect.json) ·
[Mixed run terminal recovery / Nachprüfung des gemischten Laufs](../run/qa-mainline064-run7/evidence/mixed-terminal-recovery.json) ·
[Frozen startup sources / Festgehaltener Start-Quellstand](../run/qa-mainline064-run8/evidence/changed-source.sha256) ·
[Launcher build hashes and Linux ABI / Launcher-Prüfsummen und Linux-ABI](../run/qa-mainline064-run8/evidence/launcher-build-coherence.json) ·
[Updated package checksums / Aktualisierte Paketprüfsummen](../run/qa-mainline064-run8/evidence/package-checksums.log) ·
[Updated package inventories / Aktualisierte Paketdateilisten](../run/qa-mainline064-run8/evidence/package-content.json) ·
[Linux setup scaling / Skalierung des Linux-Setups](../run/qa-mainline064-run8/evidence/linux-setup-frozen-scaling.json) ·
[Linux setup ABI / Linux-Setup-ABI](../run/qa-mainline064-run8/evidence/linux-setup-abi.json) ·
[Updated Linux repair / Aktualisierte Linux-Reparatur](../run/qa-mainline064-run8/evidence/linux-update-result.json) ·
[Updated Linux menu entry / Aktualisierter Linux-Menüeintrag](../run/qa-mainline064-run8/evidence/linux-shortcuts.json) ·
[Updated native Windows repair / Aktualisierte native Windows-Reparatur](../run/qa-mainline064-run8/evidence/windows-update-result.json) ·
[Updated Windows shortcuts / Aktualisierte Windows-Verknüpfungen](../run/qa-mainline064-run8/evidence/windows-package-retry-shortcuts.json) ·
[Mixed package run / Plattformübergreifender Pakettest](../run/qa-mainline064-run8/evidence/mixed-credits-reconnect.json) ·
[Observer recovery test / Wiederholung fehlgeschlagener Statusabfragen](../run/qa-mainline064-run10/evidence/observer-retry-source-test.log) ·
[Installed launcher, English at 100% / Installierter Launcher, Englisch bei 100 %](../run/qa-mainline064-run8/evidence/linux-launcher-frozen-en-1.png) ·
[Installed launcher, German at 200% / Installierter Launcher, Deutsch bei 200 %](../run/qa-mainline064-run8/evidence/linux-launcher-frozen-de-2.png)

**Connection method in the shared launcher.** The host now chooses the
connection method beside the other play settings. Home network is the
initial selection. Each method displays its own address and action.
Selecting Tailscale opens its setup steps immediately. Guests still paste
the host address and can open the Tailscale guide when they need it.
The German and English connection guides show the new host flow. The
Linux source GUI passed 38 launcher tests and the session supervisor
passed 20 tests. The source regression suite passed 403 tests and skipped 47.
Private Xvfb captures show the first-time Tailscale
installation action fully visible at 100% in English and 200% in German.
Both launchers built as source graph `7e12188b`. A Wine GUI check of the
Windows executable showed the new selector in English and German. It
rendered both windows at 740 × 650 pixels. Checksums pass for the setup EXE,
Windows ZIP and Linux AppImage. The extracted inventories verify 393
locked Windows files and 554 locked Linux files, including 136 identical
shared files. Each package also contains one approved active locale
outside the lock.
The next setup build reuses this pinned launcher and runtime with the new
name validation. The native installed-app retest remains open. /

**Verbindungsweg im gemeinsamen Launcher.** Der Host wählt den
Verbindungsweg direkt bei den Spieleinstellungen. Heimnetz ist
vorausgewählt. Jeder Verbindungsweg zeigt seine Adresse und die passende
Aktion. Bei Tailscale öffnet sich die Einrichtung direkt. Mitspieler fügen
wie bisher die Host-Adresse ein und können bei Bedarf die Tailscale-Anleitung
öffnen. Die deutsche und englische Verbindungsanleitung zeigen den neuen
Ablauf für den Host. Die Linux-Oberfläche aus dem Quellstand bestand 38
Launcher-Tests, der Sitzungshelfer 20 Tests. Im gesamten Quellstand
waren 403 Tests erfolgreich und 47 wurden übersprungen. Auf einem privaten Xvfb-Bildschirm
war die Schaltfläche für die Erstinstallation von Tailscale auf Englisch
bei 100 % und auf Deutsch bei 200 % vollständig sichtbar. Beide Launcher
wurden mit Quellstand `7e12188b` gebaut. Die Windows-Programmdatei zeigte
unter Wine die neue Auswahl auf Englisch und Deutsch. Beide Fenster
hatten 740 × 650 Pixel. Die Prüfsummen für Setup-EXE, Windows-ZIP und
Linux-AppImage stimmen. Die Dateilisten bestätigen 393 festgelegte
Windows-Dateien und 554 festgelegte Linux-Dateien, darunter 136 identische
gemeinsame Dateien. Jedes Paket enthält zusätzlich eine freigegebene
aktive Sprachdatei außerhalb der festgelegten Liste. Das nächste
Setup verwendet dieselben festgelegten Launcher- und Spieldateien und
enthält die neue Namensprüfung. Der native Test der installierten Anwendung
steht aus.

[Launcher tests / Launcher-Tests](../run/qa-launch-connection-run1/evidence/launcher-gui-tests.log) ·
[Session supervisor tests / Tests des Sitzungshelfers](../run/qa-launch-connection-run1/evidence/launcher-supervisor-tests.log) ·
[Source regression / Regression im Quellstand](../run/qa-launch-connection-run1/evidence/source-regression.log) ·
[Windows build receipt / Windows-Buildnachweis](../run/qa-mainline064-run9/evidence/launcher-windows-build.json) ·
[Linux build receipt / Linux-Buildnachweis](../run/qa-mainline064-run9/evidence/launcher-linux-build.json) ·
[Windows launcher under Wine / Windows-Launcher unter Wine](../run/qa-mainline064-run9/evidence/launcher-frozen-windows-de-2.png) ·
[Package checksums / Paketprüfsummen](../run/qa-mainline064-run9/evidence/package-checksums.log) ·
[Exact package inventories / Genaue Paketdateilisten](../run/qa-mainline064-run9/evidence/package-content.json) ·
[English Tailscale setup at 100% / Englische Tailscale-Einrichtung bei 100 %](../run/qa-launch-connection-run1/evidence/host-en-1-tailscale.png) ·
[German Tailscale setup at 200% / Deutsche Tailscale-Einrichtung bei 200 %](../run/qa-launch-connection-run1/evidence/host-de-2-tailscale.png)

**Shortcut cleanup after rollback.** The source change removes the
bundled Linux icon when rollback removes the matching application entry.
The installer tests cover the bundled icon, a replacement icon and a
symbolic link. On Windows, the setup wizard and unattended setup now
share the Start menu update and rollback logic. The rebuilt Windows
executable removed an owned shortcut on rollback under Wine and kept
a shortcut pointing elsewhere. The packaged retest on Linux and the
native Windows retest are pending. /

**Verknüpfungen beim Rollback aufräumen.** Die Änderung im Quellcode
entfernt das mitgelieferte Linux-Symbol, wenn der Rollback den
zugehörigen Menüeintrag entfernt. Die Installer-Tests decken das
mitgelieferte Symbol, ein ersetztes Symbol und einen symbolischen Link ab.
Unter Windows nutzen Assistent und unbeaufsichtigtes Setup dieselbe
Logik zum Aktualisieren und Entfernen des Startmenüeintrags. Im
Wine-Test entfernte die neu gebaute Windows-EXE die eigene Verknüpfung
und erhielt eine Verknüpfung mit einem anderen Ziel. Der Pakettest
unter Linux und die Prüfung unter nativem Windows stehen noch aus.

[Linux installer tests / Linux-Installer-Tests](../run/qa-mainline064-run4/evidence/linux-rollback-icon-source-tests.log) ·
[Windows shortcut rollback under Wine / Rücknahme der Windows-Verknüpfung unter Wine](../run/qa-mainline064-run4/evidence/windows-shortcut-rollback-wine.log)

The Linux rollback source now checks the entire selected journal before
restoring files. Duplicate destinations and paths redirected through
symbolic links stop the rollback. The tests confirm that a rejected
journal retains the installed file and that a linked player file keeps
its original bytes. New Linux journals record SHA-256 hashes
of the original backup and the installed file. Rollback checks both and retains
the legacy path for older journals. The launcher-generated profile and
verification cache can change during ordinary use. Their current hashes
are exempt from the comparison. Linux setup now supports `--uninstall`
with a dry run for a verified history. The terminal regression covered
two transactions, preserved later settings and a save, removed managed
launchers and the menu entry, and restored the original file. Separate
checks cover an edit between installs and recovery after a simulated
write error. The full Linux test used the source setup with the extracted
0.6.4 payload. It verified all four campaign variants after install and
repair, then checked 45 original paths and two personal files after
uninstall. The menu entry and icon were removed. Older histories stay
available through single-transaction rollback.

The rebuilt Windows setup records prior transactions in the same journal
and can uninstall a chain with a verified original baseline. Its
unattended preview and uninstall passed under Wine with synthetic
two-transaction data, including protection of an edited runtime file and
preservation of a personal config and save. The rewritten journal
records the uninstall and the owned Start menu shortcut is removed.
An additional Wine check used the production journal writer to record
an install and update, roll back, update again and uninstall.
Both setup wizards now offer **Uninstall …** and show the selected game
folder before confirmation. The Linux Qt run exercised the English and
German paths, including cancellation and the actual source backend.
The rebuilt Windows GUI under Wine also exercised cancellation and the
installer worker through completion. Native Windows testing and the
Linux AppImage retest remain open. /

Der Linux-Rollback prüft im Quellstand das gesamte ausgewählte Journal vor
der Wiederherstellung. Doppelte Zielpfade und über symbolische Links
umgeleitete Pfade brechen den Vorgang ab. Die Tests bestätigen, dass ein
abgewiesenes Journal die installierte Datei erhält und eine verlinkte
Spielerdatei ihre ursprünglichen Inhalte behält. Die neuen Linux-Journale
erfassen SHA-256-Prüfsummen der Originalsicherung und
der installierten Datei. Der Rollback prüft beides und unterstützt weiterhin
ältere Journale. Das vom Launcher erzeugte Profil und der Prüfcache können
sich im normalen Betrieb ändern. Ihre aktuellen Prüfsummen sind vom
Vergleich ausgenommen. Das Linux-Setup bietet jetzt `--uninstall` mit
Vorschau für einen prüfbaren Installationsverlauf. Der Terminaltest
nahm zwei Transaktionen zurück, erhielt später geänderte Einstellungen
und einen Spielstand, entfernte die verwalteten Starter und den
Menüeintrag und stellte die Originaldatei wieder her. Weitere Tests decken
eine Änderung zwischen den Installationen und die Wiederherstellung nach
einem simulierten Schreibfehler ab. Im vollständigen Linux-Test
verwendete das Setup aus dem Quellcode die entpackten Dateien des
0.6.4-Pakets. Nach Installation und Reparatur wurden alle vier
Kampagnenvarianten bestätigt. Nach der Deinstallation wurden 45
Originalpfade und zwei persönliche Dateien geprüft. Menüeintrag und
Symbol wurden entfernt. Für ältere Journale bleibt der einzelne
Rollback verfügbar.

Das neu gebaute Windows-Setup behält frühere Transaktionen im selben
Journal und kann sie bei belegtem Ausgangszustand zurücknehmen.
Die Vorschau und die Deinstallation bestanden unter Wine mit zwei
simulierten Transaktionen. Der Test bestätigte den Schutz einer
bearbeiteten Runtime-Datei, den Erhalt einer Konfiguration und eines
Spielstands sowie die Entfernung der zugehörigen Startmenü-Verknüpfung.
Ein weiterer Wine-Test nutzte die Journalfunktion des Installers für
Installation, Update, Rollback, erneutes Update und Deinstallation.
Beide Assistenten bieten jetzt **Deinstallieren …** an und zeigen den
ausgewählten Spielordner vor der Bestätigung. Der Linux-Qt-Test prüfte
den englischen und deutschen Ablauf mit Abbruch und Aufruf des
tatsächlichen Backends. Die neu gebaute Windows-Oberfläche wurde unter
Wine ebenfalls bis zum Abbruch und bis zum erfolgreichen Abschluss
getestet. Die Prüfung unter nativem Windows und der Linux-AppImage-Test
stehen noch aus.

[Linux rollback preflight / Vorprüfung beim Linux-Rollback](../run/qa-mainline064-run4/evidence/linux-rollback-preflight-source-tests.log) ·
[Linux journal checksums / Prüfsummen im Linux-Journal](../run/qa-mainline064-run4/evidence/linux-ownership-journal-tests.log) ·
[Linux uninstall tests / Linux-Deinstallationstests](../run/qa-mainline064-run4/evidence/linux-uninstall-source-tests.log) ·
[Linux uninstall with package data / Linux-Deinstallation mit Paketdaten](../run/qa-mainline064-run4/evidence/linux-uninstall-source-result.json) ·
[Windows uninstall under Wine / Windows-Deinstallation unter Wine](../run/qa-mainline064-run4/evidence/windows-uninstall-wine.log) ·
[Windows journal history under Wine / Windows-Journalverlauf unter Wine](../run/qa-mainline064-run4/evidence/windows-uninstall-written-journals-wine.log) ·
[Linux confirmation in German / Linux-Bestätigung auf Deutsch](../run/qa-mainline064-run4/evidence/linux-uninstall-confirm-de.png) ·
[Linux GUI flow / Linux-Dialogablauf](../run/qa-mainline064-run4/evidence/linux-uninstall-gui-de.log) ·
[Windows GUI under Wine / Windows-Oberfläche unter Wine](../run/qa-mainline064-run4/evidence/windows-uninstall-gui-wine.log)

**Package refresh for uninstall.** The next local Windows ZIP and Linux
AppImage build from a frozen setup snapshot. The launcher source graph
`bedc4275` and both runtime locks match the previous package pair. The
Windows setup executable in the new package set passed the English GUI
test under Wine, including cancellation and successful uninstall. Two
local builds with the same pinned inputs produced identical EXE bytes.
The same executable passed uninstall on native Windows 11 with two
synthetic journal transactions. Preview left files unchanged and uninstall
restored the original runtime and preserved both personal files. The
Windows archive contains the same EXE and runtime lock. SHA-256 validation
passed for the Windows EXE and ZIP and the Linux AppImage. The extracted
inventory check passed. The exact extracted AppImage passed installation,
repair, uninstall preview and uninstall. The check covered 559 managed
paths after uninstall, 45 original paths, two personal test files and
removal of the managed application-menu entry and icon. /

**Neue Pakete für die Deinstallation.** Die nächste lokale Windows-ZIP
und das Linux-AppImage verwenden einen festgehaltenen Setup-Quellstand.
Der Launcher-Quellstand `bedc4275` und beide Runtime-Dateilisten
entsprechen dem vorherigen Paketpaar. Die Windows-Setup-EXE für die
neuen Pakete bestand unter Wine den englischen Oberflächentest mit
Abbruch und erfolgreicher Deinstallation. Zwei lokale Builds mit
denselben festgelegten Eingaben ergaben dieselbe EXE. Dieselbe EXE
bestand unter nativem Windows 11 die Deinstallation mit zwei
synthetischen Journaltransaktionen. Die Vorschau änderte keine Dateien.
Die Deinstallation stellte die ursprüngliche Runtime wieder her und
erhielt beide persönlichen Dateien. Die Windows-ZIP enthält dieselbe
EXE und dieselbe Runtime-Dateiliste. Die SHA-256-Prüfung für Windows-EXE,
Windows-ZIP und Linux-AppImage war erfolgreich. Die Prüfung der
entpackten Dateilisten war erfolgreich. Das exakt entpackte AppImage
bestand Installation, Reparatur, Vorschau und Deinstallation. Nach der
Deinstallation wurden 559 verwaltete Pfade, 45 Originalpfade und zwei
persönliche Testdateien geprüft. Menüeintrag und Symbol wurden entfernt.

[Frozen setup source checksums / Prüfsummen der Setup-Quellen](../run/qa-mainline064-run5/evidence/setup-source.sha256) ·
[New Windows EXE under Wine / Neue Windows-EXE unter Wine](../run/qa-mainline064-run5/evidence/windows-exact-exe-gui-wine.log) ·
[Local EXE reproduction / Lokaler Wiederholungsbuild der EXE](../run/qa-mainline064-run5/evidence/windows-exe-reproducibility.json) ·
[Native Windows uninstall / Native Windows-Deinstallation](../run/qa-mainline064-run5/evidence/windows-exact-native-uninstall.json) ·
[ZIP against the tested EXE / ZIP-Abgleich mit der getesteten EXE](../run/qa-mainline064-run5/evidence/windows-zip-tested-exe.json) ·
[Package checksums / Paketprüfsummen](../run/qa-mainline064-run5/evidence/package-checksums.log) ·
[Extracted inventories / Entpackte Dateilisten](../run/qa-mainline064-run5/evidence/package-content.json) ·
[AppImage install, repair and uninstall / AppImage-Installation, Reparatur und Deinstallation](../run/qa-mainline064-run5/evidence/linux-uninstall-package-result.json)

The completed Linux AppDir bundle passed the GLIBC 2.35 ABI gate across
389 ELF files. With the built setup executable, the first page rendered at
720 × 580 in English at 100% and 1440 × 1160 in German at 200% on a
private Xvfb display. All folder and maintenance buttons fit in both
captures. The executable and backend extracted from the AppImage
matched the application tested for scaling and its frozen source.
The full payload comparison and reinstall test are separate checks. /

Das gebaute Linux-AppDir bestand die ABI-Prüfung für glibc 2.35 mit
389 ELF-Dateien. Die erste Seite des gebauten Setups wurde in einem
privaten Xvfb-Display auf Englisch bei 100 % mit 720 × 580 und auf Deutsch
bei 200 % mit 1440 × 1160 dargestellt. In beiden Aufnahmen passen alle
Schaltflächen zur Ordnerauswahl und Wartung ins Fenster. Die aus dem
AppImage entpackte Setup-Datei entsprach der getesteten Anwendung,
und ihr Backend stimmte mit dem festgehaltenen Quellstand überein.
Die vollständige Paketprüfung und der erneute Installationstest
sind eigene Prüfschritte.

[Linux setup ABI / Linux-Setup-ABI](../run/qa-mainline064-run5/evidence/linux-setup-abi.json) ·
[Linux setup scaling / Skalierung des Linux-Setups](../run/qa-mainline064-run5/evidence/linux-setup-frozen-scaling.json) ·
[German setup at 200% / Deutsches Setup bei 200 %](../run/qa-mainline064-run5/evidence/linux-setup-frozen-de-2.png) ·
[Extracted AppImage setup / Entpacktes AppImage-Setup](../run/qa-mainline064-run5/evidence/linux-appimage-setup-exact.json)

A new local Python regression run completed 447 tests with 400 passes
and 47 skips. Skips include platform-specific Windows checks and
opt-in QA fixtures. /

Der erneute lokale Python-Regressionslauf umfasste 447 Tests mit
400 bestandenen und 47 übersprungenen Prüfungen. Zu den übersprungenen
Tests zählen Windows-spezifische Prüfungen und Tests, die eine separat
aktivierte Testumgebung brauchen.

[Source regression / Quellcode-Regression](../run/qa-mainline064-run5/evidence/source-regression-run5.log)

**Windows language repair.** The current source keeps active English
language files whose hashes already match the packaged originals. It
continues to restore damaged English files and remove the old language
files on a switch. Wine verified this behavior with an English file kept
at the same inode, a repaired file and corrupted source rejection.
The change is newer than the refreshed Windows ZIP. /

**Windows-Sprachreparatur.** Der aktuelle Quellstand behält aktive
englische Sprachdateien, deren Prüfsummen bereits mit dem Paket
übereinstimmen. Er repariert weiterhin beschädigte englische Dateien
und entfernt beim Sprachwechsel die alten Sprachdateien. Der Wine-Test
bestätigte eine unverändert beibehaltene Datei, eine reparierte Datei
und den Abbruch bei beschädigten Quelldaten. Die Änderung ist jünger
als die neu gebaute Windows-ZIP.

[Language repair under Wine / Sprachreparatur unter Wine](../run/qa-mainline064-run5/evidence/windows-locale-repair-under-wine.log)

**MEGA input archive and installer delivery.** The user identified their
MEGA folder “COD1+United. O.” as the archive for the separately packaged
`Call-of-Duty-UO-Coop-Ready.zip`, `CoD-SP-Extras.zip`, and
`CoD-UO-German-Language.zip`. The folder inventory was observed in the
user's screenshot. Its files have yet to be checked against
the pinned SHA-256 hashes in [the package manifest](../content/variants.json).
The current Windows ZIP and Linux AppImage include the staged CoDCoop
suite with its campaign extras. They are built from local, verified
inputs. The current installer fallback downloads refer to the pinned
GitHub v0.5.4 assets. Keep the original CoD installation requirement and
the outstanding redistribution evidence in the release audit. /

**MEGA-Quellarchiv und Auslieferung der Installer.** Der Nutzer hat seinen
MEGA-Ordner „COD1+United. O.“ als Archiv für die separat gepackten ZIPs
`Call-of-Duty-UO-Coop-Ready.zip`, `CoD-SP-Extras.zip` und
`CoD-UO-German-Language.zip` bestätigt. Die Ordnerliste ist im Screenshot
des Nutzers belegt. Der Abgleich der MEGA-Dateien mit den SHA-256-Werten
im [Paketmanifest](../content/variants.json) steht aus. Das aktuelle
Windows-ZIP und das Linux-AppImage enthalten die vorbereitete CoDCoop-Suite
mit Kampagnenextras. Der Build verwendet lokal geprüfte Eingaben. Für
Nachladedaten verweisen die aktuellen Installer auf die festgelegten
GitHub-Dateien aus v0.5.4. Die eigene CoD-Installation bleibt Voraussetzung.
Der Nachweis zur Weitergabe der Drittinhalte steht weiterhin aus.

**Rust migration direction for launcher and setup.** The user wants both
applications on Windows and Linux to move to Rust. Migration has not started. Both launcher builds currently share Python/Qt
source. Windows setup is native C++, and Linux setup uses Python and Qt.
Two applications could share a Rust library for verification, profiles and
session startup. Compare a complete verify, repair and launch prototype on
the same Windows and Linux fixtures. Full migration acceptance would also
cover rollback, shortcuts, Steam and Wine integration, campaign changes and
the Linux ABI requirement.
The 0.6.4 package run continues with the current implementation. /

**Rust-Portierung für Launcher und Setup.** Der Nutzer möchte beide
Programme unter Windows und Linux auf Rust umstellen. Die Portierung wurde
noch nicht begonnen. Beide Launcher verwenden
derzeit gemeinsame Python-/Qt-Quellen. Das Windows-Setup ist in C++
geschrieben, das Linux-Setup nutzt Python und Qt. Eine gemeinsame
Rust-Bibliothek könnte Prüfung, Profile und Sitzungsstart für beide
Programme bündeln. Einen durchgängigen Prototyp für Prüfung, Reparatur und
Spielstart auf denselben Windows- und Linux-Testinstallationen vergleichen.
Zur vollständigen Migrationsabnahme gehören auch Rollback, Verknüpfungen,
Steam- und Wine-Integration, Kampagnenwechsel und die Linux-ABI.
Der Paketlauf für 0.6.4 läuft mit der aktuellen Umsetzung weiter.

**Linux windowed graphics follow-up.** A cold 800×600 windowed launch
reproduced the OpenGL error with the installed `876a1c62` launcher. Wine
loaded OpenGL successfully. The engine rejected modes 6, 4 and 3 before
opening a window. The same installed package rendered 800×600 when the
test passed the custom mode and dimensions before engine startup. The
updated source launcher now forwards the saved dimensions for an explicit
custom window size on UO under Wine. The source worker loaded Pathfinder
at 800×600 with the original minimal profile and a runner that only added
logging and an FPS cap. The rebuilt stand-alone Linux launcher
`dcbd6030` repeated the 800×600 start and clean exit using the same
installed game. Pathfinder also loaded and shut down normally at
1920×1080, 1920×1200, 2560×1440, 3440×1440, 3840×2160 and 5120×1440 on
isolated Xvfb with llvmpipe. The first 4K run exceeded the probe's deadline.
In the 4K retry, client initialization took 95.85 seconds and the game quit cleanly.
Physical displays and desktop switching remain separate tests. Fullscreen,
automatic mode, and other campaign profiles have unit coverage. The full
suite recorded 432 cases with 385 passes and 47 skips. The fix is included
in package candidate `9256bdc2`. The display matrix above covers the
standalone launcher `dcbd6030`. /

**Nachprüfung zum Linux-Fenstermodus.** Ein Kaltstart im Fenster mit
800 × 600 reproduzierte den OpenGL-Fehler im installierten Launcher
`876a1c62`. Wine lud OpenGL erfolgreich. Vor dem Öffnen des Fensters
wies die Engine die Modi 6, 4 und 3 zurück. Mit frühzeitig angegebenem
benutzerdefiniertem Modus und denselben Abmessungen stellte das gleiche
Paket 800 × 600 dar. Der aktualisierte Launcher übergibt im Quellstand
eine explizit gespeicherte benutzerdefinierte Fenstergröße für UO unter
Wine. Der Sitzungshelfer aus dem Quellstand lud Pathfinder bei 800 × 600
mit dem ursprünglichen kurzen Profil. Der Runner ergänzte nur Protokollierung
und ein FPS-Limit. Der neu gebaute eigenständige Linux-Launcher
`dcbd6030` startete das gleiche installierte Spiel bei 800 × 600 und
beendete es regulär. Auf isoliertem Xvfb mit llvmpipe lud Pathfinder auch
bei 1920 × 1080, 1920 × 1200, 2560 × 1440, 3440 × 1440, 3840 × 2160
und 5120 × 1440 und beendete sich regulär. Der erste 4K-Lauf überschritt
das Testzeitlimit. Beim zweiten Lauf brauchte die Client-Initialisierung
95,85 Sekunden, danach endete das Spiel sauber. Physische Displays und
Desktop-Wechsel bleiben eigene Prüfungen. Unit-Tests decken Vollbild,
automatische Moduswahl und die Einstellungen anderer Kampagnen ab. Die
gesamte Suite umfasste 432 Fälle, davon 385 bestanden und 47 übersprungen.
Die Korrektur ist im Paketkandidaten `9256bdc2` enthalten. Die oben
genannte Auflösungsmatrix gilt für den eigenständigen Launcher `dcbd6030`.

[Failed mode selection / Fehlgeschlagene Moduswahl](../run/qa-release064-run4/evidence/linux-renderer-diagnostic/console.log) ·
[Successful explicit 800×600 mode / Erfolgreicher expliziter Modus](../run/qa-release064-run4/evidence/linux-renderer-explicit800/console.log) ·
[Source-worker runtime check / Laufzeitprüfung des Sitzungshelfers aus dem Quellstand](../run/qa-release064-run4/evidence/linux-renderer-source-fix/linux-packaged-startup.json) ·
[Frozen launcher runtime check / Laufzeitprüfung des gebauten Launchers](../run/qa-release064-run5/evidence/linux-renderer-frozen-fix/linux-packaged-startup.json) ·
[Window size matrix / Fenstermodus-Matrix](../run/qa-release064-run5/evidence/linux-display-matrix/result.json) ·
[Full regression suite / Vollständige Regressionstests](../run/qa-release064-run4/evidence/linux-early-video-final-regression.log)

**Previous QA build.** Both packages from the previous 0.6.4 run use launcher graph `f400af5c`.
The four missing English archives were restored from the previous Windows
ZIP to the isolated input and rechecked against the pinned sizes and
SHA-256 hashes. Windows and Linux staging then passed. Both artifact hashes
were verified. The Windows ZIP contents match the staged lock, including the
installed English menu pack checked against its canonical copy. The Linux
AppImage passed clean installation on verified original inputs. Its launcher
reported `f400af5c`, verified all four variants and showed the German UI.
The Linux launcher and setup passed the glibc 2.35 check. The local Python
suite ran 429 cases with 382 passes and 47 skips. Native Windows setup in
unattended mode passed. The installed Windows launcher reported `f400af5c`,
and an independent check verified all four variants. Interactive Windows
setup and the remaining release checks are still open. The native Windows
host and Linux guest completed the mixed recovery scenario below. /

**Vorheriger Testbuild.** Beide Pakete des vorherigen 0.6.4-Laufs verwenden den Launcher-Stand
`f400af5c`. Die vier fehlenden englischen Archive wurden aus der vorherigen
Windows-ZIP im isolierten Build-Eingang bereitgestellt und erneut gegen
die festgelegten Größen und SHA-256-Hashes geprüft. Danach bestand die
Zusammenstellung für Windows und Linux. Beide Paketprüfsummen stimmen.
Der Inhalt der Windows-ZIP entspricht der Dateiliste mit Prüfsummen.
Das aktive englische Menüpaket wurde gegen seine kanonische Kopie geprüft.
Das Linux-AppImage bestand die Neuinstallation auf geprüften Originaldateien.
Der Launcher meldete `f400af5c`, bestätigte alle vier Varianten und zeigte
die deutsche Oberfläche. Linux-Launcher und Setup bestanden die Prüfung
gegen glibc 2.35. Die lokale Python-Suite umfasste 429 Fälle, davon 382
bestanden und 47 übersprungen. Das native Windows-Setup ohne
Benutzereingaben bestand. Der installierte Windows-Launcher meldete
`f400af5c`. Eine separate Prüfung bestätigte alle vier Varianten.
Der interaktive Windows-Installationsassistent und die übrige Paketabnahme
stehen aus. Der gemischte Wiederbeitritt mit Windows-Host und Linux-Gast
gelang im unten beschriebenen Lauf.

[Package hashes / Paketprüfsummen](../run/qa-release064-run3/installers/SHA256SUMS) ·
[English inputs / Englische Eingaben](../run/qa-release064-run3/evidence/english-baseline-restored.log) ·
[Windows ZIP contents / Inhalt der Windows-ZIP](../run/qa-release064-run3/evidence/windows-package-content.json) ·
[Linux installed suite / Installierte Suite unter Linux](../run/qa-release064-run3/evidence/linux-package-validated.json) ·
[Linux launcher / Linux-Launcher](../run/qa-release064-run3/evidence/linux-package-menu-launch-de.png) ·
[Source tests / Quellstandtests](../run/qa-release064-run3/evidence/python-full.log)

**Nameplate tests before packaging.** The range, scaling and local menu
toggle were tested in the runtime before packaging. Two real game instances on one
Linux/Wine host showed names by default and confirmed that disabling names on
the guest left the host's display unchanged. The game saved and reloaded the
choice through `writeconfig` and `exec`. A full restart, visual checks of
the German and English menu and verification in the Windows package remain
open. The newer source regression run recorded 429 cases, with 382 passes
and 47 skips. Steam names can already lose characters during Latin-1
conversion. The other configuration, wire, lobby and glyph limits still
need end-to-end verification. /

**Tests der Namensanzeigen vor der Paketierung.** Reichweite, Skalierung
und der lokale Menüschalter wurden vor der Paketierung im Spiel geprüft. Zwei
echte Spielinstanzen auf einem Linux/Wine-Host zeigten die Namen standardmäßig.
Das Ausblenden beim Gast ließ die Anzeige beim Host unverändert. Die Engine
speicherte und lud die Wahl mit `writeconfig` und `exec`. Ein kompletter
Neustart, die Sichtprüfung des deutschen und englischen Menüs sowie die
Prüfung im Windows-Paket stehen aus. Der neuere Quellstandtest umfasste
429 Fälle, davon 382 bestanden und 47 übersprungen. Steam-Namen können
bereits bei der Konvertierung nach Latin-1 Zeichen verlieren. Die übrigen
Grenzen in Konfiguration, Übertragung, Lobby und Zeichendarstellung sind
noch durchgängig zu prüfen.

[Nameplate runtime proof / Laufzeitnachweis der Namensanzeige](../run/qa-release064-run3/evidence/nameplate-range-toggle-native.json) ·
[Updated source tests / Neuere Quellstandtests](../run/qa-release064-run3/evidence/nameplate-source-tests.log)

**Campaign verification at source level.** The packaged Windows-host run
observed both restarts after 119.4 seconds. The current supervisor requests the
existing cached verification during switch preparation. The verifier checks
the installation receipt and file snapshot and hashes all tracked files
again when no matching cached result exists. Target mission validation still
applies. The 46 targeted tests passed. The full source suite recorded
382 passes and 47 skips. The later manual mixed-package tests and their
timings are documented above. /

**Kampagnenprüfung im Quellstand.** Im Pakettest mit Windows als Host wurden
beide Neustarts nach 119,4 Sekunden beobachtet. Der aktuelle Sitzungshelfer nutzt
bei der Wechselvorbereitung die vorhandene Prüfung mit Wiederverwendung.
Er prüft den Installationsbeleg und die Dateimerkmale. Fehlt ein passendes
Prüfergebnis, werden alle von der Installation erfassten Dateien erneut gehasht.
Die Zielmission wird weiterhin geprüft. Die 46 gezielten Tests bestanden.
Die gesamte Quellstandsuite meldete 382 bestandene und 47 übersprungene
Tests. Die späteren Pakettests zum manuell ausgelösten Wechsel zwischen
Windows und Linux und ihre Zeiten stehen oben.

[Targeted verification tests / Gezielte Tests der Installationsprüfung](../run/qa-release064-run3/evidence/reverse-mixed/switch-verification-tests.log) ·
[Source regression results / Quellstand-Regressionstests](../run/qa-release064-run3/evidence/reverse-mixed/source-tests.log)

**Verified before this build.** Candidate `38c146d1` passed isolated
installation and repair on Windows and Linux, including the Windows wizard
handoff and its Start-menu shortcut. Two Linux game processes switched
campaign and rejoined automatically. In the mixed packaged run, Linux
joined the Windows host in Pathfinder. The switch stalled during
preparation, followed by a Windows application error and a paging-file error
from the test driver. Their causal relationship is unconfirmed.
The preview passed lobby, Tailscale, Steam ID, friends-list join and
invitation with the guest game already open. The exact transport and
host role are recorded below. /

**Vor diesem Build geprüft.** Kandidat `38c146d1` bestand Installation
und Reparatur auf beiden Systemen in isolierten Testinstallationen,
einschließlich Startübergabe und Startmenü-Verknüpfung unter Windows.
Zwei Linux-Spielprozesse wechselten die Kampagne und verbanden sich
automatisch wieder. Im gemischten Pakettest trat Linux dem Windows-Host
in Pathfinder bei. Bei der Vorbereitung des Wechsels blieb der Test
stecken. Das Windows-Spiel meldete einen Anwendungsfehler und der
Testtreiber einen Fehler der Auslagerungsdatei. Ob die Fehler
zusammenhängen, ist offen. In der Vorschau bestanden Lobby, Tailscale,
Steam-ID, Freundeslisten-Beitritt und Einladung bei bereits geöffnetem
Gastspiel. Transport und Host-Rolle sind unten pro Lauf dokumentiert.

**Next acceptance.** The Windows QA guest reached the desktop and WinRM
answered after the slow boot. The isolated Windows fixture passed
verification with 19 hardlinked original assets. The first ZIP transfer
ended early with curl error 18. The cause of that interruption is unconfirmed.
The retry transferred the remaining bytes in ranges. The full Windows ZIP
matched its SHA-256 in the guest and extracted successfully. The native
installer completed with exit code 0 and the installed launcher reported
`f400af5c`. A separate installed-suite check returned `ok: true` and all
four fingerprints matched the installed Linux package. The first mixed
attempt stopped in the QA controller before verifying the host mission
because the live memory log was locked during a read. The controller now
tolerates a concurrent log write. The next gameplay attempt connected both
players in Pathfinder and received both preparation acknowledgements.
Both old processes exited with code 0 and both new processes started
United Fronts Training. The QA controller reached its combined 180-second
deadline while the Windows host was still loading. It stopped the Linux
guest cleanly and then forcibly stopped the new Windows game. The guest's
automatic return was unverified in that attempt. In 91 Windows samples the
minimum commit headroom was 6.02 GiB.

The replay separated the preparation and recovery observation windows and
used the same packages. It passed the native Windows-host, Linux-guest
campaign change over local QEMU UDP forwarding. Both original processes
exited with code 0. Both supervisors reported resumed in United Fronts
Training, the host had two live players, and the guest rejoined without
another join command. The controller observed both restarts after 119.4
seconds and the joined mission after 207.2 seconds. Minimum Windows commit
headroom was 6.00 GiB across 99 samples. The earlier paging failure and memory
fault did not recur during this observed switch. Their cause remains open.
During later teardown the Windows test driver's event writer hit a sharing
error. The native game log recorded quit and module unload. The process
was gone. The controller missed its exit code and reported `ok: false`
for the overall test. A separate Windows probe passed concurrent reads
and writes with the corrected logger.
With the roles reversed, the `f400af5c` Linux host and Windows 11 guest
passed the same campaign switch over QEMU user-mode NAT to the host.
Both processes restarted after 81.1 seconds. The Linux host reported two
live players and Windows rejoined automatically after 110.1 seconds.
All four engine processes reported exit code 0 without forced termination.
The Windows commit headroom stayed at or above 5.93 GiB across 48 samples.
The same packages passed a native Pathfinder save and reload with Linux
hosting and Windows 11 joining over local QEMU NAT. The native world
generation changed from 2 to 3 and the server clock moved back. Windows
automatically recovered its original slot 1 and ownership lease. A QA
packet-loss control then stopped the guest's outgoing packets until the
host timed out that connection. The host kept the reserved seat in the
two-player switch roster and stayed in Pathfinder for the observation
window. Restoring packet delivery returned Windows to that reserved seat.
Both games then restarted and resumed in United Fronts Training without
another join command. All four game exits were clean.

A separate `f400af5c` run exercised the launcher's connected-players-only
control through the bundled worker. The switch roster contained one player
despite the reserved Windows seat. Linux loaded Training and reached one
live player after clicking the original mission-start prompt. The Windows
guest stayed in its original Pathfinder process. All three game exits
were clean. The launcher dialog and notice still need a visual check.
The installed Windows package rendered Pathfinder with local Mesa files
present and 1280×720 windowed launch arguments. QMP verified relative
mouse input, W movement and the Windows desktop after selecting the USB
tablet and sending Win+M. The visible GTK window edges, clipboard and native
hardware still need checks. A fresh Proton test exposed a second startup
dialog and an isolated Xwayland failure. Resume the Linux desktop-focus check
with a pointer-capable KWin session. Include
the first-time Tailscale path, the open Steam entry paths, direct public IPv4
from a verified second uplink, and the launcher and in-game display on both
systems. Keep the earlier preview results attached to their builds. Review
the bilingual guides, upstream changes and exact-revision CI before a release
decision. /

**Nächste Abnahme.** Die Windows-Test-VM erreichte den Desktop. Nach dem
langsamen Start antwortete auch WinRM. Die 19 per Hardlink eingebundenen
Originaldateien für die isolierte Windows-Testinstallation bestanden die
Prüfung. Die erste ZIP-Übertragung endete mit curl-Fehler 18. Die Ursache
dieses Abbruchs ist offen. Beim erneuten Versuch wurden die fehlenden Bytes
abschnittsweise übertragen. Die vollständige Windows-ZIP stimmte im Gast
mit ihrer SHA-256-Prüfsumme überein und wurde erfolgreich entpackt.
Das native Setup meldete Exitcode 0. Der installierte Launcher meldete
`f400af5c`. Die separate Prüfung der installierten Suite meldete
`ok: true`. Alle vier Varianten hatten dieselben Fingerabdrücke wie
im installierten Linux-Paket. Beim ersten gemischten Versuch brach die
Teststeuerung vor dem Nachweis der Host-Mission ab. Die Dateisperre des
laufenden Speicherprotokolls verhinderte das Lesen. Die Teststeuerung
toleriert jetzt gleichzeitiges Schreiben. Im nächsten Spiellauf waren
beide Spieler in Pathfinder verbunden und beide bestätigten die
Vorbereitung. Beide alten Prozesse endeten mit Exitcode 0 und beide
neuen Prozesse starteten United Fronts Training. Die Teststeuerung
erreichte ihr gemeinsames Zeitlimit von 180 Sekunden, während der
Windows-Host noch lud. Sie beendete den Linux-Gast sauber und stoppte
den neuen Windows-Prozess anschließend erzwungen. In diesem Versuch
blieb der automatische Wiederbeitritt offen. In 91 Windows-Messungen
blieben mindestens 6,02 GiB Abstand zum Commit-Limit.

Der Nachtest trennte die Beobachtungsfenster für Vorbereitung und
Wiederbeitritt und nutzte dieselben Paketdateien. Der Kampagnenwechsel
gelang mit Windows als Host und Linux als Gast über lokale QEMU-UDP-
Weiterleitung. Beide ursprünglichen Spielprozesse endeten mit Exitcode 0.
Beide Sitzungshelfer meldeten die Fortsetzung in United Fronts Training.
Der Host meldete zwei aktive Spieler. Der Gast trat ohne weiteren
Beitrittsbefehl bei. Die Teststeuerung sah beide Neustarts nach 119,4
Sekunden und beide Spieler in der Zielmission nach 207,2 Sekunden.
In 99 Windows-Messungen blieben mindestens 6,00 GiB Abstand zum
Commit-Limit. Der frühere Auslagerungs- und der Speicherfehler traten
im beobachteten Wechsel nicht erneut auf. Ihre Ursache bleibt offen.
Beim abschließenden Beenden meldete der Windows-Testtreiber eine
Dateifreigabekollision beim Schreiben des Ereignisprotokolls. Das
Spielprotokoll belegt den Beenden-Befehl und das Entladen des Spielmoduls.
Der Prozess war danach beendet. Sein Exitcode fehlt. Deshalb meldete die
Teststeuerung für den Gesamtlauf `ok: false`. Eine separate Windows-Probe
bestätigte gleichzeitiges Lesen und Schreiben mit dem korrigierten Logger.
Mit vertauschten Rollen bestand derselbe Kampagnenwechsel mit `f400af5c`.
Linux hostete. Der Windows-11-Gast erreichte den Host über das lokale
QEMU-NAT. Beide Prozesse starteten nach 81,1 Sekunden neu. Nach 110,1
Sekunden meldete Linux zwei aktive Spieler und Windows war automatisch
wieder beigetreten. Alle vier Spielprozesse meldeten Exitcode 0 und
wurden regulär beendet. In 48 Windows-Messungen blieben mindestens
5,93 GiB Abstand zum Commit-Limit.
Mit denselben Paketen bestand das native Speichern und Laden in Pathfinder
mit Linux als Host und Windows 11 als Gast über das lokale QEMU-NAT.
Die Weltgeneration wechselte von 2 auf 3 und die Serverzeit sprang zurück.
Windows erhielt ohne Beitrittsbefehl Platz 1 mit derselben Besitzzuordnung
zurück. Die QA-Paketverluststeuerung unterbrach anschließend ausgehende
Pakete des Gasts, bis der Host die Verbindung wegen Zeitüberschreitung
trennte. Der Host behielt den reservierten Platz in der Wechselgruppe
mit zwei Spielern und blieb im Beobachtungsfenster in Pathfinder.
Nach Wiederherstellung der Paketübertragung kehrte Windows auf den
reservierten Platz zurück. Beide Spiele starteten neu und setzten
United Fronts Training ohne erneuten Beitrittsbefehl fort. Alle vier
Spielprozesse endeten regulär.

Ein separater Lauf mit `f400af5c` nutzte die Option für aktuell
verbundene Spieler über den Sitzungshelfer des Launchers. Trotz Windows-
Reservierung enthielt die Wechselgruppe einen Spieler. Linux lud Training
und meldete nach einem Klick auf die ursprüngliche Missionsstart-Aufforderung
einen aktiven Spieler. Der Windows-Gast blieb im ursprünglichen Pathfinder-
Prozess. Alle drei Spielprozesse endeten regulär. Dialog und Rückmeldung
im Launcher stehen noch zur Sichtprüfung aus.
Das installierte Windows-Paket renderte Pathfinder mit vorhandenen lokalen
Mesa-Dateien und Startparametern für 1280×720 im Fenstermodus. QMP bestätigte relative
Mauseingaben und Bewegung mit W. Nach Umschalten auf das USB-Tablet und Win+M
war der Windows-Desktop sichtbar. GTK-Fensterränder, Zwischenablage und
echte Hardware bleiben zu prüfen. Ein frischer Proton-Test zeigte einen
weiteren Startdialog und einen Fehler im isolierten Xwayland. Den Linux-
Desktop-Fokus in einer KWin-Sitzung mit Zeigergerät nachtesten.
Tailscale-Ersteinrichtung, offene Steam-Einstiege, direkte öffentliche IPv4
über einen nachweislich zweiten Internetzugang sowie die Darstellung von
Launcher und Spiel auf beiden Systemen einbeziehen. Frühere Testergebnisse
bleiben ihrem jeweiligen Build zugeordnet. Vor der Freigabe die
zweisprachigen Anleitungen, Upstream-Änderungen und die CI auf dem exakten
Release-Commit prüfen.

[Windows guest status / Windows-Gaststatus](../run/qa-release064-run3/evidence/windows-vm-status.json) ·
[Recovered Windows remote access / Wieder erreichbarer Windows-Fernzugriff](../run/qa-release064-run3/evidence/windows-ready-after-boot.txt) ·
[Verified Windows test inputs / Geprüfte Windows-Testdateien](../run/qa-release064-run3/evidence/windows-base.json) ·
[Interrupted ZIP transfer / Abgebrochene ZIP-Übertragung](../run/qa-release064-run3/evidence/windows-package-transfer.json.stderr) ·
[Resumed transfer and guest hash / Fortgesetzte Übertragung und Prüfsumme im Gast](../run/qa-release064-run3/evidence/windows-package-retry-transfer.json) ·
[Windows setup result / Ergebnis des Windows-Setups](../run/qa-release064-run3/evidence/windows-package-retry-fresh.log) ·
[Installed Windows launcher / Installierter Windows-Launcher](../run/qa-release064-run3/evidence/windows-package-retry-launcher.json) ·
[Installed Windows suite / Installierte Windows-Suite](../run/qa-release064-run3/evidence/windows-package-retry-validated.json) ·
[Windows mixed-test driver / Windows-Testtreiber für den gemischten Test](../run/qa-release064-run3/evidence/mixed-host-driver-stage.json) ·
[First mixed-test controller error / Fehler der Teststeuerung im ersten gemischten Lauf](../run/qa-release064-run3/evidence/mixed-package-reconnect.log) ·
[Second mixed attempt / Zweiter gemischter Versuch](../run/qa-release064-run3/evidence/mixed-run2-mixed-package-reconnect.json) ·
[Restart events on Windows / Neustartereignisse unter Windows](../run/qa-release064-run3/evidence/mixed-run2-mixed-host-events.jsonl) ·
[Restart events on Linux / Neustartereignisse unter Linux](../run/qa-release064-run3/evidence/mixed-run2-mixed-linux-guest.log) ·
[Earlier Windows memory sample / Frühere Windows-Speichermessung](../run/qa-release064-run3/evidence/mixed-run2-memory-summary.json) ·
[Confirmed native reconnect / Bestätigter nativer Wiederbeitritt](../run/qa-release064-run3/evidence/mixed-package-reconnect.json) ·
[Windows memory during reconnect / Windows-Speicher beim Wiederbeitritt](../run/qa-release064-run3/evidence/mixed-run4-memory-summary.json) ·
[Windows game log and exit observation / Windows-Spielprotokoll und Beenden](../run/qa-release064-run3/evidence/mixed-run4-host-native-tail.log) ·
[Windows driver error / Fehler des Windows-Testtreibers](../run/qa-release064-run3/evidence/mixed-host-driver-error.log) ·
[File-sharing probe on Windows / Dateifreigabe-Probe unter Windows](../run/qa-release064-run3/evidence/mixed-host-shared-log-proof.log) ·
[Linux host and Windows guest / Linux-Host und Windows-Gast](../run/qa-release064-run3/evidence/reverse-mixed/mixed-package-reconnect.json) ·
[Guest memory / Speichermessung des Gasts](../run/qa-release064-run3/evidence/reverse-mixed/memory-summary.json) ·
[Checkpoint and reserved seat / Checkpoint und reservierter Sitz](../run/qa-release064-run3/evidence/reserved-checkpoint/checkpoint-reserved-switch.json) ·
[Connected players only / Nur aktuell verbundene Spieler](../run/qa-release064-run3/evidence/connected-only/connected-only-switch.json) ·
[Mission start prompt / Aufforderung zum Missionsstart](../run/qa-release064-run3/evidence/connected-only/host-training-briefing.jpg) ·
[Test click on private display / Testklick auf isolierter Anzeige](../run/qa-release064-run3/evidence/connected-only/host-start-input.txt)

### Master goal acceptance / Abnahme des Master-Goals

The 0.6.4 master goal adds binding product, UI and acceptance requirements.
The bullets below retain the scope across sessions. A local or preview pass
retains its build and environment; every release row stays open until its
required evidence is recorded. Use **Pass**, **Fail**, **Blocked** and
**Not run** with a build, test conditions and evidence link. Publication
requires the owner's explicit approval. /

Der Master-Goal ergänzt verbindliche Anforderungen an Produkt, Oberfläche
und Abnahme. Die folgenden Punkte halten den Umfang für die Wiederaufnahme
fest. Lokale und Vorschau-Ergebnisse bleiben an Build und Umgebung gebunden.
Jeder Punkt bleibt bis zum erforderlichen Nachweis offen. Je Test **Bestanden**,
**Fehlgeschlagen**, **Blockiert** oder **Nicht durchgeführt** mit Build,
Testbedingungen und Nachweis erfassen. Die Veröffentlichung braucht die
ausdrückliche Freigabe des Nutzers.

- **Product and legacy (§§4, 21–25).** Open. Make the improved campaign path
  the default, remove redundant Original/Improved choices from normal use
  after checking callers, and audit installers, menu/lobby code, configs,
  assets, packaging and docs for redundant options and implementations.
  Preserve compatibility, settings and saves. Verify install, upgrade and
  in-game play after each removal. /
  **Produkt und Altbestand.** Offen. Den verbesserten Kampagnenpfad als
  Standard führen, nach Prüfung der Aufrufer überflüssige Original- und
  Verbesserungsoptionen aus dem normalen Ablauf entfernen und Installer,
  Menü/Lobby, Konfiguration, Ressourcen, Paketierung und Doku auf Dopplungen
  prüfen. Kompatibilität, Einstellungen und Spielstände erhalten.
  Installation, Update und Spiel nach jeder Bereinigung prüfen.
- **Installer and launcher (§§5, 22–24, 27).** Partial RC2 evidence.
  Check fresh detection, prerequisites, defaults and override preservation,
  validation, progress, recovery, update/repair/uninstall, shortcuts and
  handoff. Review a consistent visual hierarchy, keyboard use, small windows
  and DPI scaling on both systems. Show controls by role and by the chosen
  connection method, with settings and help reachable. Run the complete
  GitHub-to-game first-use path on both systems. /
  **Installer und Launcher.** Teilnachweise aus RC2. Erkennung,
  Voraussetzungen, sinnvolle Standards und Erhalt bewusster Einstellungen,
  Validierung, Fortschritt, Wiederherstellung, Update, Reparatur,
  Deinstallation, Verknüpfungen und Startübergabe prüfen. Einheitliche
  Gestaltung, Tastaturbedienung, kleine Fenster und DPI-Skalierung unter
  beiden Systemen prüfen. Bedienfelder nach Rolle und gewählter
  Verbindungsmethode anzeigen, mit erreichbaren Einstellungen und Hilfe.
  Den gesamten Erstnutzerablauf von GitHub bis ins Spiel auf beiden Systemen testen.
- **Menus, lobby and feedback (§§5–6, 8).** Partial. The relocated Co-op entry
  and hidden Mods entry have source and preview evidence. Verify other
  menu entries, navigation and layout. Lobby acceptance covers host identity,
  player list and connection status, campaign, mission, difficulty,
  connection options and current state. Verify actual connecting, waiting,
  joining, loading, synchronizing, switching, success and failure events for both
  roles with bilingual text, actionable recovery, cancellation where
  supported, and optional technical details. Progress animation must reflect
  measured progress or a genuine waiting state. /
  **Menüs, Lobby und Rückmeldung.** Teilweise. Für den versetzten Coop-Eintrag
  und den ausgeblendeten Mods-Eintrag gibt es Quellstand- und Vorschaunachweise.
  Weitere Menüeinträge, Navigation und Aufbau prüfen. Die Lobby-Abnahme umfasst
  Host-Kennzeichnung, Spielerliste und Verbindungsstatus, Kampagne, Mission,
  Schwierigkeit, Beitrittswege und laufende Aktualisierung. Meldungen zu
  Verbindung, Wartezeit, Beitritt, Laden, Synchronisierung, Wechsel, Erfolg
  und Fehler für beide Rollen prüfen. Zweisprachige Texte, konkrete
  Wiederherstellung, Abbruch soweit möglich und optionale Details einbeziehen.
  Fortschrittsanimationen zeigen gemessenen Fortschritt oder einen echten
  Wartezustand an.
  The current source labels the first lobby player as Host. Its badge and
  the player name occupy separate areas in the generated menu. When the
  lobby first appears, the game hides the Steam friend join buttons before
  showing the player list. Menu overlays for all four campaign variants
  and the Windows core built successfully. The actual SP Improved host
  menu rendered the badge and player name with the new overlays in an
  800 × 600 Wine window. Steam was disabled in that test. The live Steam
  transition and packaged retest remain open. /
  Der aktuelle Quellstand kennzeichnet den ersten Spieler in der Lobby als
  Host. Kennzeichnung und Name liegen im erzeugten Menü nebeneinander.
  Beim Öffnen der Spielerliste blendet das Spiel zuerst die Steam-Beitrittsknöpfe
  aus. Die Menüs aller vier Kampagnenvarianten und der Windows-Core wurden gebaut.
  Im SP-Improved-Hostmenü waren Kennzeichnung und Name unter Wine
  im 800 × 600-Fenster sichtbar. Steam war in dieser Probe deaktiviert.
  Der Test mit aktiven Steam-Freunden und die Paketprüfung stehen aus.
  [Lobby source tests / Lobby-Quelltests](../run/qa-lobby-host-label-run1/evidence/campaign-patch-tests.log) ·
  [Lobby screenshot / Lobby-Aufnahme](../run/qa-lobby-host-label-run1/evidence/native-lobby-host-badge.png) ·
  [Lobby build hashes / Lobby-Buildprüfsummen](../run/qa-lobby-host-label-run1/evidence/lobby-build.sha256)
- **Display (§7).** Partial Linux evidence. Cover HD, Full HD, WQHD, 4K and
  higher resolutions at 4:3, 16:9, 16:10, 21:9 and 32:9 on Windows and Linux.
  Cover initial detection, manual selection, fullscreen, windowed and
  borderless where feasible, persistence, fallback and desktop focus.
  Capture briefing, menus, HUD, connection text and clickable controls. /
  **Anzeige.** Linux-Teilnachweise. HD, Full HD, WQHD, 4K und höhere
  Auflösungen in 4:3, 16:9, 16:10, 21:9 und 32:9 unter Windows und Linux
  prüfen. Ersterkennung, manuelle Wahl, Vollbild, Fenster, randlos soweit
  möglich, Speicherung, Rückfall und Desktop-Fokus prüfen. Briefing, Menüs,
  HUD, Verbindungstexte und erreichbare Bedienelemente belegen.
- **Player identity and nameplates (§§9–10).** Partial local render evidence.
  Verify human-only labels, slot identity, occlusion, distance, scale,
  readability, persistent toggle and lifecycle through disconnect, respawn,
  reload and map/campaign switch. Trace the reported question marks through
  configured and Steam names, encoding, transport, lobby and engine glyphs.
  Exercise umlauts, accented Latin, Cyrillic, Japanese, Korean, long,
  duplicate and unsafe input. Document proven glyph limits and fallback.
  A native helper probe confirmed that the current Steam-to-Latin-1
  conversion replaces non-Latin-1 characters before names reach the
  network or renderer. The setup paths are separate. Windows converts
  entered names to CP1252. The Linux writer used to open the legacy
  configuration for writing before attempting the Latin-1 conversion. A
  source fixture reproduced a 42-byte profile becoming empty when that
  conversion failed. The writer now encodes before opening the file, so the
  original remains byte-for-byte intact on an encoding error. Both setup frontends validate new names
  when they will write game settings, using the shared single-byte range
  and the lobby limit of 31 bytes. The current game source applies the same
  display-name filtering in the lobby, on nameplates and in the Steam host
  list and join console message. It neutralizes native color markers,
  backslashes, quotes, semicolons and ASCII control characters. The Win32
  lobby test under Wine verified that Latin-1 accents and duplicate names
  survive roster serialization. It also verified the new filtering.
  Live Steam, package and glyph retests remain open. The legacy Steam
  conversion still replaces characters outside Latin-1 before transport. /
  **Identität und Namensanzeigen.** Lokale Teilnachweise zur Darstellung.
  Nur menschliche Mitspieler, richtige Zuordnung, Sichtblockaden, Entfernung,
  Skalierung, Lesbarkeit, dauerhafte Umschaltung und Verhalten bei Abbruch,
  Respawn, Laden und Karten- oder Kampagnenwechsel prüfen. Die gemeldeten
  Fragezeichen vom konfigurierten Namen bzw. Steam über Kodierung,
  Übertragung und Lobby bis zu den Glyphen im Spiel verfolgen. Umlaute,
  Akzente, Kyrillisch, Japanisch, Koreanisch, lange, doppelte und
  problematische Namen prüfen. Belegte Glyphengrenzen und Rückfall dokumentieren.
  Eine native Funktionsprobe bestätigte, dass die Steam-Konvertierung in
  Latin-1 nicht darstellbare Zeichen schon vor Netzwerk und Renderer
  ersetzt. Die Setup-Pfade sind davon getrennt. Windows konvertiert
  eingegebene Namen in CP1252. Der Linux-Schreiber öffnete die
  Konfiguration bisher vor der Latin-1-Konvertierung zum Schreiben. Bei
  einem Test mit 42 Byte wurde die Datei durch den Kodierungsfehler leer.
  Der Schreiber kodiert jetzt vor dem Öffnen. Bei einem Kodierungsfehler
  bleibt die vorhandene Datei bytegenau erhalten. Beide Setup-Oberflächen prüfen neue Namen,
  wenn sie Spieleinstellungen schreiben. Dafür verwenden sie den
  gemeinsamen Ein-Byte-Bereich und die Lobby-Grenze von 31 Byte.
  Der aktuelle Spielcode filtert Anzeigenamen in der Lobby, über den
  Spielfiguren, in der Liste der Steam-Hosts und in der Beitrittsmeldung
  der Konsole nach denselben Regeln. Er entschärft Farbcodes, Rückstriche,
  Anführungszeichen, Semikolons und ASCII-Steuerzeichen. Der Win32-Lobbytest
  unter Wine bestätigte den Filter. Latin-1-Akzente und gleiche Namen
  blieben beim Kodieren und Dekodieren der Spielerliste in getrennten
  Einträgen erhalten. Die Prüfung mit aktivem
  Steam, den Spielschriften und den fertigen Paketen bleibt offen. Die
  bisherige Steam-Konvertierung ersetzt weiterhin Zeichen außerhalb
  von Latin-1 vor der Übertragung.
  [Lobby name filter test / Lobby-Namensfiltertest](../run/qa-player-name-filter064-run1/evidence/lobbytest.log)

  A static audit of the four installed campaign folders found six bitmap
  font tables in the English base archive. Each has 256 byte-indexed
  records. At all six font sizes, the sampled umlauts and cedilla have
  distinct bitmap masks from the question mark. The tables contain no
  direct entries for the tested Polish, Cyrillic, Japanese and Korean
  characters outside Latin-1. The slot for `ÿ` has no texture reference.
  This limits what the existing assets can draw directly. Other game
  language packs and actual rendered output remain unverified. REA
  reported an archive path collision at `maps`, so the font evidence comes from
  direct ZIP and texture analysis. /

  Eine statische Prüfung der vier installierten Kampagnenordner fand sechs
  Bitmap-Schrifttabellen im englischen Basisarchiv. Jede hat 256 über
  einzelne Bytes adressierte Einträge. Die untersuchten Umlaute und das
  Cedille-Zeichen haben bei allen sechs Schriftgrößen eigene Bildmasken,
  die sich vom Fragezeichen unterscheiden. Für die untersuchten polnischen,
  kyrillischen, japanischen und koreanischen Zeichen außerhalb von Latin-1
  gibt es in diesen Tabellen keine direkten Einträge. Beim Eintrag für
  `ÿ` fehlt der Texturverweis. Damit ist die direkte Darstellung mit
  diesen Ressourcen begrenzt. Andere Sprachpakete und die tatsächliche
  Anzeige im Spiel sind noch zu prüfen. REA meldete eine Pfadkollision
  bei `maps`. Der Nachweis stammt daher aus der direkten ZIP- und
  Texturanalyse.
  [Font coverage / Schriftabdeckung](../run/qa-player-name-font064-run1/evidence/font-coverage.json) ·
  [REA archive diagnostic / REA-Archivdiagnose](../run/qa-player-name-font064-run1/evidence/rea-artifact.json)

  Source changes add a range cutoff at 1536 game units, distance-dependent
  label size and a bilingual Co-op menu toggle. The projection test covers
  4:3, widescreen and range limits. In a two-player Linux/Wine run on UO
  Training, the guest hid and re-enabled names independently of the host.
  The native configuration recorded the off setting through `writeconfig`
  and `exec` restored it. Visual menu and packaged restart acceptance remain open. /
  Der Quellstand begrenzt die Anzeige auf 1536 Spieleinheiten, passt die
  Schriftgröße an die Entfernung an und bietet einen zweisprachigen
  Schalter im Coop-Menü. Der Projektionstest deckt 4:3, Breitbild und die
  Entfernungsgrenze ab. Im Zweier-Test unter Linux/Wine auf UO Training blendete
  der Gast die Namen unabhängig vom Host aus und wieder ein. Die Engine
  speicherte die ausgeschaltete Einstellung mit `writeconfig` und lud sie
  mit `exec`. Die Sichtprüfung des Menüs und der Neustart aus den Paketen
  stehen aus.
  [Native toggle test / Nativer Schaltertest](../run/qa-release064-run3/evidence/nameplate-range-toggle-native.json) ·
  [Projection test / Projektionstest](../run/qa-release064-run3/evidence/nameplate-distance-test.log) ·
  [Name conversion probe / Namenskonvertierung](../run/qa-release064-run3/evidence/name-encoding-probe.log) ·
  [Linux config before / Linux-Konfiguration vorher](../run/qa-player-config-run1/evidence/linux-config-encoding-before.json) ·
  [Linux config after / Linux-Konfiguration nachher](../run/qa-player-config-run1/evidence/linux-config-encoding-after.json) ·
  [Linux installer tests / Tests des Linux-Setups](../run/qa-player-config-run1/evidence/linux-installer-source-tests.log) ·
  [English and German Linux UI / Linux-Oberfläche auf Englisch und Deutsch](../run/qa-player-config-run1/evidence/linux-setup-name-gui.log) ·
  [Windows name validation under Wine / Windows-Namensprüfung unter Wine](../run/qa-player-config-run1/evidence/windows-name-probe-wine.log)
- **Network and play (§§4, 11–12).** Candidate 27 passed direct local UDP
  joins for all four OS pairings. Candidate 28 carries the same game payloads
  and also passed four-player local Linux/Wine Training over loopback UDP. Windows→Windows uses one QEMU guest and
  Linux→Linux uses one Linux/Wine host. The two mixed runs use QEMU UDP
  forwarding for the Windows host and QEMU user-mode NAT for the Linux
  host. Both verify late join into the correct campaign. Earlier previews
  passed Tailscale over separate uplinks and Steam ID, Friends and invites
  with the guest game open in both mixed directions. Repeat the applicable
  paths with the release packages. For each applicable pairing record LAN IP,
  direct public IPv4 on a distinct
  uplink, Tailscale, lobby, Steam ID, friends join and invite (guest open and
  closed where applicable). Record verified topology and transport. Cover
  start, live sync, checkpoint, automatic mission and campaign changes,
  rejoin, unexpected lobby departures, failed joins, drops, respawns,
  cancel/recovery, reserved seats and long-running stability. Track the VM paging issue and engine memory fault independently.
  See the connection evidence below for prior observations. /
  **Netzwerk und Spielablauf.** Kandidat 27 bestand lokale UDP-Beitritte
  in allen vier Betriebssystempaarungen. Kandidat 28 übernimmt dieselben
  Spielinhalte und bestand zusätzlich UO Training mit vier Linux/Wine-Spielern
  über lokales Loopback-UDP. Windows→Windows läuft in einer
  QEMU-VM, Linux→Linux auf einem Linux/Wine-Rechner. Die beiden gemischten
  Läufe nutzen QEMU-UDP-Portweiterleitung beim Windows-Host und QEMU-NAT
  beim Linux-Host. Beide bestätigen den nachträglichen
  Beitritt in den richtigen Kampagnenabschnitt. Frühere Vorschauen bestanden
  Tailscale über getrennte Anschlüsse sowie Steam-ID, Freundesliste und
  Einladungen bei offenem Gastspiel in beiden gemischten Richtungen. Die
  anwendbaren Wege mit den Release-Paketen wiederholen. Je anwendbarer
  Paarung LAN-IP, direkte öffentliche IPv4 über getrennten
  Anschluss, Tailscale, Lobby, Steam-ID, Freundesliste und Einladung
  (Gastspiel geöffnet bzw. geschlossen) erfassen. Topologie und Transport
  belegen. Start, laufende Synchronisierung, Checkpoint, automatische
  Missions- und Kampagnenwechsel, Wiederbeitritt, unerwartetes Verlassen
  der Lobby, fehlgeschlagenen Beitritt, Abbruch, Respawn, Wiederherstellung,
  reservierte Plätze und Langzeitstabilität prüfen.
  Auslagerungsfehler der VM und Speicherfehler des Spiels getrennt verfolgen.
  Frühere Ergebnisse stehen unten bei der Verbindungsabnahme.
  [Windows→Windows](../run/qa-mainline064-run27/evidence/windows-local-pair/result.json) ·
  [Linux→Linux](../run/qa-mainline064-run27/evidence/installed-checkpoint/result.json) ·
  [Windows→Linux](../run/qa-mainline064-run27/evidence/windows-host-late-join/mixed-package-late-join.json) ·
  [Linux→Windows](../run/qa-mainline064-run27/evidence/late-join-mixed/mixed-package-late-join.json) ·
  [Four players / Vier Spieler](../run/qa-mainline064-run28/evidence/installed-four-player-run2/result.json)
- **Build and release evidence (§§3, 12–20, 26, 28).** Open. Use the existing
  project tests and Orqen handoff workflow, independent review and a final
  exact-revision CI check. Verify input integrity, repeatable build,
  version consistency, artifact contents and distribution rights, checksums,
  fresh and existing installations. Inspect packages for development, debug
  and test files, credentials and private configuration. Match final hashes
  to the packages actually accepted. Check equivalent app translations and
  player instructions in both languages. Update bilingual player and developer
  docs, screenshots, FAQ, Changelog and GitHub Release Notes. Preserve the
  native QA evidence, document local commits and produce the final report
  against every item in both definitions of done. /
  **Build und Freigabenachweise.** Offen. Vorhandene Projekttests,
  Orqen-Übergabe, unabhängige Prüfung und abschließende CI für den exakten
  Stand nutzen. Eingabeintegrität, wiederholbaren Build, Versionskonsistenz,
  Paketinhalt und Weitergaberechte, Prüfsummen sowie neue und vorhandene
  Installationen prüfen. Pakete auf Entwicklungs-, Debug- und Testdateien,
  Zugangsdaten und private Konfiguration prüfen. Finale Prüfsummen den
  tatsächlich abgenommenen Paketen zuordnen. Gleichwertige Übersetzungen
  in Anwendung und Spieleranleitungen prüfen. Zweisprachige Anleitungen für Spieler und
  Entwicklung, Screenshots, FAQ, Changelog und GitHub Release Notes
  aktualisieren. Testnachweise und lokale Commits dokumentieren und im
  Abschlussbericht jeden Punkt beider Abnahmelisten bewerten.

**Orqen execution record.** The installed adapter and project handoff
commands ran on this checkout. CoDCoop has no registered native Orqen
adapter, so the existing project tools own the build and QA. The independent
documentation review identified the need for individual release criteria
and explicit package-content checks. The WoltLab adapter documents a similar
ownership split. No private WoltLab run evidence was available in this
check. Continue with the same handoff and evidence on session changes. /

**Orqen-Nachweis.** Die installierte Adapter-Abfrage und Projektübergabe
liefen für diesen Checkout. Für CoDCoop ist kein eigener Orqen-Adapter
registriert. Build und QA laufen über die bestehenden Projektwerkzeuge.
Die unabhängige Doku-Prüfung wies auf Einzelkriterien und explizite
Paketinhaltsprüfungen hin. Der WoltLab-Adapter dokumentiert eine entsprechende
Aufgabenteilung. Private WoltLab-Laufnachweise lagen bei dieser Prüfung nicht
vor. Bei einem Sitzungswechsel dieselbe Übergabe und dieselben Nachweise nutzen.

[Orqen handoff / Orqen-Übergabe](../run/qa-release064-run3/evidence/orqen-master-handoff.json)

#### Binding criteria / Verbindliche Einzelkriterien

The IDs below correspond in order to the exact criteria from §§18 and 28 of
the master goal. These are release gates. Evidence in the preceding work
areas is partial until it covers the corresponding criterion end to end.
The checkbox is set only after verification on the required revision. /

Die IDs entsprechen in Reihenfolge und Wortlaut §§18 und 28 des
Master-Goals. Die Kästchen beziehen sich auf die Release-Abnahme. Erst
nach Verifikation des jeweiligen Kriteriums auf dem erforderlichen Stand
abhaken und den Nachweis in der Arbeitsgruppe oben ergänzen.

- [ ] **18.01** Sämtliche bisherigen verbindlichen Entwicklungsaufgaben abgeschlossen.
- [ ] **18.02** Alle bekannten Release-Blocker behoben.
- [ ] **18.03** Speicherfehler beim Kampagnenwechsel untersucht und behoben.
- [ ] **18.04** `$orqen` korrekt integriert und entsprechend seiner Spezifikation genutzt.
- [ ] **18.05** Benutzeroberfläche erfolgreich modernisiert.
- [ ] **18.06** Menüstruktur und Navigation verbessert.
- [ ] **18.07** Überflüssige Menüpunkte entfernt beziehungsweise ausgeblendet.
- [ ] **18.08** Lobby vollständig überarbeitet.
- [ ] **18.09** Verständliche Status-, Erfolgs- und Fehlermeldungen implementiert.
- [ ] **18.10** Bildschirmauflösung und responsive Skalierung korrigiert.
- [ ] **18.11** Unterstützte Auflösungen und Seitenverhältnisse überprüft.
- [ ] **18.12** Anzeigeeinstellungen zuverlässig gespeichert und wiederhergestellt.
- [ ] **18.13** Spielernamen oberhalb menschlicher Koop-Spielfiguren implementiert.
- [ ] **18.14** Sichtbarkeits-, Entfernungs- und Skalierungslogik der Namensanzeigen geprüft.
- [ ] **18.15** Fehlerhafte Darstellung internationaler Spielernamen korrigiert.
- [ ] **18.16** Spieleridentitäten zuverlässig und eindeutig zugeordnet.
- [ ] **18.17** Sämtliche verbindlichen Multiplayer- und Verbindungstests bestanden.
- [ ] **18.18** Automatische Missions- und Kampagnenwechsel zuverlässig geprüft.
- [ ] **18.19** Plattformübergreifende Kompatibilität nachgewiesen.
- [ ] **18.20** Stabilitäts- und Langzeittests durchgeführt und bestanden.
- [ ] **18.21** Regressionstests bestanden.
- [ ] **18.22** Finale Windows-Installationspakete erstellt und geprüft.
- [ ] **18.23** Finale Linux-Installationspakete erstellt und geprüft.
- [ ] **18.24** Installation, Aktualisierung, Reparatur und Deinstallation geprüft.
- [ ] **18.25** Integrität und Vollständigkeit der Release-Artefakte nachgewiesen.
- [ ] **18.26** Versionsnummern projektweit konsistent.
- [ ] **18.27** Deutsche und englische Dokumentation vollständig aktualisiert.
- [ ] **18.28** Changelog vollständig.
- [ ] **18.29** GitHub Release Notes veröffentlichungsfertig.
- [ ] **18.30** HANDOFF vollständig aktualisiert.
- [ ] **18.31** Relevante Änderungen nachvollziehbar in Git dokumentiert.
- [ ] **18.32** Abschließender Release-Readiness-Bericht erstellt.
- [ ] **18.33** Keine offenen, nicht ausdrücklich akzeptierten Release-Blocker vorhanden.
- [ ] **18.34** Keine tatsächliche Veröffentlichung ohne meine ausdrückliche Freigabe vorgenommen.
- [ ] **28.01** CoDCoop funktioniert als vollständig integriertes Gesamtprodukt.
- [ ] **28.02** Integrierte Verbesserungen sind standardmäßig aktiv.
- [ ] **28.03** Unnötige Auswahlmöglichkeiten zwischen Original und verbesserter Implementierung wurden entfernt.
- [ ] **28.04** Nicht benötigte Legacy-Komponenten wurden nach technischer Prüfung bereinigt.
- [ ] **28.05** Redundante Implementierungen und Konfigurationsmöglichkeiten wurden bereinigt.
- [ ] **28.06** Installer-GUIs unter Windows und Linux wurden modernisiert.
- [ ] **28.07** Installationsprozesse sind verständlich, vorkonfiguriert und fehlertolerant.
- [ ] **28.08** Launcher-GUI wurde modernisiert.
- [ ] **28.09** Hosting und Spielbeitritt sind unmittelbar verständlich.
- [ ] **28.10** Einstellungen und Informationen werden kontextbezogen dargestellt.
- [ ] **28.11** Sinnvolle Standardeinstellungen und automatische Konfigurationen sind implementiert.
- [ ] **28.12** Installer und Launcher wurden auf unterschiedlichen Auflösungen und DPI-Skalierungen geprüft.
- [ ] **28.13** Die öffentliche Dokumentation wurde hinsichtlich Benutzerfreundlichkeit grundlegend überarbeitet.
- [ ] **28.14** Deutsche und englische Dokumentation sind vollständig synchron.
- [ ] **28.15** Der vollständige Benutzerablauf wurde praktisch unter Windows und Linux überprüft.
- [ ] **28.16** Die Bereinigung hat keine funktionalen Regressionen verursacht.
- [ ] **28.17** Sämtliche integrierten Verbesserungen funktionieren zuverlässig im Koop-Modus.

### Prior package acceptance / Frühere Paketabnahme für 38c146d1

The evidence links in this section point to the local QA directory. /
Die Nachweislinks in diesem Abschnitt führen ins lokale QA-Verzeichnis.

On 2026-11-28, the second local 0.6.4 candidate was built as a Linux
AppImage and a Windows ZIP. Both include launcher source graph `38c146d1` and
the same 32-bit runtime used in the United Offensive teammate-nameplate check below.
The Linux launcher and setup pass the glibc 2.35 check. /
Am 28.11.2026 wurde der zweite lokale Kandidat für 0.6.4 als Linux-AppImage
und Windows-ZIP gebaut. Beide enthalten den Launcher-Quellstand `38c146d1`
und dieselbe 32-Bit-Laufzeit wie der Test der Spielernamen in United Offensive.
Linux-Launcher und Setup halten die glibc-2.35-Grenze ein.

[Package hashes / Paketprüfsummen](../run/qa-release064-run2/installers/SHA256SUMS) ·
[Source test log / Quellstand-Testprotokoll](../run/qa-release064-run2/evidence/python-full.log)

The extracted Linux AppImage installed over verified base files. The installed
start script selected German on a German system and displayed build `38c146d1`.
The frozen worker verified all four campaign profiles. A repair preserved the
edited game settings byte for byte and left one application-menu entry. /
Das entpackte Linux-AppImage ließ sich auf geprüften Basisdateien installieren.
Das installierte Startskript öffnete den Launcher auf dem deutschen System
auf Deutsch und zeigte Build `38c146d1`. Die Dateiprüfung aus dem Paket
bestätigte alle vier Kampagnenprofile. Die Reparatur erhielt die bearbeitete
Spielkonfiguration bytegenau. Im Anwendungsmenü blieb ein CoDCoop-Eintrag.

[Linux repair and shortcut / Linux-Reparatur und Verknüpfung](../run/qa-release064-run2/evidence/linux-package-result.txt) ·
[Linux launcher in German / Linux-Launcher auf Deutsch](../run/qa-release064-run2/evidence/linux-package-menu-launch-de.png)

Two isolated Linux installations used the packaged launcher worker to switch from SP
Improved Pathfinder to United Fronts Training. The host wrote the transition
save, both game processes restarted, and the guest automatically rejoined
the same host. Both rendered the new mission, processed player movement, and
closed cleanly. The mixed Windows/Linux switch remains open for this build. /
Zwei isolierte Linux-Installationen wechselten mit dem Launcher-Worker aus dem Paket
von SP Improved Pathfinder zum Training in United Fronts. Der Host schrieb
den Übergangsspielstand. Beide Spielprozesse starteten neu, und der Gast trat
automatisch wieder demselben Host bei. Beide zeigten die neue Mission,
verarbeiteten Spielerbewegung und ließen sich sauber beenden. Der Wechsel
zwischen Windows und Linux ist für diesen Build noch offen.

[Campaign switch and reconnect / Kampagnenwechsel und Wiederbeitritt](../run/qa-release064-run2/evidence/linux-package-switch.json)

The Windows 11 VM verified the transferred ZIP and ran the native setup in
unattended mode. The worker reported the same launcher source graph as Linux
and verified all four campaign profiles. The game-folder shortcut resolves to the installed
launcher. / Die Windows-11-VM bestätigte die Prüfsumme der übertragenen ZIP
und führte das native Setup unbeaufsichtigt aus. Der Launcher meldete
denselben Quellstand wie unter Linux und bestätigte alle vier Kampagnenprofile. Die
Verknüpfung im Spielordner verweist auf den installierten Launcher.

[Windows package verification / Windows-Paketprüfung](../run/qa-release064-run2/evidence/windows-package-validated.json) ·
[Game-folder shortcut / Verknüpfung im Spielordner](../run/qa-release064-run2/evidence/windows-package-shortcuts.json)

The interactive Windows setup also repaired the isolated installation while
preserving the changed game configuration. **Open CoDCoop** launched the
installed GUI and closed the wizard. The shortcut created by setup in the
Windows Start menu opened the same launcher. The test restored the VM's
previous shortcut afterward. / Das grafische Windows-Setup reparierte die
isolierte Installation und erhielt die geänderte Spieleinstellung.
**CoDCoop öffnen** startete den installierten Launcher und schloss den
Assistenten. Die vom Setup angelegte Startmenü-Verknüpfung öffnete denselben
Launcher. Anschließend stellte der Test die vorherige Verknüpfung der VM wieder her.

[Windows wizard and Start menu / Windows-Assistent und Startmenü](../run/qa-release064-run2/evidence/windows-wizard.json)

Both packaged launchers reused a successful file check for an unchanged
installation. The first Windows check after a repair verified all files and
the next check reused that result. The GUI's **Skip** action advances to
the launch path, which performs a file check if the cached result is missing
or stale. /
Beide Paket-Launcher verwendeten bei unveränderter Installation eine
erfolgreiche Dateiprüfung erneut. Die erste Windows-Prüfung nach der
Reparatur las alle Dateien, die nächste verwendete das Ergebnis erneut.
**Überspringen** führt im Launcher zum Start. Fehlt eine aktuelle Prüfung,
werden die Dateien beim Start geprüft.

[Linux file check / Linux-Dateiprüfung](../run/qa-release064-run2/evidence/linux-package-reused-verification.json) ·
[Second Windows check after repair / Zweite Windows-Prüfung nach Reparatur](../run/qa-release064-run2/evidence/windows-package-second-check-after-repair.json)

The Linux release package opened the SP Improved training briefing in
3440×1440 and 3840×2160 windows on a private Wine display. The briefing
retained its original aspect ratio and its start prompt stayed visible in
both modes. This package check covered briefing layout. Gameplay HUD checks
on the earlier build are recorded below. /
Das Linux-Paket zeigte das SP-Improved-Trainingsbriefing auf einer isolierten
Wine-Anzeige in Fenstern mit 3440×1440 und 3840×2160. Das Briefing behielt sein
ursprüngliches Seitenverhältnis. Der Hinweis zum Missionsstart blieb in beiden
Auflösungen sichtbar. Dieser Pakettest deckte das Briefing ab. Die HUD-Prüfungen
im laufenden Spiel sind unten beim früheren Build dokumentiert.

[Ultrawide briefing / Ultrawide-Briefing](../run/qa-release064-run2/evidence/linux-package-display-3440x1440.jpg) ·
[4K briefing / 4K-Briefing](../run/qa-release064-run2/evidence/linux-package-display-3840x2160.jpg)

The packaged Windows host and Linux guest connected in Pathfinder over a
temporary local QEMU UDP forward. Both remained in Pathfinder while preparing
the switch. Linux finished preparation, then the Windows VM hit its paging
file limit and could no longer run the PowerShell test driver. The Windows
game also showed an application error for an invalid memory read. The next
run needs a VM with sufficient memory to check the cause and automatic
mixed-platform reconnect. /
Windows als Host und Linux als Gast spielten mit den Paketen gemeinsam
in Pathfinder über eine temporäre lokale QEMU-UDP-Weiterleitung. Beide
blieben während der Vorbereitung des Wechsels in Pathfinder. Linux schloss
die Vorbereitung ab. Die Windows-VM erreichte danach das Limit ihrer
Auslagerungsdatei und konnte den PowerShell-Testtreiber nicht mehr
ausführen. Das Windows-Spiel zeigte außerdem einen Anwendungsfehler beim
Lesen aus dem Speicher. Ein erneuter Lauf mit ausreichend Speicher muss
die Ursache und den automatischen Wiederbeitritt prüfen.

[Mixed-platform result / Ergebnis Windows und Linux](../run/qa-release064-run2/evidence/mixed-package-automatic-reconnect.json) ·
[Windows game error / Windows-Spielfehler](../run/qa-release064-run2/evidence/mixed-windows-host-crash.jpg)

The Windows test log included an empty error from the campaign verifier. The
source now reports an explicit message for a memory allocation failure and
records the exception type if another error has no message. Source tests
passed. The fix is present in both `f400af5c` packages. The packaged
Windows recovery path still needs a runtime retest. /
Das Windows-Protokoll enthielt eine leere Fehlermeldung der Kampagnenprüfung.
Im Quellstand gibt es jetzt eine verständliche Meldung für fehlenden Speicher.
Bei anderen Fehlern ohne Meldung steht der Fehlertyp in den Details.
Die Quellstandtests bestanden. Die Korrektur steckt in den gepackten Launchern
`f400af5c` auf beiden Plattformen. Die Wiederherstellung mit dem
Windows-Paket steht im Laufzeittest noch aus.

[Verifier regression test / Regressionstest der Kampagnenprüfung](../run/qa-release064-run2/evidence/verifier-memory-source-test.log)

### Previous package checks / Frühere Paketprüfungen

The following checks used build `2023f201`. /
Die folgenden Prüfungen liefen mit Build `2023f201`.

[Python test log / Python-Testprotokoll](../run/qa-release064-run1/evidence/python-full.log) ·
[C++ test log / C++-Testprotokoll](../run/qa-release064-run1/evidence/cpp-source-gates.log)

The extracted AppImage passed a fresh install over verified owned base files,
the installed start script opened the German GUI, and the frozen launcher
verified all four campaign profiles. A repair preserved the edited profile
and left one CoDCoop application-menu entry in the isolated test profile. /
Das entpackte AppImage bestand die Neuinstallation auf geprüften eigenen
Basisdateien. Das installierte Startskript öffnete den deutschen Launcher,
und dessen Paketprüfung bestätigte alle vier Kampagnenprofile. Die Reparatur
erhielt das bearbeitete Profil. Im isolierten Testprofil blieb ein CoDCoop-
Eintrag im Anwendungsmenü.
[Linux package acceptance / Linux-Paketabnahme](../run/qa-release064-run1/evidence/linux-package-result.txt)

In the Windows 11 VM, the ZIP matched the candidate hash. Setup installed
the suite over verified owned base files and created a game-folder shortcut
to the installed launcher. The frozen worker reported the expected source
graph. A repair preserved the edited campaign profile. This test used the
setup's unattended mode. The interactive Start-menu entry and handoff still
need a package check. /
In der Windows-11-VM stimmte die ZIP-Prüfsumme mit dem Kandidaten überein.
Das Setup installierte die Suite auf geprüften eigenen Basisdateien und legte
eine Verknüpfung zum installierten Launcher im Spielordner an. Der Worker aus
dem Paket meldete den erwarteten Build. Die Reparatur erhielt das
bearbeitete Kampagnenprofil. Der Test lief im unbeaufsichtigten Setup-Modus.
Startmenü und Übergabe aus dem grafischen Setup bleiben in der Paketabnahme
offen.
[Windows package acceptance / Windows-Paketabnahme](../run/qa-release064-run1/evidence/windows-package-install.json)

The frozen Linux launcher's HTTPS public-address lookup returned a global
IPv4. Direct gameplay across two internet connections is a separate test.
The German-desktop launcher default was fixed after build `2023f201`; it
will be picked up in the next candidate. /
Die HTTPS-Abfrage des Linux-Launchers aus dem Paket ergab eine öffentliche
IPv4. Für den direkten Spielbeitritt bleibt der Test über zwei Anschlüsse
offen. Der deutsche Launcher-Standard wurde nach Build `2023f201`
korrigiert und geht in den nächsten Paketkandidaten ein.
[Public IPv4 lookup / Öffentliche IPv4 ermitteln](../run/qa-release064-run1/evidence/linux-package-public-ipv4.txt)

The installed packages passed Windows hosting with a Linux guest in
Pathfinder over locally forwarded QEMU UDP. The campaign switch committed and
both engines loaded United Fronts Training. The test runner stopped the Linux
process during automatic reconnect. A fresh Linux launcher session then
rejoined the same Windows host, which counted two active players. The
automatic reconnect after a campaign switch still needs a complete run
with the rebuilt packages. /
Die installierten Pakete bestanden den Beitritt in Pathfinder mit Windows
als Host und Linux als Gast über lokal weitergeleitetes QEMU-UDP. Beide
Spiele bestätigten den Kampagnenwechsel und luden Training in United Fronts.
Der Test brach den Linux-Spielprozess beim automatischen Wiederverbinden ab. Nach
einem erneuten Start trat Linux demselben Windows-Host bei, der zwei aktive
Spieler zählte. Der automatische Wiederbeitritt nach dem Kampagnenwechsel
braucht noch einen vollständigen Lauf mit den neu gebauten Paketen.
[Packaged Windows host test / Windows-Host-Test mit installierten Paketen](../run/qa-release064-run1/evidence/packaged-windows-host-reverse-udp.json)

Upstream was refreshed read-only to `5c88ff8`. The incoming CoD 1/UO lobby
change `185533d` is already functionally represented by our native lobby.
The newer CoD 2 installer and animation changes apply to the experimental
CoD 2 path, which is outside the 0.6.4 packages. /
Upstream wurde lesend auf `5c88ff8` aktualisiert. Die CoD-1/UO-Lobby
aus `185533d` ist funktional bereits in unserer nativen Lobby vorhanden.
Die neueren Änderungen an CoD-2-Installer und -Animationen betreffen den
experimentellen CoD-2-Pfad außerhalb der 0.6.4-Pakete.
[Upstream comparison / Upstream-Abgleich](../run/qa-release064-run1/evidence/upstream-check.log)

### Findings for 0.6.4 / Befunde für 0.6.4

- **Setup / Installation:** Windows wizard, clearer download/extraction/copy progress,
  application shortcuts on both systems, and closing setup after opening the
  launcher or folder are implemented. The Windows launcher handoff failure was
  corrected. Retest both freshly built packages end to end. / Windows-Assistent,
  klarer Fortschritt beim Laden, Entpacken und Kopieren, Anwendungsverknüpfungen
  für beide Systeme sowie Schließen des Setups nach dem Öffnen sind umgesetzt.
  Der Fehler beim Öffnen des Launchers unter Windows wurde korrigiert. Beide neu
  gebauten Pakete vollständig nachtesten.
- **Launcher / Startfenster:** Combo box rendering and windowed launch for easier
  mouse release were addressed in `613d79f`. Optional preliminary check and
  cancellation were addressed in `f7adb47`. In the manual lobby run, Skip
  appeared, but the later startup stages still rehashed the same files.
  The current launch path reuses a valid result for unchanged content and
  checks the files when the result is missing or invalid. The verification
  worker in the Linux `f400af5c` package returned `reused_verification: true`
  during a direct check. The visible Skip flow and windowed launch still
  need a packaged retest on both systems. / Darstellung
  der Auswahlliste und Fensterstart zum leichteren Freigeben der Maus sind in
  `613d79f` korrigiert. Optionale Vorprüfung und Abbruch sind in `f7adb47`
  umgesetzt. Beim manuellen Lobby-Test war Überspringen sichtbar, doch die
  nachfolgenden Startschritte lasen dieselben Dateien erneut. Der
  aktuelle Startpfad verwendet bei unverändertem Inhalt ein gültiges
  Prüfergebnis erneut und prüft die Dateien, falls das Ergebnis fehlt oder
  ungültig ist. Der eingebaute Prüfworker des Linux-Pakets `f400af5c`
  meldete bei einer direkten Prüfung `reused_verification: true`.
  Die Schaltfläche zum Überspringen und den Fensterstart noch in beiden
  Paketen nachtesten.
- **Improper-quit dialog / Dialog nach Spielabbruch:** On 2026-11-28 the Linux
  Proton guest saw the untranslated game dialog before its Steam join.
  Choose **No** to retain the current settings when the legacy dialog appears.
  The shared launcher now archives the selected engine's stale exit marker on
  Windows and Linux when no matching process is running. It displays a
  short notice and starts with the current settings. Retest the installed
  packages after an interrupted game. / Am 28.11.2026 erschien beim
  Linux-Proton-Gast vor dem Steam-Beitritt der unübersetzte Spieldialog.
  **No** behält beim alten Dialog die aktuellen Einstellungen bei.
  Der gemeinsame Launcher legt nun unter Windows und Linux den alten
  Absturzmarker der gewählten Spielversion beiseite, wenn kein passender
  Prozess läuft. Er zeigt einen kurzen Hinweis und startet mit den aktuellen
  Einstellungen. Die fertigen Pakete nach einem Spielabbruch nachtesten.
  The exact `f400af5c` Windows supervisor archived the stale UO marker
  left by the forced QA stop and then started Pathfinder. The visual
  launcher notice and the Linux package retest remain open. /
  Der Windows-Sitzungshelfer aus `f400af5c` archivierte den alten
  UO-Marker nach dem erzwungenen Teststopp und startete danach Pathfinder.
  Der sichtbare Launcher-Hinweis und der Linux-Pakettest bleiben offen.
  [Windows archived marker / Archivierter Windows-Marker](../run/qa-release064-run3/evidence/mixed-run4-exit-marker-with-hidden.log)
- **Linux desktop switching / Linux-Desktopwechsel:** The user reported that
  the windowed Proton game still prevented switching to the desktop on KDE
  Wayland. KDE has Super+D for Show Desktop and Super+Page Down for minimizing
  the active window. Reproduce both with the game focused before declaring
  the issue fixed. / Beim Proton-Spiel im Fenstermodus meldete der Nutzer,
  dass der Wechsel zum Desktop unter KDE Wayland weiterhin blockiert ist.
  In KDE sind Super+D für die Arbeitsfläche und Super+Bild ab zum Minimieren
  des aktiven Fensters eingerichtet. Beides bei aktivem Spielfenster nachtesten.
  The installed `f400af5c` worker ran with fresh Proton Experimental in
  virtual KWin. The test verified Super+D toggling the compositor desktop
  before reaching gameplay. The isolated Wayland seat reported a keyboard
  and no pointer. After the startup modal closed, Xwayland rejected a
  `lock_pointer` request with a null argument and closed its connection.
  This run did not reach the focused-game shortcut check. /
  Der gepackte Sitzungshelfer `f400af5c` lief mit einem frischen Proton-
  Experimental-Präfix in virtuellem KWin. Super+D wechselte vor dem
  eigentlichen Spiel die Arbeitsflächenansicht. Die isolierte Wayland-
  Sitzung meldete eine Tastatur und kein Zeigergerät. Nach dem Schließen
  des Startdialogs brach Xwayland bei einer `lock_pointer`-Anfrage mit
  einem Null-Argument die Verbindung ab. Der Test erreichte die Prüfung
  der Tastenkürzel bei fokussiertem Spiel nicht.
  [Isolated Xwayland error / Isolierter Xwayland-Fehler](../run/qa-release064-run3/evidence/linux-focus/xwayland-pointer-failure.txt) ·
  [Compositor observation / Compositor-Beobachtung](../run/qa-release064-run3/evidence/linux-focus/fresh-proton-observation.txt)
- **Engine prompt after environment change / Engine-Dialog nach
  Umgebungswechsel:** On the first start with the fresh Proton prefix, the
  installed SP Improved profile displayed untranslated
  `WIN_COMPUTER_CHANGE_TITLE` and `WIN_COMPUTER_CHANGE_BODY`. With the
  modal focused, Tab and Enter dismissed it through the No button. Managed
  starts now take that same path automatically for the exact hardware-change
  prompt in the verified CoD and UO executables. The engine still records
  the detected hardware and keeps existing player settings. Other dialogs
  follow their existing paths. In isolated Wine, the UO control showed the
  dialog. With the source-built loader and launcher flag, UO loaded
  Pathfinder, kept the sound volume at 0.37, updated the hardware values
  and exited normally. CoD loaded Training. The injected settings did not
  trigger its prompt, so that branch still needs a runtime check. The UO
  prompt was verified with the packages in Linux/Wine and Windows 11 QEMU
  as recorded above. /
  Beim ersten Start mit dem frischen Proton-Präfix zeigte das installierte
  SP-Improved-Profil die unübersetzten Schlüssel `WIN_COMPUTER_CHANGE_TITLE`
  und `WIN_COMPUTER_CHANGE_BODY`. Tab und Enter schlossen den fokussierten
  Dialog über Nein. Bei über den Launcher verwalteten Starts antwortet
  CoDCoop jetzt automatisch mit Nein auf genau diese Hardware-Abfrage in
  den geprüften CoD- und UO-Programmdateien. Die Engine speichert weiterhin
  die erkannte Hardware und behält die vorhandenen Spieleinstellungen.
  Andere Dialoge folgen ihren bisherigen Abläufen. Im isolierten Wine
  zeigte der UO-Kontrolllauf den Dialog. Mit dem aus dem Quellstand gebauten
  Loader und dem Launcher-Schalter lud UO Pathfinder, behielt die
  Lautstärke 0,37, aktualisierte die Hardware-Werte und beendete sich
  regulär. CoD lud die Trainingsmission. Die eingesetzten Testwerte lösten
  die Abfrage dort nicht aus, daher steht die Laufzeitprüfung dieses Pfads
  noch aus. Die oben dokumentierten Pakettests bestätigten die UO-Abfrage
  unter Linux/Wine und Windows 11 in QEMU.
  [Original prompt / Ursprünglicher Dialog](../run/qa-release064-run3/evidence/linux-focus/fresh-proton-computer-change.jpg) ·
  [UO runtime results / UO-Laufzeitergebnisse](../run/qa-release064-run3/evidence/startup-prompt/runtime.json) ·
  [CoD native log / Natives CoD-Protokoll](../run/qa-release064-run3/evidence/startup-prompt/cod1-native.log) ·
  [Source suite / Quelltests](../run/qa-release064-run3/evidence/startup-prompt/full-source-tests.log)
- **Campaign switch after changing networks / Kampagnenwechsel nach
  Verbindungswechsel:** The 0.6.4 preview had two active players in
  Pathfinder after the Windows guest switched from Steam to local QEMU
  UDP. The switch request waited for three participants. The earlier
  Steam slot appeared to remain reserved. Cancel returned both players
  to the running Pathfinder session. The source launcher now asks the host
  whether to wait for reserved players or continue with connected players.
  Waiting keeps those seats in the switch roster. Repeat with the finished packages. /
  Die Vorschau 0.6.4 hatte zwei aktive Spieler in Pathfinder, nachdem
  der Windows-Gast von Steam zu lokalem QEMU-UDP gewechselt war. Beim
  Kampagnenwechsel wartete das Spiel auf drei Teilnehmer. Der frühere
  Steam-Platz war offenbar weiter reserviert. Nach dem Abbruch konnten
  beide in Pathfinder weiterspielen. Im aktuellen Quellstand wählt der
  Host zwischen Warten auf reservierte Mitspieler und dem Wechsel mit
  den derzeit verbundenen Spielern. Beim Warten bleiben reservierte
  Plätze für diesen Wechsel eingeplant. Mit den fertigen Paketen nachtesten.
  [First switch attempt / Erster Wechselversuch](../run/qa-connect064-run1/evidence/united-fronts-switch-reserved-steam-slot.json)
- **Modern displays / Moderne Monitore:** Preserve the configured game
  resolution and aspect ratio on Windows and Linux. When the player
  applies graphics settings in setup, the resolution and field of view
  also reach the separate United Offensive, SP Improved and United Fronts
  profiles. Linux graphical setup measures the primary screen in physical
  pixels. Both installers offer 1920×1200 and 3440×1440. When starting
  with local Mesa software libraries on Windows, the launcher disables
  legacy automatic video mode selection and sizes the window from the game
  configuration and available desktop area. The launcher records the
  requested size alongside the smaller size saved by the engine. At the next
  launch, it uses the requested size again as far as the available desktop
  allows. A new resolution saved in setup or in the game takes precedence
  over that record.
  Verify 1920×1080 and 2560×1440, a 16:10 window and
  ultrawide when hardware is available. Check that the HUD, Co-op menu
  and connection notices remain visible and correctly placed at typical
  desktop scaling. Include a return to the desktop and a campaign restart.
  / Eingestellte Spielauflösung und Seitenverhältnis auf Windows und
  Linux erhalten. Beim Anwenden der Grafikeinstellungen im Setup
  übernehmen auch die eigenen Profile von United Offensive, SP Improved
  und United Fronts Auflösung und Sichtfeld. Das grafische Linux-Setup
  ermittelt die Auflösung des Hauptmonitors in physischen Pixeln. Beide
  Installer bieten 1920×1200 und 3440×1440 an.
  Beim Start mit lokalen Mesa-Softwarebibliotheken unter Windows
  schaltet der Launcher die alte automatische Modusauswahl ab. Die
  Fenstergröße richtet sich nach der Spielkonfiguration und dem verfügbaren
  Desktop-Bereich. Der Launcher merkt sich die gewünschte Größe zusätzlich
  zur kleineren Größe, die die Engine speichert. Beim nächsten Start
  verwendet er die gewünschte Größe wieder, soweit sie auf den Desktop passt.
  Eine neue Auflösung, die im Setup oder im Spiel gespeichert wurde, hat
  Vorrang.
  1920×1080, 2560×1440, 16:10 und, falls verfügbar, Ultrawide prüfen.
  Dabei auf HUD, Coop-Menü und Verbindungsmeldungen bei üblicher
  Desktop-Skalierung achten. Den Desktop-Wechsel und einen
  Kampagnenneustart mitprüfen.
  On 2026-11-28, SP Improved loaded Pathfinder through Proton on an isolated
  Linux X11 display. The rendered game window matched the requested size at
  1920×1080, 1920×1200, 2560×1440 and 3440×1440. The 16:10 and ultrawide
  screenshots show the briefing centered at its original aspect ratio.
  The same mission also rendered at 3440×1440 fullscreen, with the
  compass, crosshair, ammunition and health visible. Physical monitors,
  desktop focus and the updated Co-op menu still need packaged acceptance. /
  Am 28.11.2026 lud SP Improved unter Proton auf einem isolierten
  Linux-X11-Display die Mission Pathfinder. Das Spielfenster entsprach
  exakt den eingestellten Größen 1920×1080, 1920×1200, 2560×1440 und
  3440×1440. Bei 16:10 und Ultrawide blieb das Briefing zentriert und
  behielt sein Seitenverhältnis. Dieselbe Mission wurde auch im Vollbild
  mit 3440×1440 dargestellt. Kompass, Fadenkreuz, Munition und Gesundheit
  waren sichtbar. Physische Monitore, Desktop-Wechsel und das überarbeitete
  Coop-Menü mit den fertigen Paketen nachtesten.
  [Linux display test / Linux-Auflösungstest](../run/qa-connect064-run1/evidence/display-linux-native-matrix.json)
  [Ultrawide fullscreen / Ultrawide-Vollbild](../run/qa-connect064-run1/evidence/display-linux-ultrawide-gameplay.jpg)

  A Windows 11 VM source retest loaded United Fronts with Mesa at 1280×720
  and kept the requested 2560×1440 in the game profile. After a second
  launch and a clean exit, the launcher selected 2560×1440 from that
  profile when the test simulated a larger desktop. The available area
  was simulated for the second size only. /
  Im Quellstand-Test in der Windows-11-VM lud United Fronts mit Mesa bei
  1280×720 und behielt die gewünschten 2560×1440 im Spielprofil. Nach einem
  weiteren Start und regulären Beenden wählte der Launcher aus diesem
  Profil wieder 2560×1440, als der Test eine größere Arbeitsfläche
  simulierte. Nur die größere Arbeitsfläche wurde simuliert.
  [Mesa restart test / Mesa-Neustarttest](../run/qa-connect064-run1/evidence/mesa-resolution-roundtrip.json)
- **Language / Sprache:** German was selected during Linux setup, while the
  launcher opened in English. A later source change defaults the launcher to
  German on a German desktop and keeps the saved launcher choice on later
  launches. The game language is set in setup. The Qt regression passed
  against that source change, which still needs a rebuilt package test. /
  Das Linux-Setup wurde auf Deutsch eingestellt. Der Launcher öffnete sich
  trotzdem auf Englisch. Ein neuerer Quellstand startet den Launcher auf
  einem deutschen Desktop auf Deutsch und erhält bei späteren Starts die
  gespeicherte Launcher-Sprache. Die Spielsprache wird im Setup eingestellt.
  Der Qt-Regressionstest bestand im Quellstand. Die neu gebauten Pakete
  müssen noch mit dieser Änderung geprüft werden.
- **In-game UI / Spielmenü:** In the earlier 0.6.4 preview, connection
  feedback overlapped menu labels and Co-op appeared below Quit. The shared
  source menu builder now places **Co-op** below the load-game action,
  removes **Mods** from the main menu, and reserves areas for join feedback
  in the main menu and Co-op dialog. The four generated menu overlays passed
  geometry and order checks using the installed game and add-on archives.
  On Linux with Proton, the English main menus rendered the updated order and
  waiting-for-host message in all four variants. SP Improved was checked in a
  private fullscreen display at 3440×1440 and 3840×2160 with the game’s
  automatic mode. At 4K the centered 4:3 menu used 75% of the display height. Verify menu scale and pointer hit
  targets on a physical display. The automated click did not open the Co-op
  dialog. Packaged Windows and Linux acceptance still needs both languages,
  fullscreen and windowed modes, and readable completion and error states. /
  In der früheren Vorschau 0.6.4 überlagerten Verbindungsmeldungen die
  Menütexte. Co-op erschien unter „Beenden“. Der gemeinsame Menügenerator
  setzt **Co-op** unter „Spiel laden“, entfernt **Mods** aus dem Hauptmenü
  und reserviert im Hauptmenü und im Coop-Dialog Platz für Beitrittsmeldungen.
  Reihenfolge und Abstände wurden anhand der vier Menüs geprüft, die aus
  den installierten Spiel- und Erweiterungsarchiven erzeugt wurden.
  Unter Linux mit Proton erschienen die neue Reihenfolge und die Meldung
  zur Host-Suche in allen vier englischen Hauptmenüs. SP Improved wurde
  im isolierten Vollbild bei 3440×1440 und 3840×2160 mit der automatischen
  Auflösung des Spiels geprüft. Bei 4K nutzte das zentrierte 4:3-Menü 75 %
  der Bildschirmhöhe. Menügröße und
  Mausklickflächen auf einem echten Monitor prüfen. Der automatisierte
  Klick öffnete den Coop-Dialog nicht. Bei der Paketabnahme unter Windows
  und Linux sind beide Sprachen, Fenster und Vollbild sowie die Lesbarkeit
  der Erfolgs- und Fehlermeldungen noch zu prüfen.
  [Source menu check / Menüprüfung im Quellstand](../run/qa-native-menu064-run1/evidence/overlay-verification.log)
  · [Ultrawide](../run/qa-native-menu064-run1/evidence/sp_improved-fullscreen-main.jpg)
  · [4K](../run/qa-native-menu064-run1/evidence/sp_improved-4k-main.jpg)
- **Windows startup / Windows-Spielstart:** The installed preview still shows
  `WIN_IMPROPER_QUIT_TITLE` after an unclean exit. The current launcher source
  archives a stale marker after checking for a running engine and gives a
  readable notice. The older launcher also reproduced the OpenGL startup
  failure on the VM. The source now applies the known Mesa settings when the
  local software OpenGL libraries are present. A native VM test from source
  archived an existing marker and reached the game menu in windowed mode
  without the old dialog. Retest both in a fresh Windows package. / Die
  installierte Vorschau zeigt nach unsauberem Beenden noch
  `WIN_IMPROPER_QUIT_TITLE`. Der aktuelle Launcher-Quellstand prüft auf einen
  laufenden Spielprozess, archiviert die veraltete Markierung und zeigt einen
  verständlichen Hinweis. Die ältere Vorschau reproduzierte außerdem den
  OpenGL-Startfehler in der VM. Der Quellstand verwendet jetzt die erprobten
  Mesa-Einstellungen, wenn die lokalen Software-OpenGL-Bibliotheken vorhanden
  sind. Der native VM-Test aus dem Quellstand archivierte einen vorhandenen
  Marker und erreichte im Fenstermodus das Spielmenü ohne den alten Dialog.
  Beides im frisch gepackten Windows-Launcher prüfen.
  The installed `f400af5c` session worker completed an additional solo
  Pathfinder run in the VM. Local Mesa files were present. The log shows
  launch arguments for 1280×720 windowed and a requested size of 1920×1080.
  The process exited with code 0. The check covered the bundled worker.
  Native Windows hardware remains open. /
  Der installierte Sitzungshelfer aus `f400af5c` absolvierte einen
  Pathfinder-Einzellauf in der VM mit lokalen Mesa-Dateien. Das
  Spielprotokoll zeigt Startparameter für 1280×720 im Fenstermodus und
  eine Wunschauflösung von 1920×1080. Der Spielprozess endete mit Exitcode 0.
  Geprüft wurde der gepackte Sitzungshelfer. Echte Windows-Hardware
  steht zur Prüfung aus.
  [Windows renderer parameters / Windows-Grafikparameter](../run/qa-release064-run3/evidence/windows-input/renderer-configuration.log) ·
  [Pathfinder after input / Pathfinder nach den Eingaben](../run/qa-release064-run3/evidence/windows-input/pathfinder-after-input.jpg)
- **Windows movement / Windows-Bewegung:** The host and guest controlled their
  own players after the focus check. The Windows VM still stuttered while the
  window was visible. The LAN ICMP sample was below 1 ms and its animation
  updates were down to 10–12 per second in the visible run. Diagnose after the
  connection tests with a solo comparison and, if available, native hardware.
  / Nach der Fokusprüfung steuerten Host und Gast ihre eigene Figur. Die VM
  ruckelte auch sichtbar. Der LAN-Ping lag in der Stichprobe unter 1 ms, im
  sichtbaren Lauf sanken die Animationsupdates auf 10–12 pro Sekunde. Nach den
  Beitrittstests allein und möglichst auf echter Hardware vergleichen.
- **VM input / VM-Eingabe:** In PS/2 mode the user's pointer could leave the
  window before the Windows pointer reached the desktop edge. The GTK shortcut
  now selects the absolute USB tablet on startup. Its **Show Windows desktop**
  action selects the tablet and minimizes guest windows. **Use game mouse**
  selects the relative PS/2 mouse without restarting the VM.
  QMP verified both modes in the running VM. Retest the edges, in-game mouse
  movement, and clipboard transfer by hand. / Im PS/2-Modus konnte der Zeiger
  das VM-Fenster verlassen, bevor der Windows-Zeiger den Rand erreichte. Die
  GTK-Verknüpfung aktiviert beim Start die absolute USB-Tablet-Maus. Ihre Aktion
  **Windows-Desktop anzeigen** stellt die Desktopmaus wieder her und minimiert
  die Gastfenster. **Spielmaus aktivieren** schaltet auf die relative PS/2-Maus.
  QMP bestätigte beide Modi in der laufenden VM. Fensterränder,
  Bewegung im Spiel und Zwischenablage manuell nachtesten.
  In the headless `f400af5c` VM test, three relative mouse events changed
  native yaw by 2.64°. A 600 ms W press moved the local player 124.4
  game units. The USB tablet and Win+M exposed the Windows desktop.
  The test restored the initial virtual pointer mode. /
  Im QMP-Test ohne sichtbares GTK-Fenster änderten drei relative Mausimpulse die
  native Blickrichtung um 2,64°. Ein Druck auf W für 600 ms bewegte die
  lokale Figur um 124,4 Spieleinheiten. Nach Umschalten auf das USB-Tablet
  und Win+M war der Windows-Desktop sichtbar. Der Test stellte den
  ursprünglichen Zeigermodus wieder her.
  [Native input proof / Nachweis der Spieleingaben](../run/qa-release064-run3/evidence/windows-input/input-proof.json) ·
  [Visible Windows desktop / Sichtbarer Windows-Desktop](../run/qa-release064-run3/evidence/windows-input/windows-desktop.jpg)
- **VM keyboard / VM-Tastatur:** Windows uses the German keyboard by default.
  QEMU GTK captured Ctrl+Alt+Q as Quit even with window closing disabled. The
  local VM launcher removes that accelerator. A diskless GTK instance closed
  before the fix and stayed running afterward. / Windows verwendet die
  deutsche Tastatur als Standard. QEMU GTK fing Strg+Alt+Q trotz gesperrtem
  Fenster-X als Beenden ab. Der lokale VM-Starter entfernt diese Tastenkombination
  aus dem QEMU-Menü. Eine GTK-Instanz ohne Platte wurde vor dem Fix beendet und
  lief danach weiter.
- **VM clipboard / VM-Zwischenablage:** The Windows SPICE agent was running,
  but the QEMU GTK display did not enable clipboard sharing. The VM starter
  now enables it explicitly. After restarting QEMU, a Linux test string pasted
  into Windows with the GTK window focused. The reverse direction remains open.
  / Der Windows-SPICE-Agent lief. Die GTK-Anzeige von QEMU hatte die
  Zwischenablage nicht aktiviert. Der VM-Starter aktiviert sie jetzt explizit.
  Nach dem QEMU-Neustart ließ sich bei aktivem GTK-Fenster ein Linux-Testtext
  in Windows einfügen. Die Gegenrichtung bleibt offen.
- **Internet setup / Internet-Einrichtung:** The shared launcher links to the
  bilingual instructions for router forwarding, Windows/Linux firewall and
  joining from a second connection. Verify with the packaged launcher and a
  real guest. / Der gemeinsame Launcher verlinkt auf die zweisprachigen Schritte
  für Router, Windows-/Linux-Firewall und Beitritt aus einem zweiten Netz. Im
  gepackten Launcher und mit einem echten Mitspieler abnehmen.
- **Public IPv4 lookup / Öffentliche IPv4 ermitteln:** The installed Linux
  preview's HTTPS lookup failed. The same binary returned a public IPv4 when
  given the system certificate bundle. The fresh standalone Linux launcher
  lookup passed with the certificate environment overrides unset. Verify the
  launcher button in the release packages on Linux and Windows. / Der
  HTTPS-Abruf der installierten Linux-Vorschau schlug fehl und funktionierte mit
  explizitem Systemzertifikatsspeicher. Der frisch gepackte Linux-Launcher
  bestand den Abruf ohne gesetzte Zertifikatsvariablen. Die Schaltfläche in
  den Release-Paketen unter Linux und Windows prüfen.

- **Default join port / Standardport beim Beitritt:** The Windows 0.6.4
  preview did not explain what to enter when the Tailscale dashboard showed
  only the host IPv4. The shared launcher and both connection guides now
  explain that an IPv4 without a port uses UDP 28960. Verify the hint in both
  packaged launchers. / In der Windows-Vorschau 0.6.4 fehlte der Hinweis,
  wenn die Tailscale-Verwaltung nur die Host-IPv4 anzeigte. Der gemeinsame
  Launcher und beide Anleitungen erklären nun, dass IPv4 ohne Portangabe
  UDP 28960 verwendet. Hinweis in beiden gepackten Launchern prüfen.
- **Tailscale in the host view / Tailscale in der Host-Ansicht:** In the
  Windows 0.6.4 preview, the host view showed LAN and public IPv4 while the
  Tailscale tunnel was up. The current source has a separate Tailscale
  IPv4 row with the game port and a copy action. Retest the row with
  Tailscale connected and verify that it updates when Tailscale connects
  while the launcher is open. The source now shows the connection state
  and offers the relevant action to open the official installation or
  sign-in flow, or to open the Tailscale device list to create a share link.
  The join view also links to the Tailscale setup guide.
  Test the complete flow on Windows and Linux with separate accounts and
  both host roles. / Die Windows-Vorschau 0.6.4 zeigte in der Host-Ansicht
  nur LAN und öffentliche IPv4, obwohl der Tailscale-Tunnel aktiv war.
  Der Quellstand hat bereits eine eigene Tailscale-IPv4-Zeile mit
  Spielport und Kopierfunktion. Im Paket prüfen, dass die Zeile auch
  aktualisiert wird, wenn Tailscale bei offenem Launcher verbunden wird.
  Der Quellstand zeigt jetzt den Verbindungsstatus und bietet die passende
  Aktion für Installation, Anmeldung oder die Tailscale-Geräteliste zum
  Erstellen eines Freigabelinks. Die Beitrittsansicht verlinkt ebenfalls
  die Tailscale-Einrichtung. Den Ablauf unter Windows und Linux
  mit getrennten Konten und beiden Host-Rollen prüfen.
- **Windows session exit / Sitzungsende unter Windows:** During host-role
  preparation, the installed 0.6.4 preview displayed a generic failure after
  the game exited with Windows status `0xC000013A`. The source distinguishes
  that interruption from a clean exit and other errors, with the exit code
  retained in Details. Retest the three cases in the Windows package. /
  Beim Vorbereiten des Rollentauschs
  meldete die installierte Windows-Vorschau 0.6.4 einen allgemeinen Fehler
  nach einem Spielende mit Windows-Status `0xC000013A`. Der Quellstand
  unterscheidet die Unterbrechung vom normalen Ende und von anderen
  Fehlern. Der Exitcode bleibt in den Details. Alle drei Fälle im
  Windows-Paket nachtesten.
- **First-time Tailscale setup / Erste Einrichtung von Tailscale:** The
  join hint now spans the available width. The expandable guide shows
  separate host and guest steps and opens the device list or a pasted
  Tailscale invite. Native Windows and Linux previews are staged for the
  manual test. Existing cross-account shares were kept. Creating and
  accepting a fresh share and checking the final packages remain open. /
  Der Beitrittshinweis nutzt jetzt die verfügbare Breite. Die aufklappbare
  Anleitung zeigt die Schritte für Host und Mitspieler und öffnet die
  Geräteliste oder einen eingefügten Tailscale-Freigabelink. Die nativen
  Windows- und Linux-Vorschauen sind für den manuellen Test vorbereitet.
  Bestehende Freigaben bleiben eingerichtet. Das Erstellen und Annehmen
  einer neuen Freigabe sowie die Prüfung der fertigen Pakete stehen aus.
  The launcher now keeps its header in view, puts the campaign selector
  inside advanced options, and shows the Tailscale action for the current
  stage. Windows MSI removal finished successfully and the native preview
  showed the install button. Old local Tailscale state was set aside in
  the VM. Linux verified the missing-client view in an isolated namespace.
  Reinstallation, sign-in and a new share still need interactive testing. /
  Der Launcher hält die Kopfzeile sichtbar, zeigt die Kampagnenwahl in
  den Startoptionen und bietet je nach Tailscale-Status den nächsten
  Schritt an. Die MSI-Deinstallation unter Windows war erfolgreich und
  die native Vorschau zeigte die Installationsschaltfläche. Vorherige
  lokale Tailscale-Daten wurden in der VM beiseitegelegt. Unter Linux
  wurde die Ansicht ohne Client isoliert geprüft. Neuinstallation,
  Anmeldung und eine neue Freigabe stehen interaktiv noch aus.
  On Linux, Connect Tailscale now invokes the installed client with
  `tailscale up` and opens an official sign-in URL if the client emits one.
  Tests covered streamed login output and the administrator-permission
  message. The real Linux client was exercised in the isolated preview
  without a daemon and produced the expected service message. Fresh
  interactive sign-in remains open. / Unter Linux führt Tailscale verbinden
  jetzt `tailscale up` aus und öffnet bei Bedarf den offiziellen Anmeldelink.
  Tests decken die Linkausgabe und den Hinweis auf Administratorrechte ab.
  Der echte Linux-Client zeigte in der isolierten Vorschau ohne Dienst
  den erwarteten Hinweis. Die interaktive Erstanmeldung steht noch aus.
  The desktop click test starts with an explicit disconnect and waits for
  the user to select Connect Tailscale. An installed system client that
  rejects the unprivileged attempt can use the Linux desktop administrator
  prompt. / Der Desktop-Klicktest trennt Tailscale nach Freigabe und wartet
  auf den Klick auf Tailscale verbinden. Verweigert der System-Client den
  Versuch ohne Administratorrechte, kann der Launcher die Systemabfrage
  öffnen.

- **Launcher identity / Launcher-Kennung:** The window now shows the
  version and build next to the title. Address copies show a brief
  confirmation in the footer, and United Fronts lobby and equipment
  controls sit in its advanced options. The older installed preview
  reported unavailable for public IPv4. The user and a current source
  worker both confirmed the lookup on Linux with the newer launcher. /
  Neben dem Titel stehen Version und Build. Die Fußzeile bestätigt
  kopierte Adressen kurz sichtbar. Lobby und Ausrüstung für United Fronts
  stehen bei dessen erweiterten Optionen. Die ältere installierte Vorschau
  meldete die öffentliche IPv4 als nicht verfügbar. Der Nutzer und der
  aktuelle Hilfsprozess bestätigten den Abruf mit dem neueren Linux-Launcher.

- **Manual onboarding feedback / Rückmeldung zur Einrichtung:** The user
  found the Linux Tailscale procedure clear. For the next Windows guest
  test, the host Wi-Fi had lost its phone association. The saved hotspot
  profile was reactivated. The Windows public IPv4 then matched the mobile
  uplink and differed from the wired Linux uplink. /
  Der Nutzer fand den Linux-Ablauf für Tailscale verständlich. Vor dem
  nächsten Windows-Test war die WLAN-Verbindung zum Handy getrennt.
  Nach Wiederaktivierung des Hotspot-Profils entsprach die öffentliche
  IPv4 der Windows-VM dem Mobilfunkanschluss und wich vom kabelgebundenen
  Linux-Anschluss ab.

- **Windows Tailscale sign-in / Windows-Tailscale-Anmeldung:** When the
  installed client required sign-in, the old button launched a second tray
  instance and showed console logs. The launcher now uses the same monitored
  Tailscale command on both platforms and opens the official sign-in link.
  The connection view explains LAN, recommends Tailscale across networks,
  and links to public IPv4 port forwarding. / Die Windows-Schaltfläche
  startete bei ausstehender Anmeldung eine weitere Tray-Instanz und zeigte
  Konsolenausgaben. Auf beiden Plattformen verwendet der Launcher jetzt
  denselben Tailscale-Befehl und öffnet den offiziellen Anmeldelink.
  Die Verbindungsansicht erklärt LAN, empfiehlt Tailscale für getrennte
  Netze und verlinkt die Portweiterleitung für eine öffentliche IPv4.
  The Windows guest had a pending AuthURL in Tailscale status with no
  usable link in the command output. The launcher now checks both sources
  and offers to reopen sign-in. A native VM click confirmed that CoDCoop
  found the pending link and requested the browser. Finishing sign-in
  remains a manual step. / In der Windows-VM lag der Anmeldelink im
  Tailscale-Status bereit. Der Launcher prüft jetzt zusätzlich diesen
  Status und kann die Anmeldung erneut öffnen. Der native Klicktest
  bestätigte den Link und den Aufruf des Browsers. Die Anmeldung selbst
  bleibt manuell.

- **Campaign design / Kampagnenablauf:** The 0.6.4 scope includes one
  continuous co-op campaign with consistent improvements across Call of
  Duty, United Offensive and United Fronts. Evaluate the improvements
  and campaign-specific conflicts before changing the default profiles. /
  Für 0.6.4 eine durchgehende Coop-Kampagne mit einheitlichen Verbesserungen
  über Call of Duty, United Offensive und United Fronts hinweg anbieten.
  Verbesserungen und kampagnenspezifische Konflikte prüfen, bevor sich
  die Standardprofile ändern.
- **Fresh Tailscale share and VM input / Neue Tailscale-Freigabe und
  VM-Eingabe:** The user signed in again on Windows, shared the newly
  registered `cooptest-1`, and accepted on Linux. The host's Start menu
  had focus and the QEMU tablet was active. After focusing the game and
  selecting the relative PS/2 mouse, a native test captured forward
  movement and camera rotation on Pathfinder. The guest joined through
  the new share and the Windows host counted two players. The launcher
  now opens the device page for its own Tailscale IPv4 and ignores rapid
  repeated opens of the same URL. Automatic QEMU input switching remains
  open. / Nach der erneuten Windows-Anmeldung hat der Nutzer das neue
  Gerät `cooptest-1` freigegeben und die Freigabe unter Linux angenommen.
  Das Windows-Startmenü hatte den Fokus und das QEMU-Tablet war aktiv.
  Nach dem Wechsel zum Spielfenster und zur relativen PS/2-Maus wurden
  Vorwärtsbewegung und Kameradrehung auf Pathfinder im nativen Spiel
  nachgewiesen. Der Gast trat über die neue Freigabe bei und der
  Windows-Host zählte zwei Spieler. Der Launcher öffnet jetzt die
  Geräteseite seiner eigenen Tailscale-IPv4 und fängt schnelle
  Wiederholungsklicks auf denselben Link ab. Automatischer Wechsel
  der QEMU-Eingabe bleibt offen.
- **Manual Tailscale check / Manueller Tailscale-Test:** On 2026-11-28 the
  user manually confirmed movement and mutual player visibility on
  Pathfinder with Windows hosting and Linux joining. During the same
  session, Linux mouse movement briefly appeared to move the Windows
  player. Focus, earlier automated input and game behavior were not
  distinguished in that observation. Retest with clear foreground
  ownership and no injected input while the user controls either player. /
  Am 28.11.2026 bestätigte der Nutzer im Spiel Bewegung und gegenseitige
  Sichtbarkeit auf Pathfinder mit Windows als Host und Linux als Gast.
  Kurzzeitig schien eine Mausbewegung unter Linux auch die Windows-Figur
  zu bewegen. Fensterfokus, vorangegangene Testeingaben und Spielverhalten
  wurden dabei nicht getrennt geprüft. Gezielt mit eindeutigem
  Fensterfokus und ohne automatisierte Eingriffe beim Spielen nachtesten.

- **Launch verification / Prüfung beim Spielstart:** Automatic start and join
  reuse a successful full verification only when the tracked inventory and
  file metadata still match. A missing or outdated record triggers a full
  verification. The manual Check installation action always performs the full
  check. / Start und Beitritt nutzen eine erfolgreiche vollständige Prüfung
  erneut, solange Dateiliste und Dateimetadaten übereinstimmen. Fehlt der
  Nachweis oder ist er veraltet, prüft CoDCoop die Dateien vollständig.
  Die Schaltfläche Installation prüfen löst immer eine vollständige Prüfung aus.
  Measured on existing installations on 2026-11-28, the full and reused
  checks took 12.06 s and 0.45 s on Linux, and 55.03 s and 1.40 s in the
  Windows VM. The final packaged UI is still due for acceptance. /
  Auf den vorhandenen Installationen dauerten die vollständige und die
  wiederverwendete Prüfung am 28.11.2026 unter Linux 12,06 s und 0,45 s sowie
  in der Windows-VM 55,03 s und 1,40 s. Die Abnahme der fertigen Pakete steht aus.

### Connection acceptance / Verbindungsabnahme

1. **LAN:** Linux host and Windows VM guest joined an ongoing mission using
   private IPv4. Reverse roles remain open. / Linux als Host und Windows-VM als
   Gast sind in derselben laufenden Mission. Die umgekehrte Richtung ist offen.
2. **Public IPv4 / Öffentliche IPv4:** A simulated two-home-network UDP test
   passed. Actual game joins across two internet connections remain open for both
   host roles. Start a mission, share public IPv4:port and join from the second
   connection. / Simulierter UDP-Test mit zwei Heimnetzen bestanden. Reale
   Spielbeitritte über zwei Internetanschlüsse stehen für beide Host-Rollen aus.
   Mission starten, öffentliche IPv4 mit Port teilen, aus dem zweiten Netz beitreten.
3. **Lobby:** Manual acceptance passed in both host roles on 2026-11-28
   using the 0.6.4 preview game runtime. With Windows hosting, Linux joined
   the pre-mission lobby over Tailscale. With Linux hosting, Windows joined
   it over Steam. In both runs the two logs showed two players in the lobby
   before the host started Pathfinder. The guest followed automatically
   and joined as slot 1. /
   Der manuelle Lobby-Test bestand am 28.11.2026 in beiden Host-Rollen
   mit der Spielvorschau 0.6.4. Mit Windows als Host trat Linux über
   Tailscale der Lobby bei. Mit Linux als Host trat Windows über Steam bei.
   In beiden Läufen meldeten beide Spielprotokolle zwei Spieler in der Lobby,
   bevor der Host Pathfinder startete. Der Gast folgte automatisch und
   trat auf Spielerplatz 1 bei.
   [Windows host / Windows als Host](../run/qa-connect064-run1/evidence/lobby-windows-host-linux-guest.json)
   [Linux host / Linux als Host](../run/qa-connect064-run1/evidence/lobby-linux-host-windows-guest-pass.json)
4. **Steam:** On 2026-11-28, with the 0.6.4 preview game and SP Improved,
   the Windows launcher run initialized AppID 480 and published join presence.
   The Steam overlay was unavailable. The Linux launcher run using system Wine
   could not locate the Steam client. A separate Linux launch using Proton
   Experimental initialized AppID 480, with the overlay unavailable. The
   installs have matching Core and loader DLLs and use different Steam accounts.
   Confirm both accounts are Steam friends. Start a mission on the host and
   relaunch the guest into the same campaign before testing each join route.
   First join through the launcher with a numeric SteamID64 prefixed by
   `steam:`. Then test **Join Game** from the Steam friends list, an actual
   **Invite to Play**, and the in-game **Join [name]** action when visible.
   For the overlay invite, confirm the host can open the overlay via its
   Steam launch entry. Repeat with the host roles reversed. The launcher
   source now accepts bare SteamID64 and numeric Steam profile URLs.
   A clear Linux Steam startup path remains a 0.6.4 improvement. /
   Am 28.11.2026 initialisierte der Windows-Start mit der Spielvorschau 0.6.4
   und SP Improved die App-ID 480 und meldete die Sitzung als beitretbar.
   Das Steam-Overlay war nicht verfügbar. Der Linux-Start mit System-Wine
   fand den Steam-Client nicht. Ein separater Linux-Start mit Proton
   Experimental initialisierte App-ID 480. Das Overlay war nicht verfügbar.
   Beide Installationen verwenden identische Core- und Loader-DLLs und
   getrennte Steam-Konten. Prüfen, dass beide bei Steam befreundet sind.
   Auf dem Host eine Mission starten und den Gast vor jedem Beitrittsweg
   frisch in derselben Kampagne öffnen. Zuerst im Launcher mit `steam:` und der numerischen SteamID64 beitreten.
   Dann **Spiel beitreten** in der Steam-Freundesliste, eine echte
   Einladung über **Zum Spiel einladen** und, falls sichtbar, **Join [Name]**
   im Spiel testen. Für die Overlay-Einladung vorher prüfen, ob der Host das
   Overlay nach dem Start über seinen Steam-Eintrag öffnen kann.
   Mit vertauschten Host-Rollen wiederholen. Der Quellstand akzeptiert
   jetzt SteamID64 ohne Präfix und numerische Steam-Profillinks.
   Ein klarer Steam-Startweg unter Linux bleibt für 0.6.4 offen.
   [Linux Proton preflight / Linux-Proton-Vorprüfung](../run/qa-connect064-run1/evidence/steam-linux-proton-preflight.json)
   [Runtime and account check / Laufzeit- und Kontoprüfung](../run/qa-connect064-run1/evidence/steam-preflight-build-and-accounts.json)
   **Windows host → Linux guest, manual Steam-ID join:** On 2026-11-28 the
   guest targeted the confirmed host SteamID64. Windows hosted Pathfinder
   and published join presence. Windows could not fetch the Steam relay
   configuration. The guest's Steam relay was ready, but joins
   timed out with 5003 before the Windows host saw an incoming Steam session.
   The Windows VM had its default route on the phone-hotspot adapter while
   Linux Wi-Fi was disconnected and a scan did not show the saved hotspot. HTTPS TCP probes from Windows timed out at both Steam and Microsoft.
   Restore and verify the mobile uplink, check relay readiness, and repeat
   before assessing the invitation paths. The shared launcher source now
   shows a copyable Steam join address for the local host account. /
   **Windows als Host, Linux als Gast, manueller Steam-ID-Beitritt:**
   Am 28.11.2026 verwendete Linux nachweislich die richtige SteamID64.
   Windows hostete Pathfinder und veröffentlichte die Sitzung in Steam.
   Windows konnte die Steam-Relay-Konfiguration nicht abrufen.
   Das Linux-Relay war bereit, die Beitritte liefen aber mit 5003 in
   Timeouts, bevor Windows eine eingehende Steam-Sitzung sah. Die Windows-VM
   hatte ihre Standardroute über den Handy-Hotspot-Adapter, während Linux
   vom WLAN getrennt war und der gespeicherte Hotspot bei der Suche nicht
   erschien. HTTPS-TCP-Tests unter Windows liefen bei Steam und Microsoft in
   Timeouts. Mobilfunkverbindung wiederherstellen und prüfen, Steam-Relay
   überprüfen und den Beitritt vor den Einladungswegen wiederholen. Der
   gemeinsame Launcher-Quellstand zeigt eine kopierbare Steam-Beitrittsadresse
   für das lokal ausgewählte Host-Konto.
   [Join evidence / Beitrittsnachweis](../run/qa-connect064-run1/evidence/steam-windows-host-linux-guest.json)
   [Windows HTTPS probes / Windows-HTTPS-Tests](../run/qa-connect064-run1/evidence/steam-windows-https-probes.json)
   **Steam-ID retry passed / Wiederholung per Steam-ID bestanden:** On
   2026-11-28, Windows hosted Pathfinder via the mobile uplink and Linux
   joined from the wired home connection. Both Tailscale clients were
   stopped. Windows accepted the Steam session and reported two live players.
   Linux confirmed joining Pathfinder. With the roles reversed, Linux
   accepted the Steam session, reported two players on Pathfinder and Windows
   confirmed its Steam join as slot 1. Tailscale remained stopped on both.
   Steam Friends and invitation results follow below. / Am 28.11.2026 hostete Windows Pathfinder über Mobilfunk
   und Linux trat vom kabelgebundenen Heimanschluss bei. Tailscale war auf
   beiden Seiten getrennt. Windows bestätigte die Steam-Sitzung und meldete
   zwei Spieler. Linux bestätigte den Beitritt in Pathfinder.
   Beim Rollentausch bestätigte Linux die Steam-Sitzung und zwei Spieler
   auf Pathfinder. Windows trat über Steam auf Spielerplatz 1 bei.
   Tailscale blieb auf beiden Seiten getrennt. Die Ergebnisse für
   Steam-Freundesliste und Einladung folgen unten.
   [Windows host / Windows als Host](../run/qa-connect064-run1/evidence/steam-windows-host-linux-guest-pass.json)
   [Linux host / Linux als Host](../run/qa-connect064-run1/evidence/steam-linux-host-windows-guest-pass.json)
   **Steam Friends with the guest game closed / Steam-Freundesliste bei
   geschlossenem Gastspiel:** On 2026-11-28 Steam showed the correct Linux
   host ID in its launch confirmation for Spacewar. The Windows CoDCoop
   process was absent and the host still counted one player. The screenshot
   proves Steam built the join request. Accepting the prompt and a completed
   cold join were not observed. Retest with the guest game open in the main
   menu and no active co-op connection. /
   Am 28.11.2026 zeigte Steam die richtige Linux-Host-ID in der
   Startbestätigung für Spacewar. Das Windows-Spiel lief nicht und der
   Host zählte weiterhin einen Spieler. Der Screenshot belegt die erzeugte
   Beitrittsanfrage. Bestätigung des Dialogs und erfolgreicher Beitritt
   aus geschlossenem Spiel sind offen. Mit offenem Spiel im Hauptmenü und
   ohne aktive Coop-Verbindung erneut testen.
   **Steam Friends with the game open passed / Steam-Freundesliste bei
   offenem Spiel bestanden:** On 2026-11-28 Windows joined the Linux host
   on Pathfinder from the Steam desktop friends list. The guest logged
   the Steam Rich Presence join callback and the completed mission join
   as slot 1. The host confirmed the Steam session and two players.
   Two callbacks were logged in five seconds. The source of the duplicate
   was not confirmed. The reverse host role passed too. Linux logged the
   Steam callback and joined as slot 1, while Windows counted two players
   on Pathfinder. / Am 28.11.2026 trat Windows über die Steam-Freundesliste dem
   Linux-Host auf Pathfinder bei. Das Gastprotokoll meldete den
   Steam-Rich-Presence-Aufruf und den Missionsbeitritt auf Spielerplatz 1.
   Der Host bestätigte die Steam-Sitzung und zwei Spieler. Innerhalb
   von fünf Sekunden wurden zwei Aufrufe protokolliert. Die Ursache ist
   offen. Beim Rollentausch empfing Linux den Steam-Aufruf und trat auf
   Spielerplatz 1 bei. Windows meldete zwei Spieler auf Pathfinder.
   [Linux host / Linux als Host](../run/qa-connect064-run1/evidence/steam-friends-linux-host-windows-guest-pass.json)
   [Windows host / Windows als Host](../run/qa-connect064-run1/evidence/steam-friends-windows-host-linux-guest-pass.json)
   **Steam invitation with the game open passed / Steam-Einladung bei
   offenem Spiel bestanden:** On 2026-11-28 the user confirmed accepting a
   Linux host's Steam invitation on Windows. In the new run Windows recorded
   a Steam Rich Presence callback and joined Pathfinder as slot 1. Linux
   counted two players. Tailscale was stopped on both. The callback is shared
   with the Friends join route. The manual test identifies the route as an
   invitation. The Windows-host run also passed. Linux logged the
   callback and joined Pathfinder as slot 1, and Windows counted two
   players. Both Tailscale clients were stopped. Accepting with the guest
   game closed remains open. / Am 28.11.2026 bestätigte der Nutzer die Annahme einer
   Steam-Einladung des Linux-Hosts unter Windows. Im neuen Lauf protokollierte
   Windows einen Steam-Rich-Presence-Aufruf und trat Pathfinder auf
   Spielerplatz 1 bei. Linux zählte zwei Spieler. Tailscale war auf beiden
   Seiten getrennt. Steam verwendet denselben Aufruf wie beim Beitritt aus
   der Freundesliste. Der manuelle Test belegt den Weg über die Einladung.
   Auch mit Windows als Host war der Test erfolgreich. Linux protokollierte
   den Steam-Aufruf und trat Pathfinder auf Spielerplatz 1 bei. Windows
   zählte zwei Spieler. Tailscale war auf beiden Seiten getrennt.
   Die Annahme bei geschlossenem Gastspiel bleibt offen.
   [Linux host / Linux als Host](../run/qa-connect064-run1/evidence/steam-invite-linux-host-windows-guest-pass.json)
   [Windows host / Windows als Host](../run/qa-connect064-run1/evidence/steam-invite-windows-host-linux-guest-pass.json)
5. **Tailscale:** Linux host with a Windows VM guest passed on Pathfinder over
   a Frankfurt DERP relay, using separate accounts and separate internet
   connections. The user repeated the join from the installed Windows preview
   using just the Tailscale IPv4, and both game logs confirmed the join.
   Windows then hosted Pathfinder from the mobile uplink after it was
   shared to the Linux account. Linux joined from the wired uplink, Windows
   counted two players, and both logs confirmed the join. The reverse run
   first used the session worker and preview runtime. A repeat with the
   current native launcher source on both systems passed via the actual
   GUI buttons, including copying the Windows Tailscale IPv4 with its port.
   Release packages remain to be tested. / Linux-Host mit Windows-VM
   als Gast auf Pathfinder über ein
   Frankfurter DERP-Relay bestanden, mit getrennten Konten und Internetanschlüssen.
   Der Nutzer wiederholte den Beitritt über die installierte Windows-Vorschau
   mit der Tailscale-IPv4 ohne Port. Beide Spielprotokolle bestätigen den
   Beitritt. Nach der Freigabe der Windows-VM an das Linux-Konto hostete
   Windows Pathfinder über Mobilfunk. Linux trat über den Festnetzanschluss
   bei, Windows zählte zwei Spieler, beide Protokolle bestätigen den Beitritt.
   Der erste Test mit getauschten Rollen lief über den Sitzungshelfer und
   die Vorschau-Laufzeit. Die Wiederholung mit dem aktuellen nativen
   Launcher-Quellstand bestand auf beiden Systemen über die
   GUI-Schaltflächen, einschließlich Kopieren der Tailscale-IPv4 samt
   Port auf Windows. Die Release-Pakete stehen zur Abnahme aus.

6. **Rejoin an active mission / Wiederbeitritt in eine laufende Mission:**
   The 0.6.4 preview passed an automated Steam leave-and-rejoin check on
   2026-11-28. Linux hosted Pathfinder while the Windows guest left on
   purpose and joined again from the same game process using the local
   game command bridge. The Linux player count went from two to one and
   back to two. The guest log confirmed Steam and slot 1. Repeat on the
   packaged build. The checkpoint result is below. Campaign handoff is open.
   / Die Vorschau 0.6.4 bestand am 28.11.2026 den automatisierten
   Steam-Wiederbeitritt. Linux hostete Pathfinder, während der Windows-Gast
   die Sitzung über die lokale Spielschnittstelle absichtlich verließ und
   aus demselben Spielprozess erneut beitrat. Linux meldete zuerst zwei,
   dann einen und erneut zwei Spieler. Das Gastprotokoll bestätigte
   Steam und Spielerplatz 1. Im fertigen Paket wiederholen. Das
   Checkpoint-Ergebnis folgt unten. Der Kampagnenwechsel steht noch aus.
   [Rejoin evidence / Nachweis des Wiederbeitritts](../run/qa-connect064-run1/evidence/steam-active-mission-rejoin-pass.json)

7. **Checkpoint reload / Checkpoint laden:** On 2026-11-28 the 0.6.4
   preview passed a native save-and-load round trip in Pathfinder with
   Linux hosting and the Windows VM joining over local QEMU UDP. The test
   used a separate named save. After the Linux host loaded it, Windows
   prepared the new world, returned to its existing player slot and
   rendered Pathfinder without a new join command. Linux counted two
   live players and continued running. The mobile uplink was down before
   the test. Repeat on the packaged build. /
   Am 28.11.2026 bestand die Vorschau 0.6.4 den Test mit nativem
   Speichern und Laden in Pathfinder, Linux als Host und der Windows-VM
   als Gast über lokales QEMU-UDP. Der Test verwendete einen eigenen
   Spielstand. Nach dem Laden auf Linux bereitete Windows die neue
   Spielwelt vor, kehrte auf seinen bisherigen Spielerplatz zurück und
   zeigte Pathfinder ohne neuen Beitrittsbefehl an. Der Linux-Host
   zählte zwei Spieler und die Mission lief weiter. Die Mobilfunkverbindung
   war vor dem Test ausgefallen. Mit den fertigen Paketen wiederholen.
   [Checkpoint evidence / Checkpoint-Nachweis](../run/qa-connect064-run1/evidence/pathfinder-checkpoint-reload-pass.json)

8. **Campaign switch / Kampagnenwechsel:** On 2026-11-28 a clean two-player
   session on the 0.6.4 preview committed the switch from SP Improved
   (Pathfinder) to United Fronts (Training) over local QEMU UDP. Both sides
   recorded the same transaction and the host saved Pathfinder before the
   launchers restarted the games. Linux rendered Training. The Windows VM
   stopped at the OpenGL error, including on retry with a windowed
   United Fronts profile and in a separate explicit windowed start with
   mode 3 and software OpenGL allowed. The group switch did not pass.
   The Pathfinder transition save remains available. /
   Am 28.11.2026 erreichte der Wechsel von SP Improved (Pathfinder) zu
   United Fronts (Training) in einer frischen Zweier-Sitzung der Vorschau
   0.6.4 über lokales QEMU-UDP die Commit-Phase. Beide Seiten
   protokollierten denselben Wechsel.
   Vor dem Neustart der Spiele speicherte der Host Pathfinder. Linux zeigte
   Training an. Die Windows-VM blieb am OpenGL-Fehler hängen. Das geschah
   auch beim Wiederholen mit Fensterprofil und beim separaten Start mit
   explizitem Fenstermodus, Modus 3 und erlaubtem Software-OpenGL.
   Der gemeinsame Wechsel ist noch nicht bestanden. Der Pathfinder-
   Spielstand vom Wechsel bleibt verfügbar.
   [Switch log / Wechselprotokoll](../run/qa-connect064-run1/evidence/united-fronts-switch-clean-session-failure.json)
   [Windows OpenGL error / Windows-OpenGL-Fehler](../run/qa-connect064-run1/evidence/united-fronts-switch-windows-opengl.png)
   [Explicit render settings / Explizite Grafikeinstellungen](../run/qa-connect064-run1/evidence/united-fronts-windows-opengl-software-allowed.png)

   The isolated source retest passed on 2026-11-28 with the rebuilt Core,
   Linux Proton hosting, and Windows 11 QEMU joining over local UDP.
   Both supervisors completed the switch and rendered Training. Windows
   resumed in slot 1, and Linux counted two live players. Windows started
   at 1280×720 for the smaller VM desktop with 1920×1080 configured.
   Both supervisors archived test exit markers while another installation
   was open. This was a two-player run without a reserved seat.
   Repeat on the packaged build and separately with a reserved seat. /
   Der isolierte Quellstand-Test bestand am 28.11.2026 mit neu gebautem
   Core, Linux Proton als Host und Windows 11 QEMU als Gast über lokales
   UDP. Beide Launcher wechselten zu Training und zeigten die Mission an.
   Windows kehrte auf Platz 1 zurück. Linux zählte zwei aktive Spieler.
   Die VM startete bei eingestellten 1920×1080 mit 1280×720, passend zum
   kleineren Desktop. Beide Launcher archivierten die Test-Absturzmarkierung
   bei einer parallel geöffneten Installation. Der Lauf hatte zwei aktive
   Spieler ohne reservierten Platz. Im fertigen Paket und separat mit
   reserviertem Platz wiederholen.
   [Switch retest / Wiederholung des Kampagnenwechsels](../run/qa-connect064-run1/evidence/switch-fix-native-final-retest.json)

For this run, Linux and the Windows VM are signed in with separate Tailscale
accounts. Share only the Linux host with the Windows account, accept the share
on Windows, and join using the host's Tailscale IPv4 as shown there and UDP
28960. The source launcher can display and copy a host's Tailscale IPv4 with
the port. Verify that feature in the Windows and Linux packages.
/ Linux und die Windows-VM sind für diesen Lauf mit getrennten Tailscale-Konten
angemeldet. Nur den Linux-Host für das Windows-Konto freigeben. Die Freigabe
unter Windows annehmen und über die dort angezeigte Tailscale-IPv4 des Hosts
und UDP 28960 beitreten. Der Launcher kann im Quellstand die Tailscale-IPv4 des
Hosts mitsamt Port anzeigen und kopieren. Beide Pakete nachtesten.

The Windows VM's hotspot route was verified with its public IPv4 matching
the mobile uplink and differing from the Linux host's wired uplink. That
provides two real internet paths on one workstation. Game joins and the
Tailscale peer route are separate checks. / Die Windows-VM nutzt nachweislich
den Handy-Hotspot. Ihre öffentliche IPv4 stimmt mit dem Mobilfunkanschluss
überein und unterscheidet sich vom LAN-Anschluss des Linux-Hosts. Damit stehen
auf einem Rechner zwei echte Internetwege bereit. Spielbeitritt und
Tailscale-Verbindungsweg werden separat geprüft.

Evidence / Nachweise: `run/qa-connect064-run1/evidence`, including /
einschließlich `windows-hotspot-tailscale-join.json`,
`windows-launcher-hotspot-tailscale-join.json`,
`windows-host-hotspot-tailscale-join.json`,
`windows-hotspot-reconnected.json`,
`windows-new-share-rollentausch.json`,
`windows-tailscale-cli-auth.json`,
`tailscale-new-launcher-rollentausch.json`,
`tailscale-first-use-windows.png`, `tailscale-first-use-linux.png`,
`tailscale-uninstalled-windows.png`, `tailscale-uninstalled-linux-isolated.png`,
`windows-launcher-lan-join.json`, `nat-direct.json`,
`windows-motion-cadence.json` and / und `windows-installed-preview-preliminary-check.png`.

The reported fixes and requested additions are planned for 0.6.4. Finish the
open gameplay tests, recording new findings as they appear. Address the known
issues and additions, then build the Windows and Linux packages and repeat
the affected checks before release. Apply fixes during the gameplay tests
where a finding blocks a test. / Die gemeldeten Fehlerbehebungen und gewünschten
Ergänzungen gehören zu 0.6.4. Zuerst die offenen Spieltests abschließen und
neue Befunde direkt eintragen. Danach die bekannten Punkte umsetzen, die
Windows- und Linux-Pakete bauen und die betroffenen Fälle vor dem Release
erneut prüfen. Fehler, die einen Test blockieren, bereits während der
Spieltests beheben.

### 0.6.4 inventory / Bestandsaufnahme für 0.6.4

- **Remaining gameplay checks / Offene Spieltests:** Check the in-game Steam
  friend entry when visible. Cold Steam join with the guest game closed
  remains open, as Steam has shown a launch confirmation for Spacewar.
  Repeat LAN with Windows hosting. Verify leaving and rejoining,
  checkpoint reload and a campaign handoff on the release
  candidate. Direct public IPv4 is documented, and real gameplay across
  two internet connections remains open in both host roles.
  / Den Steam-Freundeseintrag im Spiel prüfen, wenn er erscheint.
  Der Steam-Beitritt bei geschlossenem Gastspiel bleibt offen. Steam
  zeigte dafür bisher eine Startbestätigung für Spacewar. LAN mit Windows
  als Host wiederholen. Verlassen und Wiederbeitritt, Laden eines Checkpoints und einen
  Kampagnenwechsel in der Release-Vorschau prüfen. Öffentliche IPv4 steht
  in der Anleitung, der echte Spieltest über zwei Internetanschlüsse
  bleibt für beide Host-Rollen offen.
- **Implementation and package checks / Umsetzung und Paketabnahme:** The
  preview source includes faster repeat verification, readable recovery
  from a stale exit marker, Windows VM OpenGL compatibility settings,
  Tailscale and Steam address sharing, and setup progress and launch
  shortcuts. Test clean installation and upgrade on both platforms, with
  launch from one working menu entry, cleanup of duplicate or obsolete
  CoDCoop entries and successful handoff from setup. Verify first-time Tailscale installation, sign-in, device sharing and
  acceptance from the packaged launchers. Verify language handoff, focus and minimizing under Linux Proton, and
  Windows input and motion in the VM. Keep a native Windows comparison open
  where a machine is available. / Der Vorschau-Quellstand enthält eine
  schnellere wiederholte Startprüfung, eine verständliche Behandlung alter
  Absturzmarker, OpenGL-Kompatibilitätseinstellungen für die Windows-VM,
  das Teilen von Tailscale- und Steam-Adressen sowie Installationsfortschritt
  und Startverknüpfungen. Neuinstallation und Update auf beiden Plattformen
  prüfen, einschließlich eines funktionierenden Menüeintrags, Bereinigung
  doppelter oder veralteter CoDCoop-Einträge und Übergabe vom Setup.
  Tailscale-Erstinstallation, Anmeldung, Gerätefreigabe
  und Annahme mit beiden Paketen prüfen. Sprachübergabe, Fokus und Minimieren unter Linux
  mit Proton sowie Eingabe und Bewegung in der Windows-VM prüfen.
  Einen Vergleich auf echter Windows-Hardware bei Verfügbarkeit offenhalten.
- **GUI polish / GUI-Feinschliff:** Keep the launcher behavior aligned on
  Windows and Linux. Review the host and join layouts with short windows and
  long German labels, address rows, status feedback and the Coop menu in
  both languages. / Den Launcher-Ablauf unter Windows und Linux
  einheitlich halten. Host- und Beitrittsansicht bei niedrigen Fenstern
  und langen deutschen Beschriftungen prüfen. Adresszeilen, Statusmeldungen
  und Coop-Menü in beiden Sprachen nachsehen.
- **Teammate names / Namen über Mitspielern:** The names now appear above
  visible co-op teammates in missions. Each client uses its own camera and
  the active slots in the current world. CoDCoop uses the configured
  player name when Steam has no name. Local two-player UDP tests under
  Linux/Wine showed the other player's name on both screens in CoD Classic
  at 640×480 and United Offensive at 1280×720. In the widescreen check
  the name followed the moving teammate away from the center. Both test
  runs ended cleanly. The same runtime also showed both names after a real
  checkpoint reload in CoD Classic and shut down cleanly. An earlier CoD
  Classic run reported a Miles audio crash at shutdown.
  A separate attempt with Wine audio disabled failed during initialization.
  Release package checks on Windows and Linux still need on-screen
  verification after a checkpoint, rejoin and campaign switch, and with
  LAN, Tailscale and Steam. /
  Die Namen erscheinen in der Mission über sichtbaren Coop-Mitspielern.
  Jeder Rechner verwendet seine eigene Kamera und die aktiven Plätze der
  aktuellen Spielwelt. Wenn Steam keinen Namen liefert, verwendet CoDCoop
  den eingestellten Spielernamen. Im lokalen UDP-Test mit zwei Spielern
  unter Linux/Wine war der jeweils andere Name auf beiden Bildschirmen zu
  sehen. Getestet wurden CoD Classic bei 640×480 und United Offensive bei
  1280×720. Im Breitbild folgte der Name dem Mitspieler auch außerhalb der
  Bildschirmmitte. Beide Testläufe wurden sauber beendet. Mit demselben
  Runtime-Build erschienen in CoD Classic beide Namen auch nach einem
  echten Checkpoint-Neuladen. Auch dieser Lauf endete sauber. Ein früherer
  Test in CoD Classic meldete einen Miles-Absturz beim Beenden. Ein weiterer Versuch mit
  deaktivierter Wine-Audioausgabe scheiterte bei der Initialisierung.
  Die Paketabnahme auf Windows und Linux umfasst noch die Anzeige nach
  Checkpoint, Wiederbeitritt und Kampagnenwechsel sowie LAN, Tailscale und
  Steam.
  [CoD Classic](../run/qa-nameplate-render064-run1/evidence/cod1-visible-guest.jpg)
  · [United Offensive](../run/qa-nameplate-render064-run1/evidence/uo-widescreen-motion.jpg)
  · [Checkpoint](../run/qa-nameplate-render064-run1/evidence/cod1-checkpoint-guest.jpg)

## Historical development checkpoints / Historische Entwicklungsstände

This section records the dev.6 and early 0.6 milestones. See the 0.6.4
section above for the current release status. /
Dieser Abschnitt dokumentiert dev.6 und die frühen Meilensteine von 0.6.
Der aktuelle Release-Stand steht oben im Abschnitt zu 0.6.4.

Historical reference / Historische Referenz: 2026-11-22,
`feat/0.6.0-coop-suite`, starting point / Ausgangspunkt `801dfd4`,
local checkpoints / lokale Zwischenstände `4a6d36f`, `3288c23`, `7b1428f`.

### 0.6.1 — Steam join fix / Steam-Beitritt repariert

0.6.1 ports upstream `1cfb017` (adapted): the sender identity in
`SteamNetworkingMessage_t` is at offset 12 on 32-bit builds, not 16, so the host
previously answered every Steam peer with the bogus SteamID `0x01100001` and no
Steam join completed. `tools/fakesteam.cpp` (a stand-in `steam_api.dll`) and
`tools/qa_coop.py --steam-api` make the transport testable with two players on
one PC. Verified with a two-player CoD 1 `training` smoke on Linux/Wine: host
accepted the session, joiner moved 238.7 units, clean shutdown
(`run/qa-steam-fake1`, `transport=steam-fake`). Steam with two real accounts
remains untested and is not claimed.
/ 0.6.1 übernimmt Upstream `1cfb017` (angepasst): Die Absender-Identität in
`SteamNetworkingMessage_t` liegt auf 32-Bit-Builds bei Offset 12, nicht 16.
Dadurch antwortete der Host jedem Steam-Peer bisher mit der falschen SteamID
`0x01100001`, und kein Steam-Beitritt kam zustande. `tools/fakesteam.cpp` (eine
Ersatz-`steam_api.dll`) und `tools/qa_coop.py --steam-api` machen den Transport
mit zwei Spielern auf einem PC testbar. Geprüft mit einem Zwei-Spieler-Smoke auf
CoD 1 `training` unter Linux/Wine: Host nahm die Sitzung an, der Beitretende
bewegte sich 238,7 Einheiten, sauberes Beenden (`run/qa-steam-fake1`,
`transport=steam-fake`). Steam mit zwei echten Konten bleibt ungeprüft und wird
nicht behauptet.

### Native Windows acceptance / Native Windows-Abnahme — 2026-11-26

The 0.6.0 package was verified on real Windows 11 Pro (build 26300) in a
QEMU/KVM VM (UEFI + TPM 2.0, no GPU, `intel-hda` audio). `Install-CoD-Coop.exe
--yes --game C:\CoDTest060 --suite-source …` exits 0 with "installation complete;
required suite files verified.", and `coop\suite-check.exe check C:\CoDTest060`
re-verifies every required file by SHA256 after the QA runs. The installed
protocol-9 suite then passes `tools/qa_coop_windows.py` on `training`: four
players on CoD 1 (172.3 / 229.9 / 110.1 units of joiner movement) and two
players on UO (200.0), SP Improved (154.4) and United Fronts (173.2), each with
a real connect, advancing remote command clocks, rejected packets from
unallocated endpoints and clean shutdowns. This is a
connection/liveness/movement smoke, not a campaign playthrough. Environment
notes: the VM needs Mesa x86 25.3.6 `llvmpipe` (Mesa 26.3.1 llvmpipe/softpipe
fail to create a pixel format and Mesa d3d12 crashes in `libgallium_wgl.dll`
while the map loads surfaces), `MESA_EXTENSION_MAX_YEAR=2005`, and a game folder
that still contains the shipped `miles/` directory. Full evidence, commands and
rejected driver paths: `run/qa-win-native1/NOTES.md`.
/ Das 0.6.0-Paket wurde auf echtem Windows 11 Pro (Build 26300) in einer
QEMU/KVM-VM geprüft (UEFI + TPM 2.0, keine GPU, `intel-hda`-Audio). Der Installer
endet mit Exit 0, `suite-check.exe` bestätigt danach jede Pflichtdatei per
SHA256, und die installierte Protocol-9-Suite besteht den nativen Smoke auf
`training`: vier Spieler in CoD 1 und zwei Spieler in UO, SP Improved und United
Fronts. Das ist ein Verbindungs-/Liveness-/Bewegungs-Smoke,
kein Kampagnen-Durchspiel. Umgebungsdetails und Belege in
`run/qa-win-native1/NOTES.md`.

### Current checkpoint / Aktueller Zwischenstand

#### November22 addendum / Ergänzung 22. November

This addendum supersedes pending statements below. Nothing has been published.
/ Diese Ergänzung ersetzt ältere Offen-Angaben unten. Nichts wurde veröffentlicht.

- **M0 Noville diagnosis checkpoint / M0-Diagnose Noville:** local commits
  `3cd492e` (owned-process write watchpoint), `bf2dbb8` (QA all-weapon-media
  path and four-receipt gate) and `67fe3f3` (module+RVA resolution). Nothing
  pushed or published. The watchpoint fixture passes 9/9 under Wine
  (`watch.exe` sha256
  `7ddc8a2baaa37f4d3526f43f8de2d204734eeb007b92f647084cc17a7de9d71c`,
  `fixture.exe` sha256
  `04b80b011d0d07563a65d9903c19fb3d99fa403f0197c8ffd8e88a222c191c5e`) and
  never selects a game. `./build.sh` passes; `python3 -m unittest discover -s
  tests` reports 378 tests OK with 46 environment skips (`run/unit-m0.log`).
  `CODCOOP_QA_ALL_WEAPON_MEDIA` registers every existing native definition
  before GSC on both sides; it requires QA, deferral, UO and the United Fronts
  variant and grants no inventory. The Noville experiment with that flag is
  kept in `run/qa-noville-m1-awm1*`; no result is claimed before it completes.
  / Drei lokale Commits, nichts veröffentlicht; Fixture 9/9, Build und
  Regressionstests grün.
- **M1 planned kit union / M1 geplante Kit-Union:** local commits `237b4c3`
  (plan-scoped union) and `1802cab` (trace pid, `--min-nodes`). The four-player
  Noville run `run/qa-noville-m1-union7` PASSes with
  `--experimental-gmi-loader --experimental-plan-union-media
  --experimental-borrow-trees`: the host declares 15 planned definitions
  (14 kit weapons plus the map-registered `thompson28`), the export stays at
  347 models/119 weapons, all three joiners verify the strict native
  index/name/registered mapping, and the four fresh kits pass. No `MT_AllocIndex`
  failure occurs with borrowed trees. `MatchWeapons`, registration guards,
  ID order and capacity are unchanged; the union and the map-scoped extra are
  QA-only, and catalog enum numbers are resolved to native definition names.
  This is not native Windows/Steam acceptance and not a production registry fix.
  / Zwei lokale Commits, nichts veröffentlicht. Noville-Vier-Spieler-Lauf
  `union7` besteht mit geplanter Union und geliehenen Bäumen; Host deklariert
  15 Definitions, Export bleibt 347/119, alle drei Joiner bestehen das strikte
  Mapping, vier frische Kits bestehen, kein `MT_AllocIndex`-Fehler. QA-only,
  keine Produktionslösung und keine Windows/Steam-Abnahme.
- **M2 watch negative / M2-Watch-Negativ:** local commit `9e39e60` adds
  `--duration` so the departure fits the watchpoint cap. In
  `run/qa-noville-m1-watch3` all three joiners attach and arm on the shared
  988-node definition (`definition+4`, expected 988), the four-player scenario
  PASSes, and every watcher reports `hit:false` with a clean detach after the
  process exits. No game thread writes that field during a clean departure in
  the borrow configuration. The earlier `0xff000000` corruption
  (`run/qa-cod1-four/history/1795329148842541172/453995-native-crash-stop.json`,
  entity341, 988 nodes) therefore predates or bypasses the borrowed-tree path;
  it remains an own-free/ownership defect, not a native write. This is a
  negative observation, not a safety proof for other leave paths (reload,
  disconnect/rejoin) and not a production fix.
  / Lokaler Commit `9e39e60`; Watch `watch3` meldet für alle drei Joiner
  `hit:false` auf `definition+4` (988 Nodes) bei sauberem PASS. Kein nativer
  Schreibzugriff; die frühere Korruption bleibt ein Defekt des eigenen
  Free-/Ownership-Pfads. Kein Beweis für Reload/Disconnect und keine
  Produktionslösung.
- **M3 reload/rejoin and writer / M3 Reload/Rejoin und Writer:** local commit
  `5cbf05a` adds the native checkpoint roundtrip to the four-role scenario and
  re-arms the tree watch per map generation. `run/qa-noville-m1-reload2`
  PASSes: real host `savegame`/`loadgame`, all three joiners rejoin the restored
  world, move 105.9/209.1/250.8 units, no allocator failure and a clean
  shutdown. `run/qa-noville-m1-reload-watch1` PASSes and identifies the writer:
  on generation 1 all three joiners hit `definition+4` with `0xFFFFFFFF`,
  written by the engine `memset` at RVA `0x2C460` (store IP RVA `0x2C49B`);
  generation 2 has no hit. The engine poisons the shared XAnim definition
  during map teardown. An own tree freed after that teardown reads the poisoned
  node count, which is the earlier `0xff000000` free-entry corruption. Borrow
  avoids it because no own tree survives the teardown. This is a causal
  diagnosis, not a production fix; promoting borrowing still needs native
  Windows/Steam and further map coverage.
  / Commit `5cbf05a`; Reload `reload2` besteht (drei Joiner zurück, Bewegung,
  kein Alloc-Fehler, sauberer Shutdown). Watch `reload-watch1` findet den
  Writer: Engine-`memset` RVA `0x2C460` schreibt `0xFFFFFFFF` auf
  `definition+4` beim Map-Teardown (Generation 1), Generation 2 ohne Treffer.
  Eigener Baum nach dem Teardown liest die vergiftete Node-Zahl → frühere
  `free-entry`-Korruption. Borrow vermeidet das. Kausale Diagnose, keine
  Produktionslösung; Windows/Steam und weitere Karten fehlen.
- **M4 stale-tree free guard / M4 Guard für veraltete Bäume:** the own-tree free
  path now records the node count at creation and skips the free when the
  shared definition reports a different count (the teardown `0xff` fill).
  `run/qa-noville-m1-reload3` PASSes with borrow (185.4/146.1/223.7 units after
  the reload, no guard hit, no allocator failure). `run/qa-brecourt-m4-guard1`
  PASSes without borrow (165.5/181.1/208.3 units, reload, no allocator failure);
  the guard did not trigger there because Brecourt does not reach the Noville
  teardown path. The exact Noville non-borrow path is still blocked by the
  7918-byte join allocation, so the guard is a conservative crash guard, not a
  proven production fix, and it deliberately leaks a stale block until the pool
  reset instead of freeing with a poisoned size.
  / Eigener Free-Pfad merkt sich die Node-Zahl beim Erzeugen und überspringt den
  Free, wenn die geteilte Definition eine andere Zahl meldet (Teardown-`0xff`).
  `reload3` besteht mit Borrow, `brecourt-m4-guard1` ohne Borrow; der Guard
  wurde dort nicht ausgelöst, weil Brecourt den Noville-Teardown-Pfad nicht
  erreicht. Der exakte Noville-Ohne-Borrow-Pfad bleibt durch die
  7918-Byte-Join-Allokation blockiert. Konservativer Crash-Guard, kein
  bewiesener Produktionsfix; veralteter Block wird bis zum Pool-Reset bewusst
  nicht freigegeben.
- **M5 production native-tree adoption / M5 Produktions-Übernahme nativer Bäume:**
  UO joiners now reuse the engine's own animation tree instead of freeing the
  DObj and allocating a duplicate. Ownership is captured before the host
  attaches (while the entity type is still intact), validated against the
  native owner slot and tracked in the shared native-reference table, so
  `JoinerAdvanceAnims`, leave and free paths treat it as Game-owned. No
  `CODCOOP_QA_DEFER_MODELS`/borrow gate; the QA borrow remains available.
  `run/qa-noville-m5-adopt5` PASSes four-player Noville without borrow with the
  native checkpoint reload: 68/49/49 adoptions, all joiners rejoin and move
  (144.7/212.2/269.0 units), no `MT_AllocIndex` failure, no guard hit and a
  clean shutdown. Remaining own trees are limited to entities without a
  pre-attach native owner (late-spawned tanks/humans, `owner=0`); the M4 guard
  stays the backstop for those. Evidence secured in
  `run/qa-noville-m5-adopt5/evidence/`. Native Windows/Steam and further map
  coverage remain open.
  / UO-Joiner übernehmen jetzt den nativen Animationsbaum des Motors, statt den
  DObj zu leeren und einen zweiten Baum zu allokieren. Die Ownership wird vor
  dem Host-Attach erfasst (Entity-Typ noch intakt), gegen den nativen
  Owner-Slot geprüft und in der gemeinsamen Native-Referenztabelle geführt;
  Advance-, Leave- und Free-Pfad behandeln sie als Game-eigen. Kein
  QA-Deferred-/Borrow-Gate nötig, QA-Borrow bleibt verfügbar. `adopt5` besteht
  vier Spieler Noville ohne Borrow inklusive Checkpoint-Reload (68/49/49
  Übernahmen, Bewegung 144.7/212.2/269.0, kein Alloc-Fehler, kein
  Guard-Treffer, sauberer Shutdown). Verbleibende Eigenbäume nur für Entities
  ohne vorab erfassten Native-Owner (spät gespawnte Panzer/Menschen,
  `owner=0`); der M4-Guard bleibt Backstop. Windows/Steam und weitere Karten
  offen.
- **M6 join recovery after a load stall / M6 Rejoin nach einem Ladestock:**
  Foy exposed a reconnect loop. A joiner whose verified native world was already
  prepared answered the timeout-recovery `M_MAP` through `QueueJoinerMap`, but
  `BootInterceptMap` returned `true` before the recovery state was cleared, so
  the joiner neither reloaded nor rejoined; the host then freed the slot after
  8 s of silence and the joiner repeated the loop every second. `QueueJoinerMap`
  now ends recovery before the boot interception and, when the prepared native
  world is current (`BootNativeWorldReady`, one source for that condition),
  unfreezes the local server and rejoins that world without a reload — the same
  attach path the first join uses, including `M_WORLD_READY`. Negatives:
  `run/qa-foy-m5-adopt1` (no fix, host drops slot 1) and
  `run/qa-foy-m5-adopt2` (recovery ends, but `frozen` still blocked
  `JoinerHijack`, so `joined` never became true). The QA liveness gate measured a
  single 2-second window and reported a false stall while three Foy clients were
  still loading; `qa.wait_liveness` keeps the strict predicate (host advancing,
  every remote active with an advancing command clock) and allows a bounded
  20-second window instead. `run/qa-foy-m5-adopt4` then caught a harness bug in
  that helper (it indexed a transiently incomplete connect state instead of
  waiting for it); the helper now treats an incomplete state as "not yet".
  `run/qa-foy-m5-adopt5` passed connect and liveness and exposed the next
  Foy-specific fact: a peer that reaches the host before its own map is ready is
  dropped during that load (host slot timeout 8 s) and rejoins into the
  `PRESERVED` disposition of the same native identity. The fixture accepts
  `FRESH` or `PRESERVED` for the same identity and still proves the current-epoch
  kit through `coop_qa_kit_applied_N` plus the concrete per-slot inventory check.
  / Foy hat eine Reconnect-Schleife aufgedeckt. Ein Joiner, dessen verifizierte
  native Welt bereits vorbereitet war, beantwortete das Recovery-`M_MAP` über
  `QueueJoinerMap`, aber `BootInterceptMap` gab `true` zurück, bevor der
  Recovery-Zustand gelöscht war: kein Reload, kein Rejoin, Host gibt den Slot
  nach 8 s Stille frei, Schleife im Sekundentakt. `QueueJoinerMap` beendet die
  Recovery jetzt vor der Boot-Interception und nutzt bei aktueller vorbereiteter
  Welt (`BootNativeWorldReady`) den normalen Attach-Pfad ohne Reload, inklusive
  `M_WORLD_READY`. Negative: `qa-foy-m5-adopt1` (ohne Fix, Host gibt Slot 1
  frei) und `qa-foy-m5-adopt2` (Recovery endet, aber `frozen` blockierte
  `JoinerHijack`, `joined` wurde nie wahr). Das Liveness-Gate maß zusätzlich nur
  ein starres 2-s-Fenster und meldete einen falschen Stall, während drei
  Foy-Clients noch luden; `qa.wait_liveness` behält die strenge Bedingung und
  erlaubt ein begrenztes 20-s-Fenster. `qa-foy-m5-adopt5` passierte Connect und
  Liveness und zeigte den nächsten Foy-Effekt: Ein Peer, der den Host erreicht,
  bevor seine eigene Karte fertig ist, wird während dieses Ladens gedroppt
  (Host-Slot-Timeout 8 s) und kommt danach in der `PRESERVED`-Disposition
  derselben nativen Identität zurück. Die Fixture akzeptiert `FRESH` oder
  `PRESERVED` bei gleicher Identität und belegt das Kit der aktuellen Epoche
  weiterhin über `coop_qa_kit_applied_N` plus die konkrete Inventarprüfung je
  Slot.
- **M7 Foy own-tree ceiling, capture merge / M7 Foy-Eigenbaum-Grenze und Capture-Zusammenführung:**
  `run/qa-foy-m5-adopt6` reached the checkpoint reload and failed inside the
  joiner with `MT_AllocIndex: failed allocation of 45 bytes for script usage`.
  The pool was not exhausted by adoptions (`active 16`) but by own trees
  (`own_trees` 189/91/77); join1 carried the most because its recovery rejoin
  re-ran `QACaptureNativeTrees`, which cleared the table and therefore lost the
  ownership captured before the first attach, so every soldier it met again
  became an own tree. `QACaptureNativeTrees` now keeps each owner whose slot
  still points at the captured tree in the same world generation and only drops
  what the slot no longer confirms (a real reload still clears everything
  through the generation change). This is the same diagnosis upstream fixes in
  `1435a93` by moving own trees to the heap; M9 closes the pool ceiling by
  moving joiner own trees and host body trees to the heap, so Foy is the map
  that needed them.
  / `run/qa-foy-m5-adopt6` erreichte den Checkpoint-Reload und scheiterte im
  Joiner mit `MT_AllocIndex: failed allocation of 45 bytes for script usage`.
  Der Pool war nicht durch Übernahmen (`active 16`), sondern durch Eigenbäume
  erschöpft (`own_trees` 189/91/77); join1 hatte die meisten, weil sein
  Recovery-Rejoin `QACaptureNativeTrees` erneut ausführte, die Tabelle leerte
  und damit die vor dem ersten Attach erfasste Ownership verlor — jeder erneut
  getroffene Soldat wurde zum Eigenbaum. `QACaptureNativeTrees` behält jetzt
  jeden Owner, dessen Slot in derselben Weltgeneration noch auf den erfassten
  Baum zeigt, und verwirft nur, was der Slot nicht mehr bestätigt (ein echter
  Reload leert weiterhin alles über den Generationswechsel). Es ist dieselbe
  Diagnose, die Upstream in `1435a93` mit Heap-Bäumen behebt; M9 schließt die
  Pool-Grenze mit Heap-Bäumen für Joiner-Eigenbäume und Host-Körper, Foy war
  die Karte, die sie braucht.
- **M8 Brecourt four-player pass / M8 Brecourt mit vier Spielern:**
  `run/qa-brecourt-m5-adopt1` PASSes on the first attempt with the same flags as
  Foy: four players, no borrow, `active 15` adoptions per joiner, 11 own trees
  each, no `MT_AllocIndex` failure, no guard hit, checkpoint reload restored the
  world for all three joiners (movement 106.2/50.3/170.0 after the reload,
  268.6/177.7/120.3 in the observation phase) and every process shut down
  cleanly. It ran the pre-M7 binary (`build/codcoop_core.dll` 677376 B), so the
  capture merge and the heap trees are not part of this pass.
  / `run/qa-brecourt-m5-adopt1` besteht im ersten Versuch mit denselben Flags wie
  Foy: vier Spieler, kein Borrow, `active 15` Übernahmen je Joiner, je 11
  Eigenbäume, kein `MT_AllocIndex`-Fehler, kein Guard-Treffer, der
  Checkpoint-Reload stellt die Welt für alle drei Joiner wieder her (Bewegung
  106,2/50,3/170,0 nach dem Reload, 268,6/177,7/120,3 in der Beobachtungsphase)
  und alle Prozesse fahren sauber herunter. Er lief mit der Binärdatei von vor
  M7 (`build/codcoop_core.dll` 677376 B), Capture-Merge und Heap-Bäume sind also
  nicht Teil dieses Laufs.
- **M9 Foy four-player pass, keep-alive in the packet pump / M9 Foy-Vier-Spieler-PASS, Keep-Alive im Paket-Pump:**
  `run/qa-foy-m9-keepalive1` PASSes four-player Foy with the full 0.6 path:
  production native-tree adoption, heap own trees, heap host bodies and the
  upstream ports. Every gate passes (real connect, liveness, four
  FRESH/PRESERVED kits, movement, own-ammo fire, authoritative body scope,
  MG/bazooka and pistol/binocular selection, native checkpoint reload, clean
  shutdown). 32 adoptions per joiner (16 per attach) and 7 own trees each after
  the reload; no `MT_AllocIndex` failure and no `ERROR:` line in any of the four
  consoles. Host bodies: 19 created, 11 replaced; the `9494 bytes` checkpoint
  failure needed heap host bodies, not only joiner trees. Checkpoint reload:
  joiners free 43/38/34 old trees, rejoin at 09:53:05-08 with restored
  pose/health/inventory and then move 306.7/239.7/279.9 units (observation
  110.5/178.2/378.3); `QACaptureNativeTrees` logs `0 kept from the previous
  capture`, so the reload really rebuilt the world. The decisive liveness fix:
  Foy's native load leaves the joiner's cgame at 0 frames/s for ~10-20 s while
  `M_PING` was sent only from `Coop_FrozenFrame`; the host freed the slot after
  8 s, the joiner recovered and the loop repeated (`qa-foy-m8-heapbody1`: drops
  at 09:41:25/32, `host silent for 15005 ms`, liveness gate failed). The ping now
  also runs from `Coop_GetPacket`, the packet pump that keeps running while the
  client frame is stopped; in m9 no joiner logs `host silent` and all three stay
  attached through the loads. Unit tests 382 OK / 46 skips; build 679936 B.
  Evidence `run/qa-foy-m9-keepalive1/evidence/` (8.3 MB), runtime copies deleted.
  The same build then passed the two earlier maps: `run/qa-noville-m10-keepalive1`
  (44/46/47 adoptions, 17 old trees per joiner, reload movement
  98.9/203.0/157.6, 0 `failed allocation`, 0 `ERROR:`, no `host silent`) and
  `run/qa-brecourt-m10-keepalive1` (30 adoptions each, 11 old trees, reload
  movement 126.3/132.1/130.7, same clean result).
  / `run/qa-foy-m9-keepalive1` besteht vier Spieler auf Foy mit dem vollen
  0.6-Pfad: Produktions-Übernahme nativer Bäume, Heap-Eigenbäume,
  Heap-Host-Körper und die Upstream-Ports. Alle Gates bestehen (echter Connect,
  Liveness, vier FRESH/PRESERVED-Kits, Bewegung, eigener Munitionsverbrauch,
  autoritativer Körperumfang, MG/Bazooka- und Pistole/Fernglas-Auswahl,
  nativer Checkpoint-Reload, sauberer Shutdown). 32 Übernahmen je Joiner
  (16 pro Attach), je 7 Eigenbäume nach dem Reload; kein `MT_AllocIndex`-Fehler
  und keine `ERROR:`-Zeile in einer der vier Konsolen. Host-Körper: 19 erzeugt,
  11 ersetzt; der `9494-Byte`-Checkpoint-Fehler brauchte Heap-Host-Körper, nicht
  nur Joiner-Bäume. Checkpoint-Reload: Joiner geben 43/38/34 alte Bäume frei,
  kommen 09:53:05-08 mit Pose/Leben/Inventar zurück und bewegen sich danach
  306,7/239,7/279,9 Einheiten (Beobachtung 110,5/178,2/378,3);
  `QACaptureNativeTrees` meldet `0 kept from the previous capture`, der Reload
  hat die Welt also wirklich neu aufgebaut. Entscheidender Liveness-Fix: Foys
  nativer Ladevorgang lässt das cgame des Joiners ~10-20 s bei 0 Bildern/s,
  während `M_PING` nur aus `Coop_FrozenFrame` kam; der Host gab den Slot nach
  8 s frei, der Joiner erholte sich, die Schleife wiederholte sich
  (`qa-foy-m8-heapbody1`: Freigaben 09:41:25/32, `host silent for 15005 ms`,
  Liveness-Gate scheiterte). Der Ping läuft jetzt auch aus `Coop_GetPacket`,
  dem Paket-Pump, der weiterläuft, während der Client-Frame steht; in m9 meldet
  kein Joiner `host silent` und alle drei bleiben durch die Ladevorgänge
  verbunden. Unit-Tests 382 OK / 46 Skips; Build 679936 B. Evidenz
  `run/qa-foy-m9-keepalive1/evidence/` (8,3 MB), Laufzeitkopien gelöscht.
  Derselbe Build bestand danach die beiden früheren Karten:
  `run/qa-noville-m10-keepalive1` (44/46/47 Übernahmen, 17 alte Bäume je
  Joiner, Reload-Bewegung 98,9/203,0/157,6, 0 `failed allocation`, 0 `ERROR:`,
  kein `host silent`) und `run/qa-brecourt-m10-keepalive1` (je 30 Übernahmen,
  11 alte Bäume, Reload-Bewegung 126,3/132,1/130,7, gleiches sauberes
  Ergebnis).
- **M11 campaign coverage, bastogne1 rejoin renderer / M11 Kampagnenabdeckung, Bastogne1-Renderer beim Rejoin:**
  `run/qa-bastogne1-m11-coverage1` FAILs at the first movement after the native
  checkpoint reload, although everything before it passes: four kits, own ammo,
  authoritative bodies, MG/bazooka and pistol/binoculars selection, 5.4 MB of
  observations and screenshots. The reload itself works (save 19:12:56, load
  19:13:02, the three saved ghosts disconnected 19:13:04, all three joiners back
  PRESERVED at 19:13:40-50) and the host keeps receiving their commands
  (`ctrl=729` per five seconds). The joiners are simply still catching up:
  `snaps=0` for the first five seconds after the rejoin and only 2 frames/s, so
  `+forward` cannot reach the host inside `move_remote`'s fixed ten-second
  window. bastogne1 is the widest map so far (303 models) and its rejoin takes
  about 40 s instead of the few seconds on Foy. The fixture now waits for
  `restored_world_rendered`: every joiner must advance `snapshot_num` and
  `snapshot_time` beyond its rejoin state before input is injected. That is a
  stronger precondition instead of a wider movement window; a joiner that never
  renders still fails, with a precise reason. `run/qa-bastogne1-m12-render1`
  then passed that precondition and failed the same gate for a second, unrelated
  reason: the host recorded `forward=127` for the peer and the player moved 0.18
  units. The restored pose is exactly where the pre-reload walk had stopped —
  the spawn faces an obstacle and the 160-unit walk ended against it — so
  `+forward` cannot move again. The fixture now probes the four walk directions
  (`move_with_room`) and keeps the strict per-direction oracle (`forward>0` or
  `back<0`, an advanced command clock and more than five units); only a peer
  that moves in none of the four fails, with the list of blocked keys. The same
  m12 run also shows the `52dd2bc` module-load port working before any session:
  `modulo de juego cargado en 20000000` and `checkpoint: carga tambien a los
  remotos guardados` at 05:15:57, minutes before the host connected.
  / `run/qa-bastogne1-m11-coverage1` scheitert an der ersten Bewegung nach dem
  nativen Checkpoint-Reload, obwohl alles davor besteht: vier Kits, eigener
  Munitionsverbrauch, autoritative Körper, MG/Bazooka- und
  Pistole/Fernglas-Auswahl, 5,4 MB Beobachtungen und Screenshots. Der Reload
  selbst funktioniert (Speichern 19:12:56, Laden 19:13:02, die drei
  gespeicherten Geister 19:13:04 getrennt, alle drei Joiner 19:13:40-50 als
  PRESERVED zurück) und der Host empfängt ihre Kommandos weiter (`ctrl=729` pro
  fünf Sekunden). Die Joiner holen nur noch auf: `snaps=0` in den ersten fünf
  Sekunden nach dem Rejoin und nur 2 Bilder/s, deshalb erreicht `+forward` den
  Host nicht im festen Zehn-Sekunden-Fenster von `move_remote`. Bastogne1 ist
  die bisher größte Karte (303 Modelle) und der Rejoin dauert rund 40 s statt
  weniger Sekunden wie auf Foy. Die Fixture wartet jetzt auf
  `restored_world_rendered`: jeder Joiner muss `snapshot_num` und
  `snapshot_time` gegenüber seinem Rejoin-Stand erhöhen, bevor Eingaben
  injiziert werden. Das ist eine strengere Vorbedingung statt eines weiteren
  Bewegungsfensters; ein Joiner, der nie rendert, scheitert weiterhin, mit
  präzisem Grund. `run/qa-bastogne1-m12-render1` besteht diese Vorbedingung
  danach und scheitert am selben Gate aus einem zweiten, unabhängigen Grund:
  Der Host verzeichnet `forward=127` für den Peer, und der Spieler bewegt sich
  0,18 Einheiten. Die wiederhergestellte Pose ist genau dort, wo der Lauf vor
  dem Reload endete — der Spawn zeigt auf ein Hindernis, der 160-Einheiten-Lauf
  stieß dagegen —, deshalb bewegt `+forward` nichts mehr. Die Fixture probiert
  jetzt die vier Laufrichtungen (`move_with_room`) und behält das strenge Orakel
  je Richtung (`forward>0` bzw. `back<0`, fortgeschrittene Kommandouhr und mehr
  als fünf Einheiten); nur ein Peer, der in keiner der vier Richtungen läuft,
  scheitert, mit der Liste der blockierten Tasten. Derselbe m12-Lauf zeigt auch
  den `52dd2bc`-Modul-Port vor jeder Sitzung:
  `modulo de juego cargado en 20000000` und
  `checkpoint: carga tambien a los remotos guardados` um 05:15:57, Minuten vor
  dem Verbinden des Hosts.
- **M12 campaign sample coverage / M12 Kampagnen-Stichproben:** `run/qa-bastogne1-m13-wall1`
  PASSes four-player bastogne1 with the widened fixture: 14 native-tree
  adoptions per joiner, 3 own trees each, 19 host bodies, initial movement
  166.6/166.7/130.4 and post-reload movement 156.6/187.8/124.0 through `+back`,
  0 `failed allocation`, 0 `ERROR:` line, no `host silent` event and a clean
  shutdown. Evidence in `run/qa-bastogne1-m13-wall1/evidence/`; runtime copies
  deleted. The per-chapter sample program is US `dawnville` (done), desert
  `afrika2` (done), British `arnhem`/`pegasusnight`, Soviet `pavlov`/`redsquare`,
  snow/urban `bastogne1` (done) and vehicles `bizerte` (see below), each with
  the four-role fixture; `carride` and `tankdrivecountry` stay documented
  on-rails exceptions; CoD1, UO and SP Improved get one smoke each. The
  coverage status is recorded per map, not as a campaign playthrough claim.
  `run/qa-bizerte-m14-sample1` is the first documented content exception:
  bizerte loads only `character_german_dakA/C/E/F` (273 exported models, no
  allied character model; its GSC has the `character\...::precache()` lines
  commented out), so `HostCreateBody` reports `cuerpo 0: el nivel no cargo
  modelos de soldado aliado` and no coop body can exist on either side.
  Movement (156.2/164.9/244.6), kits, ammo and command clocks all pass; only
  the body gate fails, and it fails because the level has no model to build a
  body from, not because of a coop defect. Per the agreed policy (per-map rules
  instead of silently relaxed gates) bizerte stays a named limitation and
  `afrika2`, which precaches `character\airborne1f_garand` and
  `character\airborne1w_garand`, is the desert sample instead.
  / `run/qa-bastogne1-m13-wall1` besteht Bastogne1 mit vier Spielern und der
  erweiterten Fixture: 14 native Baum-Übernahmen je Joiner, je 3 Eigenbäume,
  19 Host-Körper, Anfangsbewegung 166,6/166,7/130,4 und Bewegung nach dem Reload
  156,6/187,8/124,0 über `+back`, 0 `failed allocation`, 0 `ERROR:`-Zeile, kein
  `host silent`, sauberer Shutdown. Evidenz in
  `run/qa-bastogne1-m13-wall1/evidence/`; Laufzeitkopien gelöscht. Das
  Stichprobenprogramm je Kapitel ist US `dawnville` (erledigt), Wüste
  `afrika2` (erledigt), Britisch `arnhem`/`pegasusnight`, Sowjet
  `pavlov`/`redsquare`, Schnee/Stadt `bastogne1` (erledigt) und Fahrzeuge
  `bizerte` (siehe unten), jeweils mit der Vier-Rollen-Fixture; `carride` und
  `tankdrivecountry` bleiben dokumentierte On-Rails-Ausnahmen; CoD1, UO und SP
  Improved bekommen je einen Smoke. Der Abdeckungsstand wird pro Karte
  festgehalten, nicht als behaupteter Kampagnendurchlauf. `run/qa-bizerte-m14-sample1` ist die erste
  dokumentierte Inhaltsausnahme: Bizerte lädt nur
  `character_german_dakA/C/E/F` (273 exportierte Modelle, kein alliiertes
  Spielermodell; die `character\...::precache()`-Zeilen im GSC sind
  auskommentiert), deshalb meldet `HostCreateBody`
  `cuerpo 0: el nivel no cargo modelos de soldado aliado`, und auf keiner Seite
  kann ein Coop-Körper entstehen. Bewegung (156,2/164,9/244,6), Kits, Munition
  und Kommandouhren bestehen; nur das Körper-Gate scheitert, und zwar weil dem
  Level das Modell fehlt, nicht wegen eines Coop-Fehlers. Nach der vereinbarten
  Regel (Pro-Karte-Regeln statt still aufgeweichter Gates) bleibt Bizerte eine
  benannte Einschränkung, und `afrika2`, das
  `character\airborne1f_garand` und `character\airborne1w_garand` vorlädt, ist
  stattdessen die Wüstenstichprobe.
- **M14 desert sample, body families and script watchdog / M14 Wüstenstichprobe, Körperfamilien und Script-Watchdog:**
  `run/qa-afrika2-m14-yield1` PASSes four-player afrika2: 25 native-tree
  adoptions per joiner, 19 host bodies, initial movement 196.1/164.2/207.5 and
  post-reload movement 210.0/182.9/172.8, 0 `failed allocation`, 0 `ERROR:`
  line, 0 watchdog message, no `host silent`, clean shutdown. Two real defects
  were found on the way and fixed:
  (1) `HostCreateBody` only knew `character_airborne`, `character_british` and
  `character_soviet`, but afrika2 supplies its GIs as
  `character_3rd_clean/dirty/straps` (3rd Infantry). The list now also covers
  `character_3rd*` and `character_29th*`, and the US helmet attaches to those
  families; the bodies in the pass are `character_3rd_dirty` with the 3rd
  Infantry heads and helmets.
  (2) The authored `maps/_UF_mod.gsc` weapon pass
  (`for (i=0;i<axis.size;i++)`, line 7243) resolves the nation/year weapon table
  for every not-yet-reset axis actor in one slice and then waits 0.5 s. Under
  four native clients on one machine that single slice exceeded the engine's
  cycle-based script watchdog, which killed the thread
  (`run/qa-afrika2-m14-sample2`: `script runtime error: potential infinite loop
  in script - killing thread`), leaving the remaining actors without their
  weapon. The overlay patch now yields (`wait 0`) every eight actors; the pass
  still visits every actor exactly once and in the same order, it only spreads
  the work over a few frames. Foy already logged the non-fatal *warning* variant
  of the same watchdog in its one-pass `Precache_Characters`, so the fix is not
  afrika2-specific.
  / `run/qa-afrika2-m14-yield1` besteht Afrika2 mit vier Spielern: 25 native
  Baum-Übernahmen je Joiner, 19 Host-Körper, Anfangsbewegung 196,1/164,2/207,5
  und Bewegung nach dem Reload 210,0/182,9/172,8, 0 `failed allocation`,
  0 `ERROR:`-Zeile, 0 Watchdog-Meldung, kein `host silent`, sauberer Shutdown.
  Zwei echte Fehler wurden dabei gefunden und behoben:
  (1) `HostCreateBody` kannte nur `character_airborne`, `character_british` und
  `character_soviet`, aber Afrika2 liefert seine GIs als
  `character_3rd_clean/dirty/straps` (3rd Infantry). Die Liste deckt jetzt auch
  `character_3rd*` und `character_29th*` ab, und der US-Helm hängt an diesen
  Familien; die Körper im Lauf sind `character_3rd_dirty` mit den Köpfen und
  Helmen der 3rd Infantry.
  (2) Der Waffendurchlauf in `maps/_UF_mod.gsc`
  (`for (i=0;i<axis.size;i++)`, Zeile 7243) löst für jeden noch nicht
  zurückgesetzten Achsen-Soldaten die Nation-/Jahres-Waffentabelle auf und
  wartet danach 0,5 s. Mit vier nativen Clients auf einer Maschine überschritt
  dieser eine Durchlauf das zyklusbasierte Script-Watchdog der Engine, das den
  Thread killte (`run/qa-afrika2-m14-sample2`:
  `script runtime error: potential infinite loop in script - killing thread`),
  sodass die restlichen Soldaten ihre Waffe nicht erhielten. Der
  Overlay-Patch setzt jetzt alle acht Soldaten ein `wait 0`; der Durchlauf
  besucht weiterhin jeden Soldaten genau einmal und in derselben Reihenfolge,
  er verteilt die Arbeit nur über einige Frames. Foy protokollierte bereits die
  nicht tödliche *Warnung* desselben Watchdogs im einmaligen
  `Precache_Characters`, der Fix ist also nicht Afrika2-spezifisch.
- **M15 US sample, host death during the join window / M15 US-Stichprobe, Host-Tod im Join-Fenster:**
  `run/qa-dawnville-m14-god1` PASSes four-player dawnville: 12 native-tree
  adoptions per joiner, 6 own trees each, 19 host bodies
  (`character_airborne`, `character_airborne_101`, `character_airborneslvup`),
  initial movement 177.9/172.6/183.0 and post-reload movement
  156.1/180.1/157.9, 0 `failed allocation`, 0 `ERROR:` line, 0 watchdog
  message, no `host silent` event and a clean shutdown. The first attempt
  `run/qa-dawnville-m14-sample1` failed before any peer connected: the host
  stood at the mission's `info_player_start` `(924, -17018, 64)` while the
  nearest axis actors were 519-1100 units away and the allied squad 84 units.
  After 41.4 s of idling the host was dead (health -52, `pm_type 4`); the
  engine's death screen set `cl_paused 1`, `ui_coop_paused 1` and
  `g_reloading 1`, `serverMsgSeq` froze at 760, and the three joiners stayed at
  `serverMsgSeq=1` until the timeout. That is an exposed mission opening, not a
  regression of the body or watchdog fixes, and the fixture now handles it as a
  named rule instead of relaxing a gate: `--host-god` sends the mod's own
  `coopgod 0 1` directly after `coopqastart`, `qa_campaign_sample.sh` uses it
  for every sample, and `result.json`/`uf-fresh-roles-proof.json` record
  `host_god_mode` with the scope "QA liveness pin, no damage or death claim".
  Kits, ammo, bodies, movement and the checkpoint reload keep their original
  gates.
  **Resolved in M20:** a host that died while peers were still loading left the
  listen server paused on the death screen, so those peers could not finish
  joining. The 0.6.0 decision protects the join window instead of reopening the
  pause; see M20.
  / `run/qa-dawnville-m14-god1` besteht Dawnville mit vier Spielern: 12 native
  Baum-Übernahmen je Joiner, je 6 Eigenbäume, 19 Host-Körper
  (`character_airborne`, `character_airborne_101`, `character_airborneslvup`),
  Anfangsbewegung 177,9/172,6/183,0 und Bewegung nach dem Reload
  156,1/180,1/157,9, 0 `failed allocation`, 0 `ERROR:`-Zeile, 0
  Watchdog-Meldung, kein `host silent`, sauberer Shutdown. Der erste Versuch
  `run/qa-dawnville-m14-sample1` scheiterte, bevor ein Peer verbunden war: Der
  Host stand am `info_player_start` der Mission `(924, -17018, 64)`, die
  nächsten Achsen-Soldaten 519-1100 Einheiten entfernt, das eigene Squad
  84 Einheiten. Nach 41,4 s Leerlauf war der Host tot (Health -52, `pm_type 4`);
  der Deathscreen der Engine setzte `cl_paused 1`, `ui_coop_paused 1` und
  `g_reloading 1`, `serverMsgSeq` fror bei 760 ein, und die drei Joiner
  blieben bei `serverMsgSeq=1` bis zum Timeout. Das ist eine exponierte
  Missionseröffnung, keine Regression der Körper- oder Watchdog-Fixes, und die
  Fixture behandelt sie jetzt als benannte Regel statt ein Gate aufzuweichen:
  `--host-god` schickt direkt nach `coopqastart` das mod-eigene `coopgod 0 1`,
  `qa_campaign_sample.sh` nutzt das für jede Stichprobe, und
  `result.json`/`uf-fresh-roles-proof.json` halten `host_god_mode` mit dem
  Geltungsbereich „QA-Liveness-Klemme, keine Damage-/Death-Aussage" fest.
  Kits, Munition, Körper, Bewegung und der Checkpoint-Reload behalten ihre
  ursprünglichen Gates.
  **In M20 gelöst:** Starb der Host, während Peers noch luden, blieb der
  Listen-Server auf dem Deathscreen pausiert und diese Peers konnten den
  Beitritt nicht abschließen. Die 0.6.0-Entscheidung schützt das Join-Fenster,
  statt die Pause wieder zu öffnen; siehe M20.
- **M16 Russian sample and the sparse Axis weapon table / M16 Russland-Stichprobe und die lückenhafte Achsen-Waffentabelle:**
  `run/qa-pavlov-m15-sample3` PASSes four-player pavlov: four independent kits
  of the `american` family, 10 native-tree adoptions per joiner, host bodies in
  the Soviet winter families (`character_soviet_overcwinter`,
  `character_soviet_coatwinter`, `character_pavlov`), initial movement
  211.3/199.8/174.7 and post-reload movement 56.5/48.5/60.0, 0 failed
  allocation, 0 `ERROR:` line, 0 watchdog message, no `host silent` event and a
  clean shutdown. `run/qa-pavlov-m15-sample1` exposed a stock United Fronts
  defect: `Axis_Swap` builds `rifle/smg/lmg/sniper/pistol/grenade` per nation and
  year, and for `ger_heer`/1942 the sniper table sets only index 0 while a
  pavlov sniper spawner later sets index 2. The array is sparse,
  `sniper.size` also covers the undefined index 1, and `precacheItem` aborted
  the thread with "cannot cast undefined to string" (original `_UF_mod.gsc`
  line ~7168), skipping the remaining precache and the map's weapon assignment.
  The overlay transform `uf_axis_swap_precache_guards` now wraps each of the six
  precache loops in an `isdefined` check, so the authored sparse layout stays
  intact and every defined weapon is still precached. The second attempt
  `run/qa-pavlov-m15-sample2` completed every scenario gate but still failed the
  final console gate, which was right: the two remaining lines are stock content
  warnings, not coop defects. Both are now a named per-map allowlist matched by
  exact console text in `qa_coop.process_log_errors` and recorded in the proof;
  every other `ERROR:` line and every script runtime error stays fatal.
  / `run/qa-pavlov-m15-sample3` besteht Pavlov mit vier Spielern: vier
  unabhängige Kits der Familie `american`, 10 native Baum-Übernahmen je Joiner,
  Host-Körper in den sowjetischen Winterfamilien (`character_soviet_overcwinter`,
  `character_soviet_coatwinter`, `character_pavlov`), Anfangsbewegung
  211,3/199,8/174,7 und Bewegung nach dem Reload 56,5/48,5/60,0, 0
  fehlgeschlagene Allokation, 0 `ERROR:`-Zeile, 0 Watchdog-Meldung, kein
  `host silent`, sauberer Shutdown. `run/qa-pavlov-m15-sample1` legte einen
  Stock-Fehler von United Fronts offen: `Axis_Swap` füllt
  `rifle/smg/lmg/sniper/pistol/grenade` je Nation und Jahr, und für
  `ger_heer`/1942 setzt die Sniper-Tabelle nur Index 0, während ein
  Pavlov-Spawner später Index 2 setzt. Das Array ist damit lückenhaft,
  `sniper.size` umfasst auch den undefinierten Index 1, und `precacheItem`
  brach den Thread mit „cannot cast undefined to string" ab (Original
  `_UF_mod.gsc` Zeile ~7168), sodass der Rest der Precache-Schleife und die
  Waffenzuweisung der Karte ausfielen. Der Overlay-Transform
  `uf_axis_swap_precache_guards` setzt jetzt um jede der sechs
  Precache-Schleifen eine `isdefined`-Prüfung; das gewollt lückenhafte Layout
  bleibt erhalten, jede definierte Waffe wird weiter vorgeladen. Der zweite
  Versuch `run/qa-pavlov-m15-sample2` erfüllte alle Szenario-Gates, scheiterte
  aber zu Recht an der abschließenden Konsolenprüfung: Die zwei übrigen Zeilen
  sind Stock-Inhaltswarnungen, keine Coop-Fehler. Beide sind jetzt eine
  benannte Pro-Map-Ausnahmeliste mit exaktem Konsolentext in
  `qa_coop.process_log_errors`, protokolliert im Proof; jede andere
  `ERROR:`-Zeile und jeder Script-Runtime-Fehler bleibt fatal.
- **M17 British sample, authored model prefix and a missing crate / M17 Britische Stichprobe, Autoren-Präfix und fehlende Kiste:**
  `run/qa-arnhem-m16-sample3` PASSes four-player arnhem: 24 native-tree
  adoptions per joiner, the mission's own British bodies
  (`character_british_airborneB`, `character_british_Commando_air`), initial
  movement 159.4/175.0/148.9 and post-reload movement 178.6/149.6/206.6, 0
  failed allocation, 0 watchdog message, no `host silent` event and a clean
  shutdown. The first attempt `run/qa-arnhem-m16-sample1` never exported: the
  host spun on `Resource bootstrap: unsupported renderer class/name
  Xmodel/chair_office_d` and the joiners stayed at `serverMsgSeq=0`. Cause is
  arnhem's own BSP: exactly one `misc_model` entity carries the authored name
  `Xmodel/chair_office_d` (capital X; package-wide scan of all United Fronts
  BSPs finds this single reference). The engine registry is case-insensitive and
  loads it, but the renderer cache reports the authored spelling and the
  bootstrap compared the prefix exactly. `BootCanonicalModel()` in
  `src/resource_bootstrap.inc` and the same normalization in `QASafeModel()`
  now rewrite only the `xmodel/` prefix to the spelling the pak member and the
  peers use; `qa_preload::ValidName` stays strict. The second attempt
  `run/qa-arnhem-m16-sample2` passed the bootstrap but stopped at a stock
  content defect: arnhem (and wolfheze) place
  `xmodel/ammo_panzerfaust_box0`, while retail ships only
  `ammo_panzerfaust_box1/2/3`, so every client logs
  `ERROR: Cannot precache 'xmodel/ammo_panzerfaust_box0'` three times and the
  decorative crate is skipped. That line is now a named per-map content warning
  for `arnhem` and `wolfheze`, matched by exact text and recorded in the proof;
  no asset is invented and no gate is relaxed. The QA kit set stays the
  fixture's fixed American catalog, so the run proves kit transport, ownership
  and owner fire on a British mission, not a faction-correct loadout; the
  bodies under test are the map's own British models. Evidence:
  `run/qa-arnhem-m16-sample1`, `run/qa-arnhem-m16-sample2`,
  `run/qa-arnhem-m16-sample3`.
  / `run/qa-arnhem-m16-sample3` besteht Arnhem mit vier Spielern: 24 native
  Baum-Übernahmen je Joiner, die britischen Körper der Mission selbst
  (`character_british_airborneB`, `character_british_Commando_air`),
  Anfangsbewegung 159,4/175,0/148,9 und Bewegung nach dem Reload
  178,6/149,6/206,6, 0 fehlgeschlagene Allokation, 0 Watchdog-Meldung, kein
  `host silent`, sauberer Shutdown. Der erste Versuch
  `run/qa-arnhem-m16-sample1` exportierte nie: Der Host drehte in
  `Resource bootstrap: unsupported renderer class/name Xmodel/chair_office_d`,
  die Joiner blieben bei `serverMsgSeq=0`. Ursache ist das BSP von Arnhem
  selbst: Genau eine `misc_model`-Entity trägt den Autorennamen
  `Xmodel/chair_office_d` (großes X; ein Scan aller United Fronts-BSPs findet
  genau diese eine Referenz). Die Engine-Registry ist fallunabhängig und lädt
  sie, der Renderer-Cache meldet aber die Autorenschreibweise, und der Bootstrap
  verglich das Präfix exakt. `BootCanonicalModel()` in
  `src/resource_bootstrap.inc` und dieselbe Normalisierung in `QASafeModel()`
  schreiben jetzt nur das Präfix `xmodel/` auf die Schreibweise um, die
  Paketmitglied und Peers nutzen; `qa_preload::ValidName` bleibt streng. Der
  zweite Versuch `run/qa-arnhem-m16-sample2` kam über den Bootstrap, scheiterte
  aber an einem Stock-Inhaltsfehler: Arnhem (und Wolfheze) platzieren
  `xmodel/ammo_panzerfaust_box0`, Retail liefert nur
  `ammo_panzerfaust_box1/2/3`, deshalb loggt jeder Client dreimal
  `ERROR: Cannot precache 'xmodel/ammo_panzerfaust_box0'` und die dekorative
  Kiste entfällt. Diese Zeile ist jetzt eine benannte Pro-Map-Inhaltswarnung für
  `arnhem` und `wolfheze`, exakt im Text verglichen und im Proof protokolliert;
  es wird kein Asset erfunden und kein Gate aufgeweicht. Das QA-Kit bleibt der
  feste amerikanische Katalog der Fixture, der Lauf belegt also Kit-Transport,
  Eigentum und Eigentümer-Schuss auf einer britischen Mission, keine
  fraktionsrichtige Ausrüstung; die geprüften Körper sind die britischen
  Modelle der Karte. Evidenz: `run/qa-arnhem-m16-sample1`,
  `run/qa-arnhem-m16-sample2`, `run/qa-arnhem-m16-sample3`.
- **M18 Second British sample and the scripted host crash state / M18 Zweite
  britische Stichprobe und der gescriptete Host-Crashzustand:**
  `run/qa-pegasusnight-m17-sample4` PASSes four-player pegasusnight with the
  QA kit, reassert and both visible-selection phases. The mission's own intro
  owns the host body: `blackout()` calls `level.player freezeControls(true)`
  and, right after `glider ride finished`, `level.player shellshock("groggy",
  20)`; 16.1 s later `intro_fadein()` releases the controls and re-gives the
  loadout it captured at map start, so the spawn kit disappears again
  (`run/qa-pegasusnight-m17-sample1`). On a listen server `level.player` is the
  host body, so only slot 0 is affected. The fixture now detects that native
  swap, re-commits the same plan once through `coop_qa_kit_reassert_0` and
  checks the `identity|world|epoch` receipt (`sample2` proved the reassert and
  exposed my wrong receipt comparison), and it repeats only the host `+attack`
  burst inside a bounded 40 s window (`SCRIPTED_HOST_FIRE_RELEASE`) because the
  host recorded `shellshock{index=1,time=78050,duration=20000}` and
  `pm_flags=0x03000002` until about 108 s while the peers were at `pm_flags=0`
  and fired immediately (`sample3`: reassert and selection passed, host clip
  stayed 30). At about 108 s the host dropped to `pm_flags=0x2` and consumed
  30→25; the four-owner gate itself is unchanged. Real movement is
  63.1/117.4/64.9 initially and 66.6/116.4/109.4 after the checkpoint reload,
  clips 30/5/20/8→25/4/15/7, and both selection phases captured all four
  owners. The bits above `0x2` are not named, only the raw values are recorded;
  the map script stays unmodified, the QA kit stays the fixed American catalog
  and no faction-correct loadout is claimed. Evidence:
  `run/qa-pegasusnight-m17-sample1` … `-sample4`.
  / `run/qa-pegasusnight-m17-sample4` besteht Pegasusnight mit vier Spielern,
  QA-Kit, Reassert und beiden Sichtwahl-Phasen. Das Intro der Mission gehört
  dem Host-Körper: `blackout()` ruft `level.player freezeControls(true)` und
  direkt nach `glider ride finished` `level.player shellshock("groggy", 20)`
  auf; 16,1 s später löst `intro_fadein()` die Kontrolle und gibt die beim
  Kartenstart festgehaltene Ausrüstung erneut aus, weshalb das Spawn-Kit wieder
  verschwindet (`run/qa-pegasusnight-m17-sample1`). Im Listen-Server ist
  `level.player` der Host-Körper, also ist nur Slot 0 betroffen. Die Fixture
  erkennt diesen nativen Tausch jetzt, setzt denselben Plan einmal über
  `coop_qa_kit_reassert_0` erneut durch und prüft die Quittung
  `identity|world|epoch` (`sample2` belegte den Reassert und deckte meinen
  falschen Quittungsvergleich auf); außerdem wiederholt sie nur den
  Host-`+attack`-Burst in einem begrenzten 40-s-Fenster
  (`SCRIPTED_HOST_FIRE_RELEASE`), weil der Host bis etwa 108 s
  `shellshock{index=1,time=78050,duration=20000}` und `pm_flags=0x03000002`
  zeigte, während die Peers bei `pm_flags=0` sofort feuerten (`sample3`:
  Reassert und Auswahl bestanden, Host-Clip blieb 30). Bei etwa 108 s fiel der
  Host auf `pm_flags=0x2` und verbrauchte 30→25; das
  Vier-Eigentümer-Gate selbst bleibt unverändert. Die echte Bewegung ist
  anfangs 63,1/117,4/64,9 und nach dem Checkpoint-Reload 66,6/116,4/109,4, die
  Magazine 30/5/20/8→25/4/15/7, und beide Auswahlphasen fingen alle vier
  Eigentümer ein. Die Bits oberhalb von `0x2` werden nicht benannt, nur die
  Rohwerte protokolliert; das Kartenskript bleibt unverändert, das QA-Kit
  bleibt der feste amerikanische Katalog, und eine fraktionsrichtige
  Ausrüstung wird nicht behauptet. Evidenz:
  `run/qa-pegasusnight-m17-sample1` … `-sample4`.
- **M19 Variant smokes for CoD1, UO and SP Improved / M19 Varianten-Smokes für
  CoD1, UO und SP Improved:** `run/qa-cod1-smoke1`, `run/qa-uo-smoke3` and
  `run/qa-sp-improved-smoke1` PASS four-client connection, advancing
  user-command clocks, distinct owner-input movement
  (179.0/192.6/151.2, 195.7/165.9/180.1 and 192.9/173.8/187.5 units),
  unallocated-packet rejection and clean shutdown on `training` with the
  current `build/` runtime. The coverage label stays "connection/liveness/
  movement smoke only; no campaign completion claim". Two UO attempts remain
  as evidence: `sicily1` is an on-rails opening (`docks_boat_arrival()` links
  the player and the squad to the fishing boat; all three remotes reported the
  same scripted 123.2 units, `run/qa-uo-smoke2`), and `foy` prints two cosmetic
  stock precache lines (`xmodel/c_us_helmet_moody_winter`,
  `xmodel/weapon_garand`) although the four-player connection and movement
  gate passed (`run/qa-uo-smoke1`); the two exact lines are now a named per-map
  content rule.
  / `run/qa-cod1-smoke1`, `run/qa-uo-smoke3` und
  `run/qa-sp-improved-smoke1` bestehen mit vier Clients Verbindung,
  fortlaufende User-Command-Uhren, unterschiedliche
  Eigentümer-Eingabebewegung (179,0/192,6/151,2, 195,7/165,9/180,1 und
  192,9/173,8/187,5 Einheiten), die Ablehnung nicht zugeteilter Pakete und
  sauberen Shutdown auf `training` mit der aktuellen `build/`-Laufzeit. Das
  Coverage-Label bleibt "connection/liveness/movement smoke only; no campaign
  completion claim". Zwei UO-Versuche bleiben als Evidenz: `sicily1` ist ein
  On-Rails-Auftakt (`docks_boat_arrival()` bindet Spieler und Squad an das
  Fischerboot; alle drei Remotes meldeten dieselben gescripteten 123,2
  Einheiten, `run/qa-uo-smoke2`), und `foy` loggt zwei kosmetische
  Stock-Precache-Zeilen (`xmodel/c_us_helmet_moody_winter`,
  `xmodel/weapon_garand`), obwohl das Vier-Spieler-Verbindungs- und
  Bewegungsgate bestand (`run/qa-uo-smoke1`); die zwei exakten Zeilen sind
  jetzt eine benannte Pro-Map-Inhaltsregel.
- **M20 Join-window guard for a lethal host hit / M20 Join-Fenster-Schutz gegen
  tödliche Host-Treffer:** while a peer is inside the resource bootstrap and no
  remote is active, a lethal hit on the host is measured with the existing
  inflated-health technique and clamped to 1 instead of opening the
  single-player death screen, which sets `cl_paused 1` and stops `SV_Frame`
  (`run/qa-dawnville-m14-sample1`: health -52, `pm_type 4`, server clock frozen
  at 41408 while three peers waited). The window is state, not a timer: an
  active and fresh (120 s) bootstrap peer. A reserved seat deliberately does not
  count, because reservations survive a temporary disconnect and would make the
  host immortal in a solo session with saved seats. Outside the window nothing
  changes: with an active remote the coop downed/revive path applies, and when
  everyone is down the host still dies for the checkpoint reload.
  `run/qa-join-guard4` sends `coopkill 0 100000` while bootstrap serial=1/2 are
  exporting: the host stays at health 1 with `pm_type 0`, no `cl_paused 1` after
  the mission start, all three peers join, move 178.6/164.0/192.0 units and shut
  down cleanly. `tests/test_join_guard.cpp` pins the truth table, the 120 s
  boundary including the 32-bit wrap, and the clamp.
  / Während ein Peer im Resource-Bootstrap steckt und kein Remote aktiv ist,
  wird ein tödlicher Host-Treffer mit der vorhandenen
  Inflated-Health-Technik gemessen und auf 1 geklemmt, statt den
  Singleplayer-Deathscreen zu öffnen, der `cl_paused 1` setzt und `SV_Frame`
  anhält (`run/qa-dawnville-m14-sample1`: Leben -52, `pm_type 4`, Server-Uhr
  eingefroren bei 41408, drei wartende Peers). Das Fenster ist Zustand, kein
  Timer: ein aktiver und frischer (120 s) Bootstrap-Peer. Ein reservierter Sitz
  zählt bewusst nicht, weil Reservierungen einen temporären Disconnect
  überleben und der Host in einer Solopartie mit gespeicherten Sitzen dauerhaft
  unverwundbar wäre. Außerhalb des Fensters ändert sich nichts: Mit aktivem
  Remote gilt der Coop-Pfad für caído/levantar, und wenn alle liegen, stirbt der
  Host weiterhin für den Checkpoint-Reload. `run/qa-join-guard4` schickt
  `coopkill 0 100000`, während Bootstrap serial=1/2 exportieren: Der Host bleibt
  bei Leben 1 mit `pm_type 0`, kein `cl_paused 1` nach dem Missionsstart, alle
  drei Peers treten bei, bewegen sich 178,6/164,0/192,0 Einheiten und fahren
  sauber herunter. `tests/test_join_guard.cpp` fixiert die Wahrheitstabelle, die
  120-s-Grenze inklusive 32-Bit-Wrap und die Klemmung.
- **M21 Host-only level triggers, join placement and the frozen local VM /
  M21 Level-Trigger nur vom Host, Join-Platzierung und der eingefrorene lokale
  VM:** the three evidenced `c1da93f` fragments are ported, not the 451-line
  commit. (1) `G_Trigger` (gamex86 RVA `0x43810` / UO `0x47450`) and the
  ClientThink trigger pass (call at `0x1285c` -> `0x11c10` / UO `0x14330` ->
  `0x136d0`) only run for the host. In coop the remotes are native game
  players, so their walk used to fire level triggers while the level scripts
  act on `level.player` (= the host): the bastogne1 front zone dropped its
  mortars on the host wherever it stood, and advance triggers completed without
  the host. (2) A peer that joins mid-mission is moved to the host spot before
  its first frame when it is farther than `CATCHUP_DIST`, and every join opens
  a 3 s damage grace, because the level already fired at `ClientBegin`.
  (3) The joiner's frozen local game no longer runs `vmMain` 10/11 (the cgame's
  free-CPU frames that kept local scripts and vehicles alive), and on
  `G_ShutdownGame` (`vmMain` 1) the local entity states that `M_ENTS`
  overwrote are restored before the map closes. In QA the deferred-model hook
  owns `VM_Call`, so `_Hook_QAPreVM` now chains `_FrozenVmCall`; production
  installs `Hook_VmCall` directly. Prologues were checked against the retail
  binaries (`gamex86.dll` `6A 01 FF 15 … 83 C4 04 85 C0`, the `E8` call at
  `0x1285c`, `uo_gamex86.dll`/`CoDUOSP.exe` equivalents, and
  `8B 4C 24 34 8B 54 24 30` for `VM_Call`). The detour reads `esi` as the
  activator, as upstream does; the retail touch handler copies `other` into
  `esi` before it calls `G_Trigger` (`0x43a40`: `mov esi,[esp+0xc]`), so the
  filter really sees the player entity and not the trigger.
  `run/qa-c1da93f-smoke2` passes a
  four-player CoD1 smoke with the hooks installed: the host logs both trigger
  hooks, all three joiners log the local-state restore, the remotes move
  164.0/179.3/215.7 units and shut down cleanly; `run/qa-c1da93f-smoke1` is the
  superseded run before the QA `VM_Call` chain. The UO and SP Improved variants
  were rerun on the same build: `run/qa-c1da93f-uo1` (PASS, 189.9/193.4/168.8,
  both UO trigger hooks installed, all three local-state restores) and
  `run/qa-c1da93f-sp1` (PASS, 159.8/175.7/185.2), so the UO addresses and the
  overlay coexist with the new hooks. `tests/test_trigger_filter.cpp`,
  `tests/test_join_placement.cpp` and `tests/test_frozen_vm.cpp` pin the
  decisions. Not ported on purpose: the ghost-reclaim part (we drop saved
  ghosts immediately, M9 divergence) and the AI path-node owner hook (no
  evidence in our runs yet). Coverage note: the standard smoke joins everyone
  at mission start, so the mid-mission placement is unit-tested, not triggered
  by this run; the trigger block path (a remote walking into a level trigger)
  was not hit in these short sessions, while the host's pass does run through
  the trampoline every frame. The ClientThink touch pass is also the native
  item-touch path, so remotes no longer pick items up by walking over them
  (consistent with the host-authoritative loadout); `+use`/`trigger_use` for a
  remote is likewise not exercised yet.
  / Die drei belegten `c1da93f`-Fragmente sind portiert, nicht der 451-Zeilen-
  Commit. (1) `G_Trigger` (gamex86-RVA `0x43810` / UO `0x47450`) und der
  Trigger-Durchlauf in ClientThink (Aufruf bei `0x1285c` -> `0x11c10` / UO
  `0x14330` -> `0x136d0`) laufen nur noch für den Host. Im Coop sind die
  Remotes native Spieler des Spiels, deshalb löste ihr Laufen Level-Trigger aus,
  während die Level-Skripte auf `level.player` (= Host) wirken: Die Frontzone
  von bastogne1 ließ die Mörser auf den Host fallen, wo er auch stand, und
  Fortschritts-Trigger erfüllten sich ohne ihn. (2) Ein Peer, der mitten in der
  Mission beitritt, wird vor seinem ersten Frame an die Host-Position gesetzt,
  wenn er weiter als `CATCHUP_DIST` entfernt ist; jeder Beitritt öffnet 3 s
  Schadensgnade, weil das Level schon bei `ClientBegin` geschossen hat.
  (3) Das eingefrorene lokale Spiel des Joiners führt `vmMain` 10/11 nicht mehr
  aus (die Freizeit-Frames des cgame, die lokale Skripte und Fahrzeuge am Leben
  hielten), und bei `G_ShutdownGame` (`vmMain` 1) werden die lokalen
  Entity-Zustände, die `M_ENTS` überschrieben hat, vor dem Schließen der Karte
  zurückgesetzt. In QA besitzt der Deferred-Model-Hook `VM_Call`, deshalb
  verkettet `_Hook_QAPreVM` jetzt `_FrozenVmCall`; produktiv installiert
  `Hook_VmCall` direkt. Die Prologe wurden gegen die Retail-Binaries geprüft
  (`gamex86.dll` `6A 01 FF 15 … 83 C4 04 85 C0`, der `E8`-Aufruf bei
  `0x1285c`, die UO-Entsprechungen und `8B 4C 24 34 8B 54 24 30` für
  `VM_Call`). Der Detour liest `esi` als Aktivierer, wie upstream; der
  Retail-Touch-Handler kopiert `other` vor dem Aufruf von `G_Trigger` nach
  `esi` (`0x43a40`: `mov esi,[esp+0xc]`), der Filter sieht also wirklich die
  Spieler-Entität und nicht den Trigger.
  `run/qa-c1da93f-smoke2` besteht einen Vier-Spieler-CoD1-Smoke mit
  installierten Hooks: Der Host loggt beide Trigger-Hooks, alle drei Joiner
  loggen das Zurücksetzen der lokalen Zustände, die Remotes bewegen sich
  164,0/179,3/215,7 Einheiten und fahren sauber herunter;
  `run/qa-c1da93f-smoke1` ist der ersetzte Lauf vor der QA-`VM_Call`-Kette.
  Die UO- und SP-Improved-Varianten wurden auf demselben Build erneut
  gefahren: `run/qa-c1da93f-uo1` (PASS, 189,9/193,4/168,8, beide UO-Trigger-
  Hooks installiert, alle drei Zustands-Resets) und `run/qa-c1da93f-sp1`
  (PASS, 159,8/175,7/185,2), die UO-Adressen und das Overlay vertragen sich
  also mit den neuen Hooks. `tests/test_trigger_filter.cpp`,
  `tests/test_join_placement.cpp` und `tests/test_frozen_vm.cpp` fixieren die
  Entscheidungen. Bewusst nicht
  portiert: der Ghost-Reclaim-Teil (wir trennen gespeicherte Ghosts sofort,
  M9-Abweichung) und der AI-Pfadknoten-Owner-Hook (noch kein Beleg in unseren
  Läufen). Abdeckungshinweis: Der Standardsmoke lässt alle am Missionsstart
  beitreten, deshalb ist die Mid-Mission-Platzierung unit-getestet, aber von
  diesem Lauf nicht ausgelöst; der Trigger-Blockpfad (ein Remote läuft in einen
  Level-Trigger) wurde in diesen kurzen Sitzungen nicht getroffen, während der
  Durchlauf des Hosts in jedem Frame durch den Trampolin läuft. Der
  ClientThink-Touch-Durchlauf ist zugleich der native Item-Touch-Pfad, deshalb
  sammeln Remotes keine Items mehr durch Darüberlaufen auf (konsistent mit dem
  host-autoritativen Loadout); `+use`/`trigger_use` eines Remotes ist ebenfalls
  noch nicht ausgelöst.
- **U1 upstream comparison TheTiranix/CoDCoop / U1 Upstream-Abgleich:**
  `upstream/master` = `52dd2bc` (fetched read-only), merge base `21eae10`;
  upstream has 8 commits we do not, we have 78 it does not. Verdicts:
  `1435a93` heap own trees — **PORT (highest value)**: identical diagnosis
  (pool exhausted after the Bastogne jeep), it replaces the two
  `g::XAnimCreateTree` call sites in `src/core.cpp` with `calloc`/`free` and
  keeps `FreeTreeInfos` behind an `XAnimLoaded` check; our M4 guard stays in
  front of that call because it is the proven backstop. `3386c4f` crash/error
  logs — **ADOPT** (`src/crashlog.h` does not exist here; touches `loader.cpp`,
  `cod2.cpp`, installers, isolated from the coop paths). `c1da93f` coop save
  load + host-only triggers — **PORT SELECTIVELY** (`Hook_LoadGame`,
  `SaveLocalStates`, `Hook_Trigger`, `RemoteActivator`, `PlaceJoined`,
  `InJoinGrace`, `MoveRemote` are all absent; we already have our own `HookLoad`
  with the mis-match skip and ghost cleanup, so the 451-line commit does not
  cherry-pick). `fa87f10` leave vehicles at the host + revive protection —
  **PORT SELECTIVELY** (35 lines, independent of adoption). `c827372` host
  weapon in vehicles / late models / body interpolation — **EVALUATE** (its
  late-model part is superseded by `BootPeerModelAllowed` and the plan-scoped
  union media). `1ab6391` smoother joiner animations — **ADOPT** (5 lines,
  frozen joiner frametime). `ab6cd25` joiners load host models —
  **REJECT AS-IS**: it disables `r_errorOnConflicts` globally for the attach,
  which would bypass our plan-scoped model policy; only the strictness knob is
  reusable if a plan-approved model is genuinely missing. `52dd2bc` solo save
  load — **EVALUATE** (our `HostDropGhosts()` has no `wait` parameter and no
  non-coop path yet). Order: `1435a93` → `3386c4f` → `1ab6391` → the
  `fa87f10`/`c1da93f` fragments, each with unit tests plus a four-player run.
  / `upstream/master` = `52dd2bc` (nur lesend geholt), Merge-Basis `21eae10`;
  Upstream hat 8 Commits, die wir nicht haben, wir 78, die es nicht hat.
  Der Abgleich ist ein expliziter Schritt: `tools/upstream_check.sh` holt
  `upstream/master` lesend und listet die fehlenden Commits samt Dateistatistik
  (`--log` zeigt die Betreffzeilen). Es gibt keinen Automatismus und keinen
  Hintergrunddienst dafuer; Orqen hat fuer CoDCoop keinen Adapter und beobachtet
  keinen Upstream, die Entscheidung bleibt beim nativen Harness.
  Bewertung: `1435a93` Heap-Eigenbäume — **PORTIEREN (höchster Nutzen)**:
  gleiche Diagnose (Pool nach dem Bastogne-Jeep erschöpft), ersetzt die beiden
  `g::XAnimCreateTree`-Aufrufstellen in `src/core.cpp` durch `calloc`/`free` und
  legt `FreeTreeInfos` hinter eine `XAnimLoaded`-Prüfung; unser M4-Guard bleibt
  davor, weil er der bewiesene Backstop ist. `3386c4f` Crash-/Fehlerlogs —
  **ÜBERNEHMEN** (`src/crashlog.h` fehlt hier; betrifft `loader.cpp`,
  `cod2.cpp`, Installer, unabhängig von den Coop-Pfaden). `c1da93f`
  Coop-Save-Laden + Trigger nur vom Host — **SELEKTIV PORTIEREN**
  (`Hook_LoadGame`, `SaveLocalStates`, `Hook_Trigger`, `RemoteActivator`,
  `PlaceJoined`, `InJoinGrace`, `MoveRemote` fehlen alle; unser eigener
  `HookLoad` mit Mis-match-Skip und Ghost-Cleanup existiert schon, daher kein
  Cherry-Pick der 451 Zeilen). `fa87f10` Aussteigen am Host +
  Revive-Schutz — **SELEKTIV PORTIEREN** (35 Zeilen, unabhängig von der
  Übernahme). `c827372` Host-Waffe im Fahrzeug / späte Modelle / Körper-
  Interpolation — **PRÜFEN** (der Modell-Teil wird von `BootPeerModelAllowed`
  und den plan-gebundenen Union-Medien abgelöst). `1ab6391` weichere
  Joiner-Animationen — **ÜBERNEHMEN** (5 Zeilen, Frametime des eingefrorenen
  Joiners). `ab6cd25` Joiner laden Host-Modelle — **NICHT SO ÜBERNEHMEN**: es
  schaltet `r_errorOnConflicts` für den Attach global ab und würde unsere
  plan-gebundene Modellpolitik umgehen; nur der Strictness-Schalter ist
  wiederverwendbar, falls ein plan-freigegebenes Modell wirklich fehlt.
  `52dd2bc` Solo-Save-Laden — **PRÜFEN** (unser `HostDropGhosts()` hat keinen
  `wait`-Parameter und keinen Nicht-Coop-Pfad). Reihenfolge: `1435a93` →
  `3386c4f` → `1ab6391` → die Fragmente aus `fa87f10`/`c1da93f`, jeweils mit
  Unit-Tests plus Vier-Spieler-Lauf.
- **U1 update after M9 / U1-Nachtrag nach M9:** landed with `./build.sh` and the
  382-test suite (46 environment skips): `1435a93` joiner own trees **and**
  host body trees on the heap (`CreateOwnTree`/`FreeOwnTree`, `calloc`/`free`;
  `TreeBytes` uses the per-game `TREE_INFO`; host-body ledger records `heap=1`
  and frees heap entries by pointer, script-pool entries still through
  `MT_FreeIndex`); `1ab6391` `sv_animFrametime` from the client clock advance;
  `c827372` body interpolation (`HostAnimateBodies(dt)` only on server frames)
  and the vehicle loadout (`hostArmed` plus `GiveHostLoadout`); `fa87f10` 3 s
  revive grace (`FL_NOTARGET`), per-player damage log and the vehicle exit at
  the host's spot; `52dd2bc` the saved-remote patch applied on the game-module
  load notification (`LdrRegisterDllNotification`) instead of only when hosting,
  plus the solo ghost drop without a coop socket; and part of `3386c4f`
  (`CodeAddress` for every module including UO below `0x10000000`,
  build version from `git describe`, previous session as `*_previous.log`).
  One deliberate divergence from `52dd2bc`: our ghost drop disconnects a saved
  remote player immediately instead of waiting 8 s for it to reclaim the seat,
  because a rejoining peer rebuilds its body from the preserved inventory; the
  module-load patch is in place but loading a coop save while playing alone has
  not been exercised in this environment yet. M21 landed the selective
  `c1da93f` fragments (host-only level triggers, mid-mission placement with the
  3 s join grace, frozen local `vmMain` 10/11 with the local-state restore); the
  save-load and path-node-owner parts stay out (deliberate ghost divergence /
  no evidence). Still open: the full `3386c4f` `crashlog.h` refactor.
  `ab6cd25` stays rejected as-is. The
  next `tools/upstream_check.sh` run decides whether anything newer than
  `52dd2bc` changes these verdicts.
  / Mit `./build.sh` und der 382-Test-Suite (46 Umgebungs-Skips) umgesetzt:
  `1435a93` Joiner-Eigenbäume **und** Host-Körperbäume im Heap
  (`CreateOwnTree`/`FreeOwnTree`, `calloc`/`free`; `TreeBytes` nutzt das
  spielspezifische `TREE_INFO`; das Host-Körper-Ledger speichert `heap=1` und
  gibt Heap-Einträge per Zeiger frei, Script-Pool-Einträge weiter über
  `MT_FreeIndex`); `1ab6391` `sv_animFrametime` aus dem Clientuhr-Fortschritt;
  `c827372` Körper-Interpolation (`HostAnimateBodies(dt)` nur in
  Server-Frames) und Fahrzeug-Loadout (`hostArmed` plus `GiveHostLoadout`);
  `fa87f10` 3-s-Revive-Grace (`FL_NOTARGET`), Schadenslog je Spieler und
  Aussteigen am Host; `52dd2bc` der Remoten-Patch schon beim Lade-Aviso des
  Spielmoduls (`LdrRegisterDllNotification`) statt erst beim Hosten, dazu der
  Solo-Ghost-Drop ohne Coop-Socket; und ein Teil von `3386c4f` (`CodeAddress`
  für jedes Modul, auch UO unter `0x10000000`, Build-Version aus
  `git describe`, voriger Lauf als `*_previous.log`). Eine bewusste Abweichung
  von `52dd2bc`: Unser Ghost-Drop trennt einen gespeicherten Remote-Spieler
  sofort statt 8 s auf seine Rückkehr zu warten, weil ein zurückkehrender Peer
  seinen Körper aus dem erhaltenen Inventar neu aufbaut; der Modul-Patch ist
  gesetzt, das Laden eines Coop-Spielstands im Solo-Betrieb wurde in dieser
  Umgebung aber noch nicht ausgeführt. M21 hat die selektiven
  `c1da93f`-Fragmente umgesetzt (Level-Trigger nur vom Host,
  Mid-Mission-Platzierung mit 3-s-Join-Grace, eingefrorenes lokales `vmMain`
  10/11 mit Zurücksetzen der lokalen Zustände); Save-Load und
  Pfadknoten-Owner bleiben draußen (bewusste Ghost-Abweichung / kein Beleg).
  Offen: der volle `3386c4f`-`crashlog.h`-Umbau. `ab6cd25` bleibt so abgelehnt.
  Der nächste `tools/upstream_check.sh`-Lauf entscheidet, ob etwas nach
  `52dd2bc` diese Bewertung ändert.
- **Latest worker checkpoint / Neuester Worker-Stand:** local source `277fc47`
  fixes actual Windows/Wine atomic-replace sharing failures and physical-link
  rejection. Fresh immutable worker source graph
  `8f7e3a4d000abc755813a3af44dddee9243b23c1a3e27b159c0d2e035c0e5de5`
  at `run/worker9-dev6-win-io/` passes strict embedded-provenance/crypto probes,
  tiny synthetic suite seal/check/prepare, legacy protocol rejection and personal
  file preservation. Linux signed-worker suite:11 passed; Windows/Wine:10 passed,
  one unavailable compiler case skipped. Actual300 challenge/ACK cycles and a
  separate abrupt four-party worker restart preserve the required identity/plan
  semantics. Executable hashes: Linux
  `63619c9fc00950e69af67dbc287f2c95aeb3fbca8126274e0f1b5c68918d8623`,
  Windows `df6030662bcda46acf5f65107aa8265b4cc517f30c84e9d1ad27a395f77e647c`.
  Exact handoff SHA256 `f46541fba4cb1be66ca828fd2149669c1d5f5fa0f4480db4fae8658f3b8d2687`:
  `run/worker9-dev6-win-io/handoff.json`. These are real frozen workers but NOT
  native game owner/kit binding, full suite setup/AppImage or physical Windows.
  Older statements about the missing fresh-worker positive are superseded.
- **Current source regression / Aktuelle Quellregression:** after the Windows
  file-exchange fix and new UF observer fixtures, `/usr/bin/python3 -m unittest
  discover -s tests` discovers361 cases:325 pass,36 environment-dependent native
  cases skip (`run/unit-after-worker-io.log`,68.578s). The ordinary `./build.sh`
  passes (`run/build-after-worker-io.log`), build-path Core
  `f69052402e428b3f004fd9f47e9c05b2c0a4d431a9728414c5c3a56fa7cdb086`.
  This includes the experimental visible-body first-use and QA observer source;
  it does not replace the exact6c726 native-tested installer candidate above.
- **UF four-owner investigation / UF-Vier-Spieler-Untersuchung:** local Core
  checkpoints `2ff61c1` and `17c362b` keep the work QA-only. Actual four-instance
  Brecourt with experimental defer, default255 slots and no borrowed trees
  receives four distinct kits, matching own CG and real independent movement.
  The first06cf body test fails on missing late frozen-SV model mappings;
  archive `run/qa-cod1-four/history/1795319400630017697/`, proof
  `3969fafbba80af65bb35b0e491d2df442b13106e99a2e7cda7a9af79d01deaf9`.
  The232d shadow prototype then exposes an overly strict case comparison:
  all player bodies are rejected on `gear_us_helmet` versus native
  `gear_US_helmet`. That FAIL remains at `1795319617626340645/`, proof
  `aa8b179ba45a5a6df144afae4aa3b149242457c705ba94a3206193db447ac577`.
  A read-only255-slot diagnostic further shows native cache `gear_us_moody`
  at the same helmet CS ID; matching CS names alone do not prove correct media.
  Diagnostic a8bb stopped after the first witnessed WAIT, explicitly NOT PASS,
  archive `1795319859267421478/`. Candidate
  `bb02a762ee0fd4bcfd88fe9e916b27f35fd606c9bc9ec1b137a78ceda0d73422`
  at `run/uf-live-shadow-casefold/` uses native ASCII case identity and verifies/
  repairs the approved same-ID native cache. ASan/UBSan and strict compiler
  tests pass; actual four-player retest is pending. Every tested body component
  must match actual XModel, negative ID, native client CS, frozen SV CS AND
  native model cache. First-person own-body absence is recorded separately;
  it never excuses a missing other-player body. No saved-game, native signed
  equipment binding, special-weapon deployment or campaign acceptance is claimed.
- **Brecourt four-role PASS / Vier-Rollen-Nachweis Brecourt:** exactbb02 above
  passes the strengthened fresh-only four-instance scenario with native255 IDs,
  no borrowed trees and no offline peer media/plan injection. The real initial
  resource-bootstrap v2 path precedes each peer's native attach. Actual arrival
  order is Host0/join1→2/join2→1/join3→3 and all owner checks use those real slots.
  Independent input moves all three remotes; real four-owner firing changes
  clips30/5/20/8→29/4/15/7. Normal primary and pistol selection displays MG/
  bazooka and pistol/binocular assets. Every tested body component matches
  actual XModel, negative ID, actual client CS, frozen SV CS and native cache.
  All four quit0. Archive `run/qa-cod1-four/history/1795320305470444441/`;
  proof SHA256 `ca9d08ad51602cb40f0fe0aeff9b65ce33c05b42e996ed6300bacff0ebc24705`.
  Root spot-checks owner2 bazooka and owner0 binocular images; the campaign QA
  observer separately reviews all8 captures. No deployment/airstrike, save/load,
  signed-GUID binding or mission-completion claim. Noville is the next native
  gate. Setup I/O overlapped initial Brecourt loading, so no performance claim;
  subsequent dense-map runs are coordinated with the installer tests.
- **Noville FAIL / Noville fehlgeschlagen:** bb02's four-instance case is NOT
  accepted. Joiner1 crashes at native45fd50 while freeing tree95d400; exact
  archive `run/qa-cod1-four/history/1795320581657023310/`, proof SHA256
  `f3d8a087904e92299bf36a452a43c95f9c77bd7aa157314f29c6d3300aaea6fa`.
  A separate symbolic rebuild has a byte-identical whole.text section to bb02
  and attributes returnRVA0xbcdc to non-borrow JoinerFreeDObj→XAnimFreeTree
  after FreeTreeInfos. Read-only findings: `run/noville-tree-free-re/FINDINGS.md`
  and `run/bb02-caller-attribution/FINDINGS.md`. Native DObj detach does NOT
  itself free the tree block; a double-free cause is not established. The free
  size derived from the definition is invalid. Root's trace-only candidate
  `9f86261d3248808acd755080e8699093e31492d5cdef14378f72dfe0235edf23`
  at `run/uf-tree-free-trace/` logs create/free/detach/sync/info boundaries
  without changing free semantics; causal native rerun is pending. Its initial
  notify diagnostic reads a pool-relative field16 bytes before the actual
  native notify handle; do not interpret that field as an SL handle.
  Independently, Noville AND Foy use `_load_gmi.gsc`, bypassing the classic
  loader's kit/common-init adapter. Old Noville has no valid distinct-kit
  receipt and repeats fallback equipment. A separately pinned QA-only GMI
  transformation is default OFF and preserves the old failing payload byte
  for byte; it is not a native fix or production integration yet. Foy4 was
  deliberately not started after the Noville failure.
- **Trace retry / Wiederholung mit Protokollierung:** 9f's unchanged Noville
  payload does not reproduce the native crash, but FAILs four-owner connectivity.
  Only join3 attaches and produces complete normal create/detach/info/free
  sequences; join1 and join2 fail strict native registered-weapon comparison
  (Springfield98 / Thompson28 index111 extra local registration). No four-kit
  or crash-fix acceptance. Archive
  `run/qa-cod1-four/history/1795328672428275680/`, proof SHA
  `0020a28400818cc7e753be3236be5889cfdfa0b7c50139bf5ed994cbfe992c1f`.
  Independent bounded diagnostics:
  `run/noville9f-bootstrap-diagnostic/1795328608465252512/FINDINGS.md`.
  Hundreds of thousands of loading messages were a description→ACK→description
  feedback loop, NOT repeated native loads: each failed peer has one GAME_INIT.
  Source now replies immediately only to a genuinely advanced ACK phase, keeps
  periodic retries, suppresses failed-peer ACKs and preserves the concrete
  failure message. Registration/identity checks remain strict. The new flow
  fixture passes10000 duplicate-ACK rounds with ASan/UBSan; native feedback-fix
  runtime verification is pending. The trace notify offset is corrected in
  current source; immutable9f evidence retains its documented caveat.
- **Audited policy checkpoint / Geprüfter Richtlinienstand:** local `7da0480`
  adds the still-unwired58248-byte first-use POD policy and CI fixture. Root's
  independent strict ASan/UBSan run passes. Frozen source/evidence:
  `run/first-use-helper-freeze/23523195884bf5a369c9589b357b97a8a5d78ae373d8286391929071b968b538/proof.json`.
  Actual pinned Game9fd366 PE fingerprints for all20 callers/publication tail
  and the32-bit Windows/Wine standalone policy pass. Host physical IDs and
  temporary Peer local-load IDs are separate authorities; adoption requires
  the native detach barrier plus actual client/shadow/cache evidence. Native
  definition count is independently observed, not inferred from a partial
  table. Integration sequence: `docs/first-use-resources.md`. Core does not
  include this policy yet; resource-save manifest codec work remains separate.
- **Save codec checkpoint / Speicher-Codec:** local `1342d24` adds only the
  bounded approval-manifest codec and its CI fixture, independently reviewed
  with actual OpenSSL ASan/UBSan. Final frozen header SHA
  `ff5369d77c2df1b38c8ba23aac4eeb00d95b6d62c9cea65a465b9546bfa9e504`;
  evidence `run/resource-approval-save/freeze/ff5369d77c2df1b38c8ba23aac4eeb00d95b6d62c9cea65a465b9546bfa9e504/proof.json`.
  Same canonical bytes pass actual Windows CryptoAPI/Wine. Native save IO,
  old SVG palette migration, registry reconstruction and stable-GUID ownership
  are still unimplemented; `.coopowners` V2 is unchanged.
- **Private installer milestone / Private Installationspakete:** completed
  package tests do NOT close gameplay gates. Linux AppImage
  `run/private-dev6-state24-277/Install-CoD-Coop-0.6.0-dev.6-state24-private-Linux-x86_64.AppImage`
  SHA `7c4d9789bb2ba5ce3db6467f80e1ca2e61cca702cef110f7bf1b6f549069eabd`;
  Windows delivery ZIP
  `run/private-dev6-state24-rollback2/Install-CoD-Coop-0.6.0-dev.6-state24-private-rollback2-Windows.zip`
  SHA `46200124449df891e6160edd02d2a8636d4c115403890d8a4cde2e1ab18c2320`.
  Both retain exact native-tested6c726 runtime and graph8f workers, with NO new
  experimental Core or QA overlays. Actual offline install/check/corruption/
  repair/update/public rollback and GUI checks pass; CURRENT post-configure
  cfg/save edits are retained on both platforms. New guarded Windows Setup
  inner SHA `5baa2f373d3c115a943fc82ea52b10d6ee47b241b9be198456385c20be5d4bb9`
  corresponds to the seven-file source overlay checkpointed as `8b9399e`,
  not original277 Setup. Schema2 guards reject changed/unowned runtime/backups,
  preserve personal files, restore pre-rollback state on injected failure and
  reject legacy journals. Old0cd low-level restore rejects new schema2;
  installer README now points at guarded Setup. Installed cross-OS and EN/DE
  gameplay fingerprints match. Exact handoff
  `run/private-dev6-state24-rollback2/milestone-handoff.json`, SHA
  `c6271073ac2c6cd9682038097b8a3d0a5d0027dad81dc6639d6826676a4fbd48`.
  All installer processes are idle; no files were uploaded or published.
- **Latest source checks / Neueste Quellprüfung:** `./build.sh` passes
  (`run/build-after-bootstrap-feedback.log`); Python discovery has376 cases,
  330 passed and46 native opt-in skips (`run/unit-after-native-diagnostics.log`,
  44.618s). Explicit native installer/codec fixtures above remain separate
  positive evidence. GMI/default-output and source patch/oracle tests pass;
  nothing here certifies a complete campaign or native Windows hardware.
- **UF resource blocker / UF-Ressourcenblockade:** clean normal255-slot universal
  startup passes Brecourt250CS but fails Foy and Noville with native model overflow.
  Selected-host-only diagnostic startup passes Foy249 and Noville252; the union
  of the four chosen American roles would need259/263 respectively, so reducing
  universal helpers alone is insufficient. No selected-host test certifies the
  user's required four individual kits. A QA-only six-pure-precache-caller defer
  prototype starts all three maps at normal255, imports no old model ledger,
  retains every approved renderer asset and leaves native guards unchanged.
  Core `6ffc8fd0fd0eea1a5dedde03e47d925468122d659716b417087bba97fea8eb1a`
  at `run/uf-observer-epoch-prototype/`; evidence and exact archives are in
  `docs/campaign-compatibility.md`. This remains experimental: visible body/gun
  first use, real four-owner kit union, current peer model mappings, cumulative
  mission usage and checkpoint asset persistence still require proof and proper
  production integration. Do not enable the QA environment flag in a release.
- **Real paused UF world / Tatsächlich pausierte UF-Welt:** source-pinned,
  epoch-bound read-only diagnostics observe actual native ordered campaign/
  climate/year decisions while the original journal holds world time at300ms.
  Normal Start resumes the world. Fresh initialization was proved on the three
  maps above, with selected-only diagnostic scope where universal startup fails.
  Runtime-ready remains false. BSP-derived candidates independently match the
  compact three-map witnesses; this is not proof for all122 maps or saved games.

- **Current native candidate / Aktueller nativer Kandidat:** State24/protocol9,
  compiled APIs63. `LOCALIZED_BANNERS=32` requires the owned EN/DE text bank;
  it is not an individual-kit capability. Exact Core
  `6c726d798f862361d0079f317185330d98c89648c8daa1ae497a3f295e139781`
  at `run/banner-feature63-state24/` passes actual UO+YAP/LAA0a mixed EN/DE
  down/progress/revived UI and a separate strict Downed checkpoint/pose/vitals/
  native revival round. Both pairs quit0. Earlier Coreeea APIs31 passes all four
  engine/language directions; its initial long German hints were visually
  clipped despite native lookup success, so those old results have explicit
  failed visual-review supplements. Current owned ENbank
  `bea6ef3a24f586631569408f51efc3f9d857ee948951fd4a8b4ef3ef909c96c2`
  and DEbank `908ce0bdfdd78a95a736b23de87b56c19e72be5256f7db3fb269ec7618659741`
  respect the verified40-byte draw limit; both remain within37 text bytes after
  substituting player digits. Native screenshots/buffers confirm full hints,
  Latin1 glyphs, colors, progress and player numbers without UNLOCALIZED.
  See latest exact archives in `docs/campaign-compatibility.md`. Dev.6 mandatory
  locale installation/repair/rollback and mask63 validation pass separate source
  and actual Wine checker/installer tests. Full frozen-package rebuilding is
  pending; manual QA banks do not certify base-game mixed languages.
- **Dev.6 verification / Prüfung:** complete build passes, ordinary build-path
  Core `080d5f52aa7954400a8db5487b8535777327b3e6c8aacbe182d45638b4593d33`.
  Exact native acceptance remains on6c726 above (output-path ImageBase differs).
  Of346 discovered Python cases,312 pass and34 native opt-in cases are skipped:
  `run/unit-dev6-feature63-full.log`. Pure native-party transactions also
  pass ASan/UBSan. Locale installation has separate143 focused regressions,
  eight final bounded-file checks, a real tiny offline backend install/repair/
  public rollback, five actual feature63/legacy checker cases and Windows
  installer locale/retirement groups under Wine. Exact handoff:
  `run/dev6-locale-handoff.json`; manifest
  `fc9b44ee12e67315b11df0ec0290ccfc77d697bf639877e7aeff2ea6ca9022d7`.
  The GUI-worker source graph and crypto dependencies are pinned and tested in
  isolation, but a fresh frozen-worker positive test is not yet claimed.
- **Previous suite contract / Vorheriger Paketvertrag:** `0.6.0-dev.5`, protocol9,
  required feature mask31. Resource bootstrap is now mandatory. The unchanged
  native checker rejects protocol9 DLLs advertising only15; actual staging of
  the old602 and bac binaries fails before creating output.95 focused Python
  checks and17 opted-in Wine checker cases pass (one historical case skipped).
  Exact handoff: `run/dev5-mask31-handoff.json`. Existing private dev.4
  installers are historical artifacts and have not been rebuilt or published.
- **Merged bootstrap / Zusammengeführte Ressourcenübertragung:** State23 Core
  `6c42a85fd4e56fd9d19fcb896b1363f22b19a377399dc2397ddf6ee2ae671212`
  retains State22 explicit save roles and transfers the hash-checked resource
  contract before the first target GAME_INIT. Both actual CoD1 and UO+YAP
  guest-Downed checkpoint/rejoin/normal revival cases pass. Evidence:
  `run/merged-bootstrap-state23/evidence/`. A native DObj detach/sync barrier
  fixes the independently reproduced model-ID mapping mismatch; Game-owned
  allocation ownership remains intact. Full UF future-resource closure remains
  open; these are targeted proofs, not campaign completion.
- **Four-owner prone regression / Liegerichtungsfehler mit vier Spielern:**
  the strict mixed Alive/Alive1HP/Downed/Alive checkpoint test exposed native
  prone direction and pitch values overwritten during reconnect. Native Game
  and CGame cap view yaw at85 degrees from that separate direction, explaining
  the measured post-load error. Read-only RE: `run/prone-direction-re/FINDINGS.md`.
  State24 candidate `6bac8ba85474835f26790a7154ec5efb23fd9d8b7dce4588b4ee8aa2bf3c2e7c`
  in `run/prone-basis-state24/` preserves precisely those three finite native
  fields and restores them after native prone-entry. Six focused C++ fixtures
  pass ASan/UBSan. Strict CoD1 mixed-four-owner acceptance passes: all saved
  position/view deltas0, PS/entity health600/1/1/450, explicit roles[1,1,2,1],
  all three native prone fields equal in HostPS/current own CG snapshot and
  prediction. Actual peer3 revives downed peer2 through the normal3-second Use
  action with Host beyond revive range. All four then move and quit0. Archive:
  `run/qa-cod1-four/history/mixed-four-role-State24-CoD1-proneBasis-strictsavedPose-thirdPeerRevive-PASS-1795312133933698964`.
  The equivalent UO+YAP four-instance test also passes with all view/position
  deltas0, native prone basis[34.18396,0,0] identical across Host and own CG,
  peer3's normal revival, all four subsequent real inputs and clean exits0:
  `run/qa-cod1-four/history/mixed-four-role-State24-UO-YAP-proneBasis-strictsavedPose-thirdPeerRevive-PASS-1795312273472664884`.
  Saving in the narrow downed-before-native-prone-entry interval is not covered.
  Training is
  explicitly unarmed; this proof does not certify all four distinct weapons.
  Older failed samples remain retained; no relaxed view-angle oracle.
- **State24/dev.5 source verification / Quellprüfung dieses Zwischenstands:**288 Python cases,
  264 passed and24 native opt-in skips, `run/unit-state24-dev5.log`.
  Focused inventory, pose, vitals, saved provenance, resource-bootstrap lifetime
  and native mapping-barrier C++ fixtures pass ASan/UBSan. The two new bootstrap
  fixtures are now included in the engine-build CI job.
  The complete `./build.sh` also passes, with ordinary `build/` Core
  `e790895ad738280e549b6ad86dc4146a894b4e62c7e890f7dea081d893075e98`.
  Its source is identical to the tested6bac snapshot; MinGW's output-path-derived
  automatic ImageBase differs (0x6d000000 versus0x66980000), so these binary
  hashes are deliberately not conflated. The native evidence uses exact6bac.
- **Individual party equipment / Individuelle Gruppenausrüstung:** signed real
  UDP lobby transport and the bounded local Python bridge have their own
  positive/rejection tests. A shared Host-ready context supports parallel
  players with different addresses, while each exact socket challenge, local
  intent and source binding remains mandatory. Native producer/consumer and
  pre-mission kit binding are unfinished; actual kit launch remains disabled.
- **Narrow save boundary / Enges Speicherzeitfenster:** a QA-only read-only
  FS open/close observer was added after the State24 checkpoint commit. The
  real queued damage+save experiment already had native prone flag1 at both
  boundaries; it does not reproduce Downed-before-prone. No load acceptance
  is inferred. Exact observer Core
  `f10d9f8658946ca1f77c218fdf2c025f316b406c8ffa490e0ae9706da1974133`,
  archive `run/qa-cod1-four/history/immediate-save-f10d-CoD1-queued-native-damage-save-sourceALREADYprone-NOTREPRODUCED-1795312530513939384`.
- **World-scoped movement / Bewegung mit Weltbindung:** source inspection of
  process-global catch-up trail/timers and vehicle retry pointers led to a real
  reproduced defect: after Training→Brecourt, the stationary new-world Host was
  near[2323,-2499,8], but the remote was caught up to old Training coordinates
  [4259,-4450,-93]. Baseline observer Coref10d fails the strict stationary-world
  oracle. Candidate Core `b8c40e6e3841232ec3421ff678964e01c2bfc1c95c03f8181b86315d12ffa5ae`
  under `run/motion-scope-state24/` fences coordinates/retries by native server
  ID/VM and Coop session/world, and clears per-peer timers/retries on lease,
  spawn ticket or active-state changes. The unchanged no-stale oracle passes;
  extended actual CoD1 AND UO+YAP checks also require real peer input, no catch-up
  while the new Host is stationary, then normal current-world catch-up after
  actual Host movement and further peer input. Both games quit cleanly.
  Evidence: `run/qa-motion-epoch/` and its bounded `history/`; no mission
  completion or vehicle-specific runtime acceptance is inferred. The initial
  UO raw-copy attempt timed out at YAP's LAA prompt; only the reviewed owned-copy
  LAA0a executable is used for the passing UO case. Live files are unchanged.
- **Localization investigation resolved / Textfehler geklärt:** the actual UO
  downed screenshot exposed `UNLOCALIZED(...)`. The newer namespace/bank and
  native key/literal encoding proofs above close that targeted center-message
  defect without suppressing global warnings. Other console/debug text and
  full base-game language compatibility are separate scopes.

- **Latest parent — State22 / sidecarV2:** Core
  `fc01f8d89702af7bbf47240a0f01b49e3001adcc9b3468b567214104509e1905`
  under `run/saved-role-prototype/` adds explicit Alive/Downed ownership roles
  to the hash-bound `.coopowners` file. The SVG remains unchanged. Exact legacy
  V1 prefixes still decode without inventing a missing role. Native saved HP1
  alone never establishes Downed. Loaded Host state waits safely for a known
  returning saved teammate; normal revival starts a fresh3-second action.
  Actual CoD1 and UO+YAP guest-Downed, Host-Downed and standingAlive1HP cases
  all pass pose/camera/PS+entity health/actor eligibility, normal revival or
  ordinary post-load movement and both clean exits. Exact SVG+sidecar retained.
  Evidence under `run/qa-cod1-four/history/`:
  `downed-owner-fc01-CoD1-actuallethal-nativeCP-HP1-prone-normalUseRevive-PASS-1795310281883047058`,
  `downed-owner-fc01-UO-YAP-actuallethal-nativeCP-HP1-prone-normalUseRevive-PASS-1795310338602983641`,
  `role-fc01-CoD1-actualHOSTdown-nativeCP-GUESTnormalUseRevive-PASS-1795310559443487904`,
  `role-fc01-UO-YAP-actualHOSTdown-nativeCP-GUESTnormalUseRevive-PASS-1795310661000967671`,
  `role-fc01-CoD1-standingALIVE1HP-native599damage-nativeCP-normalinput-PASS-1795310600299534519`,
  `role-fc01-UO-YAP-standingALIVE1HP-native599damage-nativeCP-normalinput-PASS-1795310716483178300`.
  Newer mixed/four-owner role coverage, vehicles/scripted roles, cross-process
  stable-GUID resume and full campaigns are separate outstanding gates.
  The private production-bootstrap baseline3855 is now ready for logical merge;
  its State19 must become **State23** while retaining these State22 fields.

- **Latest native checkpoint — State21:** Core
  `d982970ed3bac9ef70b4068a593b044ade6656f95105dfe1bb2f5956b469caf5`
  under `run/saved-vitals-native-prototype/` preserves the returning owner's
  plain standing pose and coherent native PS/entity health/maxhealth after
  ClientConnect/Begin. The original SVG already contained the right values;
  the reconnect lifecycle discarded them. View restoration waits for a current
  native command so delta angles use the returning client's actual raw basis.
  Scope: alive, standing, unlinked, view-unlocked players; vehicle/scripted,
  crouched/prone/downed save roles remain open. Ownership/world transitions
  clear receipts, and no complete PS, script or link pointers are copied.
  Actual CoD1 and UO+YAP tests apply nonfatal native damage600→550, then save/load:
  guest PS/entity health stays550, Host600 remains unchanged, both owners'
  position and all view angles have delta0, and ammo/slots/active Game+ownCG
  choice and no-repeat equipment receipts still match. Both games quit0.
  Exact evidence under `run/qa-cod1-four/history/`:
  `pathfinderd982-CoD1-actualDamage50-strictPOSE-VITALS-nativeCP-PASS-1795308507691535724`
  and `pathfinderd982-UO-YAP-actualDamage50-strictPOSE-VITALS-nativeCP-PASS-1795308585953522895`.
  Earlier4861 preserves pose but heals550→600;1805 proves loaded health550 before
  cleanup. Those negative results remain archived. No complete checkpoint or
  campaign certification is inferred from this ordinary-player fixture.
- **Generated script precedence:** canonical mission overlay is now
  `zzzz_coop_triggers.pk3`, before both QA `zzzz_coop_campaign.pk3` and staged
  `zzzz_codcoop.pk3` under native ASCII-uppercase sorting. UF's actual old
  variant layer shadowed Pathfinder's new remote Use adapter. Renaming only
  the generated layer fixes it; authored packages are unchanged. Actual UF+YAP
  two-player arranged bag/beacon Use now passes with both native search paths
  proving the correct provider;512MiB/raw experimental resource scope remains.
  Evidence: `pathfinder7f19-UF-canonical-provider-ARRANGED-actualREMOTE-USE-PASS-1795307700843026510`.
  QA clones archive recognized obsolete overlays. Installation retires only
  unchanged old runtime-lock-owned layers with rollback; modified/unowned old
  layers fail before downloads and remain untouched. Four filesystem/rollback
  tests and the installer regression pass.
- **Actual UO joiner mouse:**
  `run/UO-YAP-23d6-real-joiner-mouse-PASS-1795308246501481986/` proves one Win32
  relative event to the validated owned foreground joiner main window. Current
  ownCGclient1 and authoritative HostPS1 yaw both change17.59461degrees; common
  two-player liveness/observation and clean exits pass. UO caption/class is
  `CoD:United Offensive`; the old test helper wrongly required `Call of Duty`.
  Host mouse has a separate earlier positive, not this same run. Physical mouse
  hardware is not claimed. Prior focus/surface, observer-index and occupied-port
  harness failures are retained in `run/input-window-investigation/`.
- **Worker bridge checkpoint:** local source `e0692dc` implements the Python
  half only; real worker UDP/file transactions and native C++ resource-encoder
  parity pass54 focused checks. Native files are emitted by a test program;
  actual Native slot/owner/kit binding is still unimplemented. Current draft
  nonce policy now uses three per-pending-index monotone uint64 serial fences,
  replacing the256 lifetime cap. Actual two-worker300-request transactions
  preserve party/GUIDs;1100 replay/expiry/out-of-order/clock cases and55 focused
  checks pass. Native producers/consumers remain test programs. See
  `run/party-native-serial-handoff.json`; Native still must consume/expire its
  own POD challenge before slot allocation.
- **Four actual players:**
  `run/qa-cod1-four/history/four-owner-d982-training-distinct-yaw-saved-not-latest-pose-vitals-nativeCP-PASS-1795309048301166085/`
  passes real input-separated positions and distinct saved yaw for four owners,
  health600/550/500/450, then extra movement/look and guest2damage to490 after
  saving. Native load restores saved500, not latest490; all four pose/view deltas
  are0, ownCGclient0..3/cameras and inventory match, all four move afterwards
  and quit0. Training is unarmed and is not campaign completion. Earlier yaw
  fixture with coincident directions is retained as the narrower first proof.
- **Still required for save acceptance:** downed/special-role snapshots, actual
  host-process stop/restart/resume with authenticated stable member identity,
  and saved guest mapping independent of arrival order. Current sidecar VERSION1
  is bound to session/lease/endpoint, not stable GUIDs; same-process cold A→B→A
  proof does not establish resume on another game-process lifetime.

- **Inactive-owner departure:** frozen Core
  `23d6cb34b3dfcfd3a86cd1440efeb454401b7bf25b2f3a6a73979ab8a995dfcf`
  now passes actual CoD1 and UO+YAP timeout→Leave→fresh-rejoin checks. Temporary
  timeout retains the seat and expected party2; intentional Leave clears only
  its current-world owner lease and reduces expected party to1 exactly once.
  The host keeps running; a separately requested fresh join acquires lease2
  instead of the old lease1, restores party2 and passes normal all-player clock,
  observation and clean-shutdown checks. No inactive native player is disconnected
  a second time. Evidence:
  `run/reserved-departure-23d6-COD1-PASS-1795305822476913237/` and
  `run/reserved-departure-23d6-UO-YAP-PASS-1795305936022075076/`.
  Old602 fails this same departure predicate; that negative is preserved. Earlier
  functional positives rejected by terminal-party/log oracles remain FAIL records.
  The scenario now explicitly rejoins before common liveness checks and declares
  exactly one localized native disconnect banner, requiring its preceding Leave
  marker; crashes, other errors, missing/extra banners and exit failures still fail.
  Reproduce with `tools/qa_reserved_departure.py --source OWNED_GAME --run NEW_QA
  --runtime-dir FROZEN_RUNTIME --variant cod1|uo --port UNUSED_PORT`.
  UO requires the pinned YAP plugin/extras and reviewed LAA executable in the
  isolated copies; the initial missing-plugin preflight correctly failed.
- **New private installer artifacts:** exact602/98de830 Linux AppImage
  `run/Install-CoD-Coop-0.6.0-dev.4-combined602-Linux-x86_64.AppImage`, SHA256
  `ced5af3d1baef31d5b9b3c0479f6669e3792c404bce4c9b430f1905d9be14b53`;
  Windows folder `run/combined602-windows-private-98de830/`, EXE SHA256
  `0230005558a00f725aa72fc99647f21456fdae6413d05f568ea42a0ee08d7b88`.
  The Windows EXE requires its complete sibling suite directory; it is not a
  standalone3MB suite download. Actual AppImage GUI and both backend entry paths,
  all embedded bytes, old-Core rejection and GLIBC≤2.35 checks pass. Windows
  resources/sidecar bytes pass; no native Windows GUI/hardware test is claimed.
  `run/combined602-packages-handoff.json` records exact frozen source and limits.
  These artifacts predate23d6 and the ongoing bootstrap/party work below.
- **Active integration, not accepted runtime:** production-bootstrap private
  work starts from98de830 under `run/production-bootstrap-private/`, aiming at
  durable State19/resource-capability-v2 ownership. Launcher party transport,
  stable installation identities and individual signed equipment choices are
  being implemented separately; native per-member roster/plan ACK and actual
  pre-mission kit application remain required before enabling that launch path.
- **Signed launcher lobby milestone:** actual two-/four-process UDP parties,
  controlled loss/reordering, forgery/stale/conflict negatives, stable identity
  through a worker restart, heartbeat waits without party shrinkage and genuine
  bilingual GUI worker connections pass. Source includes `coop_party.py`,
  `party_gui.py`, `party_binding.py` and supervisor/freezer/staging dependencies;
  cryptography50.0.2 is pinned. Private installation keys stay outside the game
  tree and are never part of public snapshots. This confirms equipment choices,
  not Native readiness; its launch action stays disabled until actual owner,
  roster, plan and resource ACKs exist. Exact source/proofs:
  `run/party-transport-milestone.json`. No packages were rebuilt for this change.
  Full current source run:263 Python cases,240 passed,23 opt-in native skips,
  `run/unit-party-45858-current.log`;47 focused party/GUI/session cases pass.
- **New checkpoint acceptance gap:** the arranged Pathfinder interaction tests
  pass remote bag/beacon actions and numeric inventory restoration in CoD1,
  UO+YAP and SPI+YAP. They do not preserve the guest's saved position/look;
  the guest respawns at the map start while the host pose is correct. This is
  the historical bug corrected by the newer State21 ordinary-player fixture
  above, not full checkpoint acceptance. Root's read-only trace
  Core `1805e8117c47e327b9c12fff021885621d03c76a613e1bb0fdd3ce37aef76ec7`
  under `run/saved-pose-investigation/` observes loaded native PS before ghost
  cleanup. A strict arranged-position test is pending; no pose fix is claimed.

- **Brecourt:** seven targeted native checks now pass across CoD1, UO,
  SP Improved and United Fronts. An eligible real joiner triggers the original
  post-goal Moody handoff while the host remains outside its distance gate.
  Actual downed1HP is rejected; standing1HP and the original host are accepted.
  Original objective4, explosives flag and four bomb triggers are retained.
  `run/campaign-investigation/brecourt-acceptance-summary.json` records scope:
  isolated post-goal mechanics, not NPC approach, battle or full mission.
- **Pathfinder input and inventory:** Core
  `7f19ec02b05655cd3fbdc993ae664c11576a9d1ac66958a98bd741e665b56449`
  preserves the native local client-input clock while its independent server
  simulation is frozen. Actual peer keyboard turning and owned Win32 mouse
  injection change native and own-CG yaw; this is not physical hardware testing.
  A strict near-host checkpoint restores the guest's chosen Colt28/6, all
  slots and ammunition exactly, without repeating the fresh initial kit.
  Host Colt28/7 is unchanged and no dropped Colt is introduced. Saved-ghost
  cleanup uses the signature-checked native partial-connection path before
  normal entity cleanup. Ordinary explicit disconnect/timeout drops are a
  separate open scenario. Evidence:
  `run/qa-cod1-four/history/pathfinder7f19-nearHost-Colt-nativeCP-exact-MOUSE-KEYBOARD-PASS-1795304573891484772/`.
  Natural bag/beacon use and complete Pathfinder playthrough remain pending.
  Fresh-only starting equipment excludes UF's authored individual kit path;
  checkpoint-before-earned-kit provenance remains open.
- **Rendering:** private UO proof retains native ET_PLAYER drawing for a
  precisely coincident upright teammate, removing a head intersection without
  moving either player. Downed bodies, third-person views and movement apart
  retain normal bodies. This is a conservative half-unit coordinate-equivalence
  rule, not a general proximity radius; CoD1's observed15-unit spawn case is
  explicitly unresolved. Evidence: `run/body-overlap-private/STATUS.md`.
  HEAD combines this policy with input/ghost fixes and stronger PE image bounds;
  compiled Core `602cb6af5d25fc7cf8a010e96f56e2a05095dcd30a991499b80ae08d07fa9228`
  passed fresh targeted native UO regression: both unchanged positions clear,
  downed body visible with normal Use revival, third-person retention and
  162.5units actual movement. Peer keyboard turns107.7degrees with nonzero
  local input time. UO mouse injection remains untested: both owned-window
  methods refused surface binding before injection; no mouse failure is inferred.
  Evidence: `run/combined-body-validation/STATUS.md`.
- **Private resource bootstrap:** CoD1 and UO now both pass lost-fragment
  retransmission before the peer's first GAME_INIT. UF also passes default and
  peer-first world-refresh cases with complete current weapon mappings.
  These are private QA prototypes, including raw512MiB UF; persistent lifecycle,
  complete future asset closure, host world rules and individual pre-mission
  party transport are not production-integrated. See
  `run/network-bootstrap-prototype/STATUS.md`.
- **Installation contract:** all variants now require the same two pinned visual
  patches even for slim suites. Mandatory Core feature bits15 are checked from a
  read-only PE export, separately from runtime hook readiness. Recursive save
  summaries preserve nested native saves and avoid symlinks. Current checker
  `0cd064f6d495114db2def1fecbd5cded9898c92a7c77d30083781594724637a8`
  and Linux/Windows frozen workers are recorded in
  `run/fixed-suite-api15-handoff.json`. New immutable stages still contain the
  older bac5739 Core and must be rebuilt after combined-Core validation.
  The previous cb7071 AppImage is an old private test artifact, not a current
  distribution. Actual native Windows/Steam acceptance remains unavailable.
- **Current source checks:**250 Python cases,227 passed and23 opt-in native
  skips (`run/unit-current.log`);27 C++ fixtures passed ASan/UBSan. Native
  campaign acceptance is recorded separately from these source checks.

Older checkpoints follow for traceability. / Ältere Zwischenstände zur Nachverfolgung:

- **Private network bootstrap UO PASS:** immutable experimental Core
  `caa9185bacf0b5c36f15058e8a6ec739e2226273a98a56a0b2045697e798546e`
  transfers87 models and89 ordered weapon entries (4100bytes) over real UDP
  before the peer's first GAME_INIT. A deliberately lost first fragment is
  retransmitted; normal native item/alt registration and renderer preload keep
  game modelCS81 unchanged. Complete Game/CG weapon mappings are checked before
  native-ready ACK, JOIN and ACCEPT; actual remote input moves185units.
  Both native exits and final images pass. Evidence:
  `run/mainline-credits-qa/proof-BOOTSTRAPCAA-UO-UDP-LOSS-PREINIT-PASS/`.
  This is a QA-gated private dbda-derived branch, not integrated HEAD or a
  production UF resource/lobby/full campaign pass. CoD1 counterpart is pending.
- **Legitimate native names:** the first resource probe correctly waited at a
  mismatched CG mapping for stock `rgd-33russianfrag`; the selection-only name
  reader wrongly rejected hyphens. HEAD now accepts that bounded native name
  while still rejecting command separators/whitespace/paths. ASan/UBSan and
  compilation pass; new actor-aware frozen Core
  `22e29436579d31dfe1ccf76f8b5f8c0db3ca09be5ec3d7d5a0e19d1f6115a974`
  is separate from the existing cb7071 runtime candidate and its native proofs.
- **Cleanup evidence follow-up:** new source records actual `game_stopped`
  codes/forced termination per owned process, including Retry and normal
  committed process transitions. Actual child exits7/9 remain observable and
  cannot become a zero supervisor status in the test oracle. Existing d77e/cb1c
  bundles and current AppImage candidate predate this telemetry. Earlier
  supervisor-based final-stop claims have this narrower evidence limit;
  direct qa_coop native process exit checks are unaffected. See
  `docs/session-recovery.md`.

- **State18 native save lifecycle:** frozen core
  `dbda01bc97f5fdd3ec36748d6425ce69a7ab9bc89205aff61defbb255ed7b07a`
  passes a real two-player cold A→B→saved-A load without distributing fresh
  kits over preserved inventory. Host Garand192/7 and guest Carbine240/14,
  including active hostPS/ownCG selection, survive; both fire afterwards.
  Evidence: `run/uf-script-qa/history/preservation-dbda-COLD-A-NO-REFILL-STRICT-PASS-1795296164772889368/`.
  The earlier native client-mismatch failure remains archived. The fix rearms
  the existing narrowly signature-checked saved-remote adapter before native
  deserialization, including DLL reload. Ordinary bounds checks remain active.
  Scope: isolated raw512MiB UF probe with offline resource union, not production
  bootstrap or full campaign acceptance.
- **World lifecycle:** actual CoD1 and UO solo→host, host-alone fresh map and
  fast map_restart each issue the current world/tickets once; real peer rejoin
  and movement pass. Evidence:
  `run/mainline-credits-qa/proof-COD1-DBDA-WARM-HOST-ALONE-FASTRESTART-PASS/`
  and `run/mainline-credits-qa/proof-UO-DBDA-WARM-HOST-ALONE-FASTRESTART-PASS/`.
- **Actor eligibility:** new frozen core
  `cb7071e5c92f794a91634b63cc2afba87865ba35e267507bbe5c628512528a41`
  derives script eligibility from current native identity, loaded world,
  connection, health and downed state. Standing1HP remains eligible; downed1HP
  does not. Pure ASan/UBSan test and MinGW build pass; real Brecourt handoff
  probe is pending. Exact source: `run/actor-eligibility-prototype/`.
- **Delayed switch:** actual two-player CoD1training→UOtraining passes at256MiB
  with130s background verification, visible native waiting and one explicit
  Retry. Invalid content cancels safely after the deadline; a synthetic new
  JOIN is rejected before slot allocation while the two real players remain
  active. Immutable source-mode evidence:
  `run/switch-delayed130-source-pass-1795297970968175765/` (486 files plus
  SHA256 index). This is a process transition, not a campaign
  playthrough. The frozen source graph in the result defines exactly what ran.
- **Launcher follow-ups:** launch now sets the original difficulty/maximumHP
  pair (1200/600/300/200); both native engines passed hard training with
  deliberately poisoned prior HP configuration. Source recovery Retry now
  restarts an owned committed-recovery process using the validated same session
  specification. Source tests pass; native committed recovery and new frozen
  gameplay validation remain pending. New frozen Linux worker
  `d77e43f154066e50838f0b6f487af2ae127b5b28e65da99a4ef7240516aa72e7`
  and Windows worker
  `cb1c2b3b27a7445a83b03bef760eff07aa6ed97b00601fc4b6abc14bb29c795d`
  contain both fixes:63 focused source tests and10 actual frozen seal/prepare/
  read-only/protocol-rejection operations pass. Exact bundles and source graph:
  `run/worker9-recovery-handoff.json`. This does not certify native Windows
  gameplay. See `docs/session-recovery.md`.
- **Native package selection:** source inventory now matches verified ASCII
  uppercase native PathCmp ordering; CoD1 `sp_`/`zz_` aliases are handled
  separately from UO. Regeneration changed metadata order only: no shipping
  script provider or map count changed. Actual QA search-path evidence exposed
  a previously shadowed Brecourt test overlay; its aborted/timeout runs are not
  mission passes. See `docs/development-0.6.md` for addresses and reproduction.
  Production overlay names were not changed on speculation.
- **Current default tests:**218 cases,198 pass and20 opt-in native skips:
  `run/unit-protocol9-native-order.log`;24 pure C++ fixtures additionally pass
  ASan/UBSan. Passing Python tests do not replace the
  outstanding mission/platform acceptance matrix.

- **User decision / Nutzerentscheidung:** every UF player chooses their own
  equipment; the group plans distinct roles before mission start. Host authority
  does not mean choosing another player's kit. Only this Linux machine is
  available; native Windows10/11, mixed systems and separate-account Steam are
  still external acceptance gates.
- **Wire format:** source is `0.6.0-dev.5`, protocol9. All ordinary engine and
  Coop packets carry a session/world generation. Genuine old-world replay was
  rejected by type in both directions, followed by real current-world input:
  `run/qa-world-replay/history/1795285718014202522/`, core
  `22a3d14290f2ce6d7d8491b4b402c49767da26e24b86441f15b3101eb1c1a205`.
  Both directions of protocol8/9 rejection were checked before native player
  allocation. Reliable reload, cancellation during loading and a measured
  20-second connection outage have separate real-instance proofs. Historical
  protocol7/8 statements below describe their own binaries, not current source.
- **Native lifetime:** UO actor/corpse cache trees are HUNK allocations; ordinary
  script/Core replacement trees use the separate 512KB MT pool. Never free a
  native HUNK tree through MT. The current ownership ledger survives DLL reload,
  binds allocations to native MT epochs and releases owned remote-body trees
  before checkpoint reinitialization. Five real loads plus active hot reload
  passed in ordinary UO and in genuine protocol9 prepared EN/DE installations.
  Prepared proof: core
  `6b84be2ab6a185d4aefbe878c847df653df30f6ce25b822cfaa373229327dd99`,
  `run/prepared9-policy-qa/proof-PREPARED9-ENDE-6b84-AUTOPOLICY-HOTRELOAD-FIVELOAD-PASS-1795290073423710388/`.
  This used the prepared automatic policy, without the raw host-GC override.
  Personal files were restored and independently verified in
  `run/prepared9-post-game-restoration-verified.json`.
- **Historical inventory failure / Historischer Inventarfehler:**
  the first four-role probe preserved numerical inventory but lost Springfield
  and BAR active selection. This is fixed by the later strict selection proofs
  below. The original numerical PASS report
  is retained with a supplemental active-weapon FAIL audit in
  `run/qa-cod1-four/history/four-role-ammo-PASS-activeweapon-FAIL-1795289399920232132/`.
  Do not call this a complete four-role checkpoint or rendering pass.
- **Selection fix / Waffenwahl:** native SP GSC
  `switchToWeapon` writes the host's global cgame selection; it has no actor
  parameter. A targeted, reliable, ticket-bound selection bridge and a one-time
  checkpoint selection seed are implemented in State16. Selection waits for the
  actual own-player snapshot and registered weapon definition; early commands
  must not overwrite the restored weapon with zero. Native usercmd weapon is
  byte+6, not the older comment's high byte+7. Normal user switching must resume
  after acknowledgement. First strict two-role PASS, core `e9820fae…`, in
  `run/uf-script-qa/history/selection-e982-two-STRICT-PASS-1795292190790199867/`:
  Garand/Carbine, exact ammunition and active names in host PS plus actual local
  cgame desired/predicted/current own snapshot, real shots before and after CP,
  final weapon/HUD images inspected. Latest selection-only frozen core:
  `ddc1a6d301b61651e827835368d6d90d35a9458b1c62a71ed08281a3e0cb790b`
  in `run/selection-prototype/`; it additionally checks the actual CG weapon
  definition table, bounds unterminated names and avoids redundant Cvar writes.
  Four-role strict PASS on `ddc1…`:
  `run/qa-cod1-four/history/four-selection-ddc-STRICT-PASS-1795292654322543580/`.
  Thompson270/25, Springfield55/4, BAR200/17 and Garand192/7 survived native
  save/load with matching active hostPS and own cgame names; all four consumed
  ammunition through real post-load firing and final weapon/HUD images were
  inspected. Scope: original non-LAA EXE,512MiB raw QA and an offline approved
  resource union. It does not certify the production256MiB/bootstrap path.
  Ordinary user-switch/replay follow-up also PASS:
  `run/uf-script-qa/history/selection-ddc-USERCHOICE-NEGATIVES-CP-PASS-1795292850597022590/`.
  The remote selected Greaser normally; duplicate Carbine selection, wrong
  ticket/session/world and independent invalid host requests did not overwrite
  it. Greaser270/30 and previously fired Carbine240/14 survived native CP;
  post-load firing produced Greaser270/28. Final images were inspected. An
  earlier runner stopped on its own repeated-status-log oracle, not a native
  failure; the corrected runner checks persisted status plus fresh matching ACK.
  Root now owns Core; agent native probes use immutable
  snapshots. **Correct native snapshot pointer:** CURRENT UO `cg+259548`, NEXT
  `cg+25954c` (the native promotion instruction proves this); the older Stats
  comments were reversed and are fixed in current source.
- **Save ownership / Spielstand-Zuordnung:** State15 records completed native
  save-file SHA256 plus bounded owner sidecars through the existing GVM syscall
  observer. Session, endpoint lease, slot and spawn ticket prevent a replacement
  player from inheriting the previous occupant's equipment. Native CoD1 and UO
  Alice→Bob→old-save/own-save/corrupt-sidecar scenarios passed on frozen source.
  Latest pre-selection snapshot:
  `run/inventory-prototype/0f68ffe10ae3b40c785043f1b09ee6ba738056b22b79fc75244ae7459d44eddf/`.
  State18 cold/cross-map load intent and fresh-ticket timing now have the
  concrete proofs in the current checkpoint above. Only numerical
  loadout data is preserved; this does not certify script-owned mines, HUD or
  mounted-weapon state across loading.
- **Resource bootstrap remains blocking / Ressourcenabgleich bleibt offen:**
  model first-use allocation, native-tree borrowing and the DObj mapping barrier
  have isolated positive/negative evidence but remain QA-gated. Kit probes use
  an offline approved ledger, not a production lobby transfer. A missing
  `gear_US_carbinebelt` after an ordinary UO reload demonstrates that bootstrap
  also matters outside UF. `src/asset_bootstrap.h` tests bounded, canonical
  resource reassembly, including the complete ordered native weapon-index/name
  table and item-registration flags. Same names with different indices are
  explicitly rejected by its matching contract. This is not integrated and
  does not prove that native peer registration actually matches. Production requires
  approved models, native weapon/item/alternate definitions and host gameplay
  settings before peer map initialization, with an actual ready/acknowledge gate.
- **Installer coherence / Installer-Konsistenz:** Core exports readonly DATA
  `Coop_Protocol`. Both Python and native validators check the bounded PE export
  without loading the DLL and reject stale or malformed runtimes even with a
  re-pinned receipt. Staging compares Core, checker and manifest protocols.
  Metadata-enforced Linux and Windows frozen protocol9 workers and complete
  prepared EN/DE clones passed interoperability checks. Native checker13 cases
  passed separately under Wine. `run/prepared9-readonly-interop.json` records
  genuine frozen-worker/native checks. Final full installers/AppImage and public
  packaging are held until the native equipment/resource pipeline is accepted.
- **New real switch failure / Neuer echter Wechselfehler:** the frozen bundled
  protocol9 supervisor on core `6b84…` blocked its heartbeat/control loop while
  hashing a cold installation. The peer correctly found the deliberately
  unreceipted PK3, but Native SwitchTick's120-second early return stopped reading
  its late negative ACK; the cancellation gate failed. Preserved negative:
  `run/switch-protocol9-bundled/history/1795292887895856700/result.json` and exact
  frozen runner/provenance.
  Both QA games/supervisors were stopped cleanly; prepared source copies were
  read only. Do not relabel this as a successful campaign switch.
- **Switch fix / Wechselkorrektur:**
  one bounded read-only verifier runs off the supervisor loop. Cancelled or
  replaced work cannot ACK a later transaction, heartbeat/Stop remain responsive,
  unexpected worker errors fail closed, and no commit is permitted before the
  exact verification succeeds. Native timeout still exposes a wait, but reads
  late negative ACKs. Explicit retry rounds resume every peer and reject old
  READY/COMMIT controls without skipping participants. Native runtime-state
  projects waiting to a bilingual launcher Retry/Cancel state. Frozen core
  `a9079cf51b1d124ca5f12b5908826b0a1aefdb350e13cd4fb9efa73726a1b122`
  and exact source are in `run/switch-wait-prototype/`.15 focused supervisor
  tests passed (`run/session-async-unit.log`). Actual source-supervisor CoD1→UO
  process restart PASS at256MiB, including the genuine altered-client negative,
  fresh host save, automatic target startup/reconnect, live commands, actual
  difficulty/memory queries and clean exits. Exact preserved evidence:
  `run/switch-source-pass-a907-1795293734216938069/` (438 evidence files plus
  archive SHA index). This run did not require a timeout/retry, so it does not
  certify the new retry-round path. Source staging is in
  `run/switch-wait-final-overlay/` (not public packaging). A new bundled repeat
  uses `run/switch-bundled-6101-overlay/`; it remains pending.
- **New frozen workers / Neue gebündelte Worker:** source GUI/session graph
  is frozen in `run/worker9-async-proof/{linux,windows}/` with complete tree
  manifests in `run/worker9-async-handoff.json`. Linux entry SHA:
  `6101ecb5b80d9b45aa4d4259c078cb218ee0bf8f79fd953f5051c813a46174b4`;
  Windows entry SHA:
  `38cea7ea1f7c02554a72a5b8e1b67e2669a7d1d03eb24e8c27134a48b61df0d2`.
  Both actual workers passed seal/prepare/read-only preservation and explicit
  old7/8 rejection on isolated small PE fixtures.34 focused GUI/session tests
  passed;189 Linux ELFs require at most GLIBC2.35. No AppImage/setup release
  was built. The previous entire bundles are retained, not overwritten in proof.
- **Downloads and offline repair / Downloads und Offline-Reparatur:**
  `run/installer-download-qa/result.json` records10 genuine loopback TCP cases
  (5Python,5production WinINet under Wine),18 backend regressions and read-only
  checks of all three pinned GitHub assets (HEAD,Range,total,size/SHA digest).
  Full Content-Range bounds and declared response lengths are now validated.
  An isolated network namespace denied external TCP; the actual CLI repaired a
  deliberately damaged Core and owned UO overlay from the offline payload,
  passed complete verification and preserved8 genuine settings/save files plus
  their live read-only source hashes. The interrupted earlier driver and its
  resumed checkpoints are preserved. Native probe SHA:
  `d9032610309071f6ecf0a20ab43b0addd7d54b766f844a1409e31dbddbc5beee`.
  CI now builds that production-code probe and runs it directly on Windows;
  this is still not native Windows gameplay certification.
- **Remaining acceptance / Offene Abnahme:** native pre-mission equipment lobby,
  production resource bootstrap, full active-kit checkpoint behavior, cold-save
  ownership, complete mission playthroughs and natural campaign transitions,
  installer finalization, Windows hardware and separate-account Steam tests.
  Neither loading maps nor the isolated mechanics proofs count as campaign
  completion. No stable0.6 release is authorized by the current evidence.
- **Latest source checks / Letzte Quellcode-Prüfungen:** Python discovery200
  cases,180 passed,20 explicitly opted-out native cases skipped
  (`run/unit-protocol9-switch-async.log`, before the pending preservation patch).
  This count is not native acceptance:
  checker interoperability has its separate13-case Wine run. The six new C++
  fixtures for host ownership/policy, numerical inventory, save provenance,
  spawn tickets and bounded resource transfer passed ASan/UBSan locally and are
  now included in the development CI. Re-run after the pending selection patch.

## Current checkpoint / Aktueller Arbeitsstand

This section supersedes older “current” counts and mutable run-directory paths
below. Source is still in development; no stable release has been published.

- Frozen reproducible runtime: core
  `1a0bc53fb1fb01b09409b654f6bf8e4073d4bb548a43b07db5ac2fbcd17c100d`,
  loader `85fc865c0ccb50e277b3ccaa0cf16b846c740ac1c1b826eebaaef56900dd4c69`.
  Exact source, binaries, hashes and rebuild instructions are preserved in
  `run/runtime-archive-final/`. Current Core source also contains explicitly
  gated QA model experiments; do not attribute frozen-runtime results to them.
- Protocol7 synchronizes the reviewed YAP sprint/jump rules, including typed
  validation, acknowledgements, live corrections and restoring personal values
  on leave. A native config-writer hook also preserves original archived values
  when a player quits directly while connected. Actual writeconfig, direct quit,
  subsequent standalone startup and rejoin/input passed on the frozen core:
  `run/mainline-credits-qa/proof-archive-rules-1a0b-PASS-1795277060720289776/`
  and `proof-host-rules-1a0b-PASS-1795277126070468178/`.
- Stock UO Bastogne opening/Jeep scenario: two real instances, 153.5 units of
  remote movement, two genuine checkpoint reloads, stable observation and clean
  exits PASS on the frozen core (`run/qa-checkpoint/`). This is a targeted test,
  not a complete mission or blanket resolution of all allocator failures.
  Earlier CoD1 checkpoint evidence is archived under
  `run/qa-checkpoint/history/1795276128600133246/`.
- Four real CoD1 players plus a genuine checkpoint reload PASS on core `efbf`
  (`run/qa-cod1-four/`); all three remotes moved independently and rejoined.
  The older `1de73345` four-player proof is in its
  `history/1795275259442448296/` directory.
- UF actual remote mechanics have separate preserved evidence: MG placement
  through normal alternate-fire/ADS and clip consumption
  (`run/uf-script-qa/history/mg-itemcache-efbf-pass-1795276036315976145/`);
  one smoke-funded P47 call with original impacts
  (`airstrike-itemcache-final-pass-1795276234515570026/`); binocular artillery,
  20 owned native missiles and the original 180-second refill
  (`artillery-180s-pass-1795277774811289618/`). These used 512MB hunk memory;
  the final installer-default 256MB run remains a gate.
- Source includes a local individual-equipment chooser and verified original
  menu/asset catalog. It currently saves preferences only. Current protocol7
  does not yet apply independent kits or publish a ready lobby; the UI correctly
  refuses to advertise that missing capability. Frozen GUI bundles predate this
  chooser and must be rebuilt after native integration.
- Packaging is deliberately held: universal resource precaching exceeds the
  native 255-model limit in dense UF maps. Selected fixed-kit runs fit, but a
  valid four-role union reaches 262/258/259 entries on Noville/Foy/Tropez and
  cannot fulfill the individual-kit requirement with the old policy.
- QA-only renderer-cache preload has actual positive/negative two-peer proof:
  the missing aircraft renders with no new world-model IDs. A deferred-first-use
  registry now tests allocating IDs only when native callers consume them.
  Noville showed capacity progress; Foy exposed a 9494-byte animation-tree
  allocation failure. Tropez reached 175.3 units of actual peer movement but
  checkpoint reconstruction failed; an attempted preload timing change also
  caused a renderer access violation. All are unresolved experiments, retained
  as failures. No ID recycling, capacity widening or disabled native guards is
  accepted as a fix. Native tree ownership and save/cache reconstruction are
  the immediate investigation targets.
- Follow-up first-use proof PASS on Pathfinder, core
  `01efbe99493cc89c5ae67bf21818135ecfa4d54acb423c1d7bb3386a1ddd6dae`:
  real peer movement (170.3 units), native checkpoint/load, reconnection,
  advancing commands, stable observation and clean exits. The preload includes
  the catalog-derived 39-media-model union of four legal distinct kits; actual
  independent kit application is not implemented by this proof. Immutable
  evidence is in
  `run/mainline-credits-qa/proof-deferred-PATHFINDER-FOUR-KIT-CHECKPOINT-PASS-1795281672369739291/`;
  exact source is in `run/deferred-first-use-prototype/01efbe99493cc89c5ae67bf21818135ecfa4d54acb423c1d7bb3386a1ddd6dae/source/`.
  Foy/tree allocation and dense-map acceptance remain open.
- The full mission playthrough matrix, native Windows10/11, mixed systems and
  separate-account Steam acceptance remain open. Only this Linux machine is
  available. Do not label a Wine installer run as native Windows acceptance.
- Current parent Python discovery: 147 cases, 135 passed and 12 opt-in native
  cases skipped (`run/unit-current.log`). The native identity and checker runs
  have separate evidence; the skip count is not a substitute for those runs.
  Two additional packet-evidence oracle tests passed separately. Later roster
  additions require a new full count before source freeze.
- Individual roster contract now exists in `tools/uf_equipment_roster.py`:
  only the owning slot submits its kit, host owns world/membership, catalog and
  approved resource-plan hashes are checked, and changing kit/world/membership
  invalidates every ready acknowledgement. Nine focused contract tests passed.
  This is a validated source contract, not yet native lobby or kit-application
  evidence. Fixture: `run/uf-individual-roster-contract.json`.
- Frozen `1a0b` targeted network regression FAIL:
  `run/qa-partition/history/1795282035417881839/` records two
  real peers, training→Pathfinder, a measured 2002.394ms s2c partition and all
  three reload controls dropped. The link recovered, but the peer remained in
  the old world and disconnected after the native 15001ms host timeout.
  Repeated confirmed transition delivery is required. This first wrapper run
  predates its self-hash field; runtime hashes and the pinned relay revision are
  in the underlying provenance. The probe now also checks actual partition
  duration; do not relabel the negative as a successful recovery test.
- Development source is now `0.6.0-dev.3`, protocol8. It adds a random session
  nonce, ordered reload generations, endpoint-bound acknowledgements and
  500ms retries that survive dropping native remote slots. Duplicate controls
  are acknowledged without loading twice, including while local map startup
  is pending. Older development protocols are deliberately incompatible.
  Full old-world packet tagging and long blocking cold loads remain separate
  open network gates.
- Protocol8 repeat PASS on core
  `57f7cdad6e12e687625b26bd1eb8e37d4a14d712a980df6f0872888b57589f4e`
  in `run/qa-partition/history/1795282242007701990/`: measured 2000.286ms partition, actual reload packet
  dropped, automatic reconnection, 172.5 units of genuine remote movement,
  additional ordinary movement/stability and clean exits. No manual rejoin or
  target-mission start click was injected. Source snapshot and runtime are in
  `run/reliable-reload-prototype/`; source/model experiments remain QA-gated.
  All eight focused protocol/animation/control C++ sanitizer tests passed.
- Reverse-direction partition also PASS on `57f7`: the peer's acknowledgement
  was actually dropped, retries recovered automatically and the peer processed
  exactly one map change (`run/qa-partition/history/1795282597982890083/`). Full packet evidence is retained;
  native remote input, stable observation and clean exits passed again.
- The same `57f7` runtime passed four actual CoD1 players with two consecutive
  native checkpoint reloads (`run/qa-cod1-four/`). Native protocol8 checker
  interoperability: all11 cases PASS in162.331s
  (`run/native-protocol8-checker.log`); native identity/CryptoAPI case PASS
  in5.412s (`run/native-identity-protocol8.log`). These are Wine tests, not
  native Windows hardware acceptance.
- Known follow-up: explicitly cancelling hosting while a reload is pending
  must notify pending inactive endpoints and stop their local rejoin wait.
  This path is not yet covered by the successful delivery/recovery proofs.
- Latest complete Python discovery:169 cases,157 passed,12 opt-in native
  cases skipped (`run/unit-protocol8-final.log`). The12 native cases passed
  separately in the identity/checker runs above. Equipment/UI focused run:
  33 PASS under pinned Ubuntu22/Python3.10/PySide6
  (`run/uf-roster-ubuntu-tests.log`). Source projection remains explicitly
  capability-gated and does not claim native equipment application.
- Stronger four-player checkpoint repeat PASS on `57f7`
  (`run/qa-cod1-four/`): each of three real peers moved after each of two native
  reloads using distinct forward/back/sideways commands, in addition to advancing
  clocks and clean exits. The first screenshot had overlapping players because
  native rejoin respawned them together; the stronger probe separates them and
  the fresh joiner screenshot was inspected with clear world/player rendering.
  Exact executed runner SHA `431963e2456d3110c1a8ded6eee0255bf16f44254d002eb406087410818aa4e7`
  is preserved as `run/reliable-reload-prototype/source/tools/qa_coop-postload-proof.py`.
  Current runner additionally checks the forward/back input sign.
- Foy first-use/native-tree borrowing QA PASS on core
  `93d47274f761da07dd1ea4229b718f5ba8bf81ba7fd613d39212af044650dd0f`:
  natural truck intro,181.6-unit actual peer movement, stable snapshots and
  clean exits. Immutable evidence:
  `run/mainline-credits-qa/proof-deferred-FOY-NATIVE-BORROW-PASS-1795282593854955297/`.
  Sixteen native borrowed trees and five Core-owned humanoid replacements were
  active. Borrowing requires all explicit QA flags; it is not a production fix.
  Subsequent256MB firing/checkpoint test on `a31c4640` correctly FAILed with
  native renderer access violation `50c0d2` after deferred-tree cleanup.
- Important RE correction: the97 prepared native cache trees (911,542 bytes)
  are HUNK-backed, not MT-backed. Native traps0x58/0x59 use different allocators.
  Core replacements consume the separate512KB MT script pool. Native borrowed
  HUNK blocks must never reach MT_FreeIndex; the earlier inference that all97
  native blocks already occupied MT was wrong.
- Host cancellation now sends session-bound close notices to loading endpoints,
  stops queued automatic rejoin and clears deferred MT indices before native
  disconnect. The first oracle looked in the wrong log and was interrupted;
  the corrected test proved cancellation but then exposed a fresh-session hang
  at deferred-tree freeing. Native RE confirmed disconnect→full shutdown→MT_Init
  at45fab0 resets the allocator, invalidating those old indices. Corrected core
  `68192351789148e3a74eb47a7ecb0003d4ca0321db664632d3694ea9c719ffa8`
  passed the complete targeted repeat in `run/qa-partition/`: cancellation
  before remote-slot reallocation, authenticated host-close notice, five seconds
  with automatic rejoin stopped, explicit fresh session, real remote movement,
  stable observation and clean exits. Source/runtime are frozen separately in
  `run/reload-cancel-final/`. Earlier wrong-log oracle ABORTED evidence is in
  `history/1795282683996027911/`; the corrected-oracle fresh-session hang FAIL
  remains in `history/1795283172475386184/`. Full campaign/network acceptance is
  still open.
- Longer-outage recovery: core `68192351` correctly FAILed a real20s bidirectional
  outage across a same-map native restart (disconnect after15015ms). First
  auto-recovery prototype `e1764497` reached the map but FAILed command-clock
  advancement. Relay evidence showed old client sequence1513…1518 followed by
  fresh1…166, poisoning the newly allocated native netchan. Core
  `5a12a783109577d8b13ef83db281607b79b085bc2ca85344775e22e550116b6a`
  suppresses old-world native sends until attachment. The repeat PASSed:
  visible logical reconnect wait,20,000.339ms outage,36 actual reload messages
  dropped, normal automatic world reload,159.5-unit native remote movement,
  stable observation and clean exits (`run/qa-chaos/`). Immutable source/runtime:
  `run/reconnect-final/`. Negatives are preserved in its history
  `1795283713762113551/` and `1795284105770298508/`. Older6cbb bad-WiFi proof
  formerly at the root is now `run/qa-chaos/history/1795283608037899792/`.
- Native256MB dense-map first-use/borrow proofs now also include actual firing
  and checkpoint movement on Noville and Tropez, core `b4594765`:
  `run/mainline-credits-qa/proof-deferred-NOVILLE-256-FIRE-CHECKPOINT-PASS-1795283674959002564/`
  and `proof-deferred-TROPEZ-256-FIRE-CHECKPOINT-PASS-1795283901978398451/`.
  Final host CS counts220/198; they remain within255 without changing native guards.
- Causal mapping-invariant probe: local native DObjs retained their old model
  IDs while client-CS changed to host IDs. Delaying only post-checkpoint DObj
  packets for2s exposed15 model-name mismatches during cls2 rendering. QA-only
  detach/sync before host CS mapping on `5a12` produced zero mismatches across78
  observed render states, with265 actual DObj packets withheld,111 local DObjs
  detached, real firing/movement before and after checkpoint and clean exits.
  Proof: `run/mainline-credits-qa/proof-deferred-FOY-256-MAPPING-BARRIER-PASS-1795284283778387233/`.
  Same-DLL feature-off control is in progress. This establishes an invariant
  repair, not yet the root-cause resolution of the intermittent renderer crash.
- Native DObj destruction ABI was corrected independently: both engines read
  a stack bool that the old wrapper omitted. A real 32-bit Wine stub tested
  2000 true/false calls and stack preservation. This repair does not close the
  Foy allocation failure, which still reproduces on the corrected protocol7
  prototype. Borrowing Game-owned trees requires explicit ownership handling.

## User decisions / Nutzerentscheidungen

- Full pinned suite for every player: CoD1, UO, SP Improved1.5, United Fronts1.1beta, YAPr169.
- Up to4 players; host world authority, all players participate in suitable objectives.
- Host-owned saves; no host migration/save distribution.
- Host chooses variants, mission and difficulty; group follows with safe saving/restart.
- Confirmed equipment decision: United Fronts players select their own starting
  equipment from the mod's supported choices. Different roles are planned
  together before mission start; the host does not impose one common kit.
  The shared resource contract must include all chosen kits, readiness and
  before-start validation against the native world-model limit.
- Recommended mainline starts with CoD1 and continues seamlessly into UO, retaining AI improvements.
- Mainline uses SP Improved's UO-engine route; classic profiles and UF remain separate.
- Improved AI belongs to the recommended Coop baseline across the CoD→UO route,
  rather than requiring players to enable an unrelated singleplayer extra.
  Preserve the pinned mod's AI behavior; adapt its single-player assumptions so
  remote players participate. Do not claim that every addon contributes an AI
  upgrade without comparing its actual scripts/data/native patches.
- English default docs, equal German docs, both languages in changelog/release notes.
- Mixed German/English gameplay installations; unlocalized custom content retains original language.
- Windows10/11x64, Linuxx86_64 Wine/Proton; CoD2 experimental, outside completion target.
- Graphical Linux installer plus terminal; full suite mandatory rather than optional extras.
- Native Windows installer plus a two-player smoke per engine variant are now
  recorded (`run/qa-win-native1/`); multi-account Steam remains an open gate.
  A human full-campaign playthrough is explicitly **not** a release gate — it is
  documented as not covered, chapter sampling is the coverage claim.
- Hardware confirmed by the user: only this Linux machine is currently available.
  Windows setup executed through Wine does not close native Windows acceptance.

## Implemented foundation / Umgesetzte Grundlage

- `content/variants.json`: pinned versions, required variants/runtime/overlays and mainline definition.
- `tools/coop_suite.py` + native installer checker: full receipts, hash checks, game-content
  fingerprints independent of localization/GUI-platform files, preparation of guarded runtime profiles.
  Only reviewed language path/hash pairs are exempt from gameplay comparison;
  unknown or modified `localized_*.pk3` files contribute to the fingerprint.
- Protocol7 preflight before assigning slots. Old clients cannot feed gameplay state to new hosts.
  Development suite `0.6.0-dev.2` adds host-authoritative YAP movement/prediction
  rules; older protocol6 runtime proofs below remain explicitly version-bound.
- Same-IP routing correction: SP engine writes literal zero qport; each remote now has its own
  identifier, host resolves collisions and accepts raw datagrams only from allocated matching peers.
- Bounded control packets and atomic animation-fragment assembly (loss/reorder/duplicate tests;
  unfinished pending entries are bounded and evicted rather than starving newly visible actors).
- UO loader loads `plugins/yap/DDRAW.dll` before Coop hooks and checks prologues.
  Upstream requires uppercase basename; YAP stays loaded during core hot reload.
- Local-only reviewed script builders preserve each mod's menu and generate selected mission
  activator adaptations. UF actor-local ammo, mines and mount work is in reviewed transformations.
- UO grenade ownership is derived from proven native owner number+entity pointer, not proximity.
  Fixed-size encoded banks prevent growing one cvar for every entity index.
- Native Linux/Windows launcher GUI, difficulty/map selection and confirmed host-only switching.
  Source supervisor owns the game process, validates installations and coordinates restarts.
- Transactional setup, resumable checked downloads, preservation of personal cfg/saves,
  failed-install restoration and public rollback. Linux graphical setup/AppImage is built.
- Real-client QA adapters for native checkpoint reloads, delayed host startup and
  the pinned Co-op Anything UDP chaos relay (revision recorded in development
  commands). Retries archive results, native runtime and engine logs; stale PASS
  files are not reused. Scripts reject native runtime/snapshot errors explicitly.

## Runtime evidence / Laufzeitnachweise

All game runs used isolated copies. No game DLL, config or save in the live installation was changed.

- CoD1, two real instances: preflight, joined state, real user-command advancement, movement, clean exit PASS.
- CoD1, four real instances behind oneIP: independently controlled slots1/2/3, movement and clean exit PASS
  after the qport correction. Earlier four-player test correctly failed and exposed the bug.
- Delayed-host regression PASS: real joiner started35seconds before the host,
  then exchanged advancing user commands, moved and shut down cleanly.
  Native backward snapshot time had previously disconnected its renderer.
  Waiting joins now stop the independent local world clock; an already advanced
  local world reloads normally before attaching to older host snapshots.
  Evidence: `run/qa-cod1/result.json`, pinned runtime in its provenance.
- SP Improved + YAP + Coop: two real instances connected, snapshots and animation clocks advanced.
- United Fronts + YAP + generated overlays: two real instances, clocks, movement and clean exit PASS.
- UF mechanics fixture: separate binocular ammo bookkeeping and distinct native mount entities PASS.
  Deliberately restoring shared bookkeeping produces an actual FAIL; detector negative-control PASS.
- UF real remote grenade/mine PASS: native projectile ownership, normal placement
  without moving the host, normal pickup/ammunition restoration, a second mine's
  normal proximity detonation and actual enemy health loss. Shared AI melee now
  recognizes a remote player's stance instead of reading an AI-only field.
  Positive proof: `run/uf-script-qa/`; separate shared-stockpile negative-control
  proof: `run/uf-negative-qa/`. Mine damage to an enemy alone is not proof that AI
  independently targets and damages a remote player; that has a separate observer.
- Autonomous hostile AI→remote damage PASS: an existing enemy was positioned
  near the actual remote, farther from the host. No target/enemy/goal/accuracy
  assignments or artificial damage calls were made. Native AI chose that remote,
  and the observer verified a real damage notification from that exact enemy
  plus remote health loss. Two-client smoke and clean shutdown also passed.
  Evidence: `run/uf-ai-qa/history/1795267034608368616/`, core
  `90c2e8eb1aad20ee594687de0afbe749ec812aaa77ac14d6ed839cb1742128d7`.
  This proves that observation only. Subsequent script inspection found scripted
  one-health actors in the initial Pathfinder scene, so it is not sufficient
  evidence for ordinary healthy combat AI. A separate Brecourt test with an
  existing healthy enemy, visible targetable remote and hidden host did not
  acquire or damage the remote in fifteen game seconds. Native sentient/target
  enumeration and line-of-sight diagnosis established that native AI actually
  iterates all sentients. A later controlled Brecourt run with a verified clear
  trace reached genuine remote acquisition and damage; see the newer proof below.
  No target or accuracy assignments were used to force either result.
- Shared native scripted-film→world reload PASS on core
  `8c5f8ead031644ed4959e0e3193a76769276e72d09e6f2f128dc31b773d34026`:
  both actual UO-engine players played `cod_end.roq`, remote playback ACK arrived,
  both reached natural film end, normal host map loading rejoined both worlds,
  real remote movement/stable observation/clean exit passed. The first test
  exposed stale animation-tree cleanup after the native film had cleared the
  world; the fix forgets the freed world and suspends its state application while
  retaining party controls. Archived evidence:
  `run/uf-script-qa/history/1795269816358340004/`.
- Frozen source-supervisor group restart PASS: CoD1/training→SP Improved/pathfinder,
  both actual processes restarted, host wrote its checkpoint, both engines reported
  requested difficulty2, actual remote commands advanced, both supervisors resumed,
  clean shutdown. An added unreceipted PK3 correctly cancelled preparation while
  both players remained active. `run/switch-real-qa/result.json` records frozen tool
  hashes and core `c24a9b1d…8286194`; it is not proof for later rebuilt binaries.
- Natural original CoD credits→UO continuation PASS with two real instances on
  core `12562819b50e6ff5383680df43203c17db11e983c43b6dad3e41debbe225bdc9`:
  normal credits completion, original victory Continue action, both clients on
  `bastogne1`, rejoin, readiness-gated mission start, original Jeep introduction,
  real remote movement, stable observation and clean shutdown. Credits used4x
  engine timescale, then returned to1x; transition took99.383wall seconds.
  Evidence: `run/mainline-credits-qa/`. This is a targeted transition test, not
  a full Berlin mission or complete campaign playthrough.
- Native Windows setup executed under Wine on a3.6GB game copy; native and Python receipt checks PASS.
  All8 existing personal cfg/save files retained identical hashes. This is not native Windows hardware QA.
- Native/Python receipt interoperability, same-size corruption, eWeapons JSON, rollback and lowercase
  paths tested. Python unit tests and native protocol/fragment tests run from development commands.
- Installation sealing now prepares its initial runtime profile from the same
  freshly hashed receipt, avoiding repeated full reads in one setup operation.
  Independent check/prepare/launch still hash content again; no timestamp cache.

Evidence is under ignored `run/` directories; exact current binaries and each run's scope are in
its `provenance.json`/`result.json`. Do not attribute an older run to a later rebuilt DLL.

### Latest regression results / Aktuelle Regressionstests

- Core `19470452cdbebf4fea70eb1c5e438a2a43d03c759cc5c4b831cc217699d74641`:
  three and five consecutive real UO checkpoint reloads PASS, with two actual
  players reconnecting and advancing snapshots after every reload. CoD1 also
  passed three reloads (`run/qa-checkpoint/result.json`). These tests exposed
  and fixed absent reliable buffers for saved remotes, server-time rollback,
  deferred same-map loads and the secondary cgame server-simulation syscall.
- Core `1de73345e5efe9e6e2634ce481ebe057073d261e5c2c738a49ee3622abc25870`:
  four-player CoD1 smoke PASS with three independent remote movements,
  advancing commands, stable observation and clean shutdown (`run/qa-cod1-four/`).
- Core `84790c2fcba9ef35dab13a7be12dcfcc6d1db2e7fa0a331540eff8c4fc110b6a`:
  two-player real Co-op Anything `bad_wifi` relay smoke PASS
  (`run/qa-chaos/history/1795273945569903274/`).
  Preserved scheduling logs show 86/1393 client-to-server and 254/5746
  server-to-client packets dropped, plus duplication and scheduled reordering.
  Exact log hash/counts are in `network-summary.json`; this is not Steam or
  impaired checkpoint/map-transition certification.
- A later mainline retry reached UO and accepted real remote input but correctly
  failed its error gate: game DLL reload at the same address lost the GetEnt
  hook. Core `8cbe87c19949988dacfb87030a12584e3be4179c5b88839961d6d38713cf0d4d`
  rearms fresh native prologues and reports failed native world attachment
  instead of silently retrying a half-attached world. Its targeted retest PASS:
  both players saw progressing original credits, naturally reached Bastogne
  after 137.475 seconds, completed the opening scene, accepted real remote
  input and shut down cleanly. Native script/asset/clock error count was zero.
  The initial expected party size was one and grew from the actual joining
  player, rather than a test-only forced party size. Evidence:
  `run/mainline-credits-qa/{result.json,mainline-probe.json}` and both-player
  early/middle/late captures under `credits-captures/1795272560008934078/`.
- The same `8cbe87c1` core also passed the complete targeted movie regression:
  actual native playback on both players, playing acknowledgement, natural end,
  regular host world reload, reconnection, real remote input, stable observation
  and clean shutdown. `run/qa-movie-final/{movie-probe.json,result.json}` preserve
  this newer result separately from the older film proof.
- Current Python suite: 111 cases, PASS with nine environment-dependent skips
  (the opt-in native Wine identity/checker cases).
  Separate native Wine identity/CryptoAPI tests passed; no native Windows game
  test is implied. Final artifact hashes remain pending source freeze.
- Pinned `19470452` core with the reviewed thirteen-model UF early-precache
  overlay: healthy Brecourt enemy 129 independently acquired actual remote 1
  and dealt 43 native damage (600 to 557 health). Read-only GSC line-of-sight
  and external native process reads confirmed the remote's valid sentient/team,
  visible perception record, actual enemy pointer and actor state transition.
  No target/goal/flags/accuracy or artificial damage assignment was used. The
  prior negative remains preserved; this proves one controlled ordinary combat
  case rather than all enemies or missions. Exact DLLs, QA overlays, native
  read-only helper source/binary, observations and fresh images are archived in
  `run/uf-script-qa/history/1795273220045343268/`; the prior healthy negative
  remains under `1795272974986328327/`.
- Core `6cbb0f969b46357067bf05c8f02801f3206367feeaf44071592c48038c0a069d`:
  explicit leave now correctly reduces the agreed party from two to one; clock
  resync and timeout departures keep reserved participants. The real party
  regression then exposed a separate host-only startup race: a normal UI action
  fired before native UI settled, native pause returned and the world remained
  at 300 ms. The test correctly FAILed its next-mission gate. Evidence:
  `run/qa-party-final/history/1795274057785701111/`.
  Core `a1bbd793a7102a34bd8c1e559ea639e5734d997726c1fa68840b09a204e19fc2`
  adds stable native readiness and bounded startup retry. Its first repeat
  completed departure, host-only start and real rejoin/input but the final error
  oracle counted the intentional native `ERROR: Getrennt` notice as an unexpected
  disconnect. The probe now acknowledges exactly one observed notice after its
  own explicit leave command, with an empty pre-departure error baseline. All
  other errors and second disconnects still fail. Full repeat PASS on `a1bbd793`:
  explicit leave, normal host-only next mission start, real rejoin, 221.7 units
  of actual remote input, stable observation and clean exits. Exact evidence:
  `run/qa-party-final/{party-probe.json,result.json}`.
- The same `a1bbd793` core passed the natural two-player credits→Bastogne route
  again in 97.009 seconds, with both credit displays progressing, normal opening
  scene release, real remote input, zero unexpected native errors and clean exits.
  Immutable proof: `run/mainline-credits-qa/proof-a1bb-PASS/`.
- Core `6cbb0f96` also passed two real checkpoint reloads through the actual
  Co-op Anything `bad_wifi` relay, including advancing peer commands after each,
  real movement and clean shutdown (`run/qa-chaos/`). Its scheduling log records
  184/3079 client-to-server and 238/5412 server-to-client drops, duplication and
  reordered schedules. This tests that particular impaired route; exhaustive
  delayed old-world packets and deliberate loss of every reload control remain open.

## Historical acceptance checklist / Historische Abnahmeliste

The launch and connection statuses for 0.6.4 are in the release section above. /
Der Stand zu Start und Verbindung für 0.6.4 steht oben im Release-Abschnitt.

This development change is NOT a full-campaign certification. A human full
playthrough is not required for the release: per-chapter sampling plus one smoke
test per variant and platform is the coverage claim. Required remaining proof
includes:

- Chapter samples for every campaign, plus the two-player native Windows smoke
  for United Fronts (CoD 1, UO and SP Improved are recorded).
- Safe group campaign changes with both real processes restarting/rejoining and failure/cancel recovery.
- UF complete terrain-dependent MG use and artillery/airstrike damage.
- All mission objectives/interactions, vehicles, checkpoint/save-load stress and rejoin scenarios.
- Complete real-client network impairment/recovery coverage, including delayed
  old-world packets across checkpoint/map changes. Relay startup alone is not a
  successful gameplay/network test. Initial parent setup attempts were interrupted
  or hit Wine-prefix initialization timeout under concurrent disk load; those
  results remain preserved and are not gameplay PASS evidence.
- Healthy combat AI acquisition, broad NPC/mission coverage and comparative AI
  behavior. The earlier scripted-scene observation is insufficient for this gate;
  static increased ally bravery is not a hit-rate test.
- Film playback and natural completion have targeted runtime proof. Full campaign
  movie/mission coverage and impaired-network delayed-packet behavior remain open.
- The first network handshake must survive blocking cold map loads. A new timer
  resets after a long engine-poll gap; unit cases cover active timeout, a blocked
  load and tick wrap. The original cold-load failure is preserved in AI/movie QA.
- Reproduction/stress verification of upstream UO issue1 `MT_AllocIndex: failed allocation of9206 bytes`.
  Do not add a second free to ordinary UO XAnimFreeTree: native code already calls MT_FreeIndex.
- Actual Windows10/11 hardware, mixed-OS peers, and Steam across separate accounts.
- Final launcher/AppImage/Windows bundles rebuilt after source freeze, fresh platform-specific payloads,
  QA-only script fixtures excluded, all checksums matched. No stable0.6 release before these gates pass.

## Reproduction / Reproduzieren

Tools and evidence / Werkzeuge und Nachweise:

- Native builds: 32-bit MinGW-w64; Python suite tools; PySide6/PyInstaller for
  graphical installers and launchers. Portable Linux builds use a pinned,
  isolated Ubuntu 22.04 container and inspect every bundled ELF's glibc floor.
- Runtime: real game processes under Wine, owned Xvfb displays and separate
  prefixes, logs/state probes/screenshots, plus exact preserved DLL hashes.
  Source copies and QA scripts are separate from the live game installation.
- Co-op Anything: pinned checkout and actual UDP chaos relay used in the
  successful impaired-network smoke above; procedures are adapted to this
  engine rather than counted as gameplay evidence by themselves.
- Native reverse engineering in this iteration uses the existing notes and
  concrete Capstone/objdump instruction evidence. The available REA 6.4 setup
  expects Ghidra 12.1 while this machine has Ghidra 12.2; do not describe these
  new traces as a successful REA/Ghidra execution. Fixing that tool mismatch
  remains separate from the proven binary findings.

See [development commands](development-0.6.md), [campaign compatibility](campaign-compatibility.md),
[YAP notes](yap-compatibility.md) and [launcher](launcher.md).

### Disk hygiene / Platten-Hygiene (binding / verbindlich)

Each QA run creates a full game copy under `run/<tag>/` (host, join1..3,
prefix, runtime). `run/` is gitignored throwaway material, but it grew to
~600 GB and filled the 916 GB volume once. Rules:

- Before every build or QA run: `df -h /mnt/intern-1tb` and
  `home-cleanup --cod-status`. Below 60 GB free: no new run; clean up first.
  Below 20 GB free: emergency prune of old families.
- After every run, in the same session: copy `result.json`, `provenance.json`,
  `*.log`, `tree-watch.json` and `*-proof.json` to `run/<tag>/evidence/`, then
  delete `run/<tag>/{host,join1,join2,join3,prefix,runtime}`. `home-cleanup
  --cod-slim` automates this, but it skips runs younger than 12 h, so a fresh
  run needs the manual step.
- Run names use `run/<family><n>` (`qa-noville-m1-union1` … `union7`); the
  prune groups by the numeric suffix.
- Never delete while a Wine/Xvfb/QA process is active.
- Do not touch `run/<tag>/evidence/`, documented `run/<name>` evidence,
  `run/prepared9-uo/{host-en,joiner-de}`, `game/`, `build/` or `third_party/`
  without asking.

Build/runtime tools are under `tools/`; the source tree has no checked-in game assets.
Use a fresh `tools/stage_suite.py` output after modifying any locked runtime/source files.
For a canonical complete distribution, include base files rather than assuming unrelated starting
installations have identical gameplay PK3s. Never merge Windows/Linux Qt `_internal` trees.
