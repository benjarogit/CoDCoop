# CoDCoop 0.6.4 release readiness / Release-Reife

**Interim assessment / Zwischenstand · 2026-11-30**

Candidate 31 is the current local package baseline. Both installers were
rebuilt and the archives verified. Command-line installer lifecycle
checks passed on Windows and Linux, as did updating from published
v0.6.3 and rolling back. All four local Windows/Linux host–guest pairings passed over direct UDP,
including four players in the Linux-only run. Candidate 31 also passed the
45-minute soak, the original CoD credits-to-Bastogne and mixed UO
credits-to-United-Fronts transitions, the corrected nameplate checks on
both platforms, the Linux checkpoint save/reload, both guided first-use
flows, the packaged Linux launcher-to-play path and the packaged skip
preliminary check path. The last local release tag is `v0.6.3`. /

Kandidat 31 ist der aktuelle lokale Paketstand. Beide Installer wurden
neu gebaut und die Archive geprüft. Unter Windows und Linux bestanden die
Installationsprüfungen per Kommandozeile, das Update von der veröffentlichten
v0.6.3 und dessen Rücknahme. Alle vier lokalen Windows-/Linux-Paarungen über
direktes UDP bestanden. Am reinen Linux-Lauf nahmen vier Spieler teil.
Kandidat 31 bestand außerdem den 45-Minuten-Dauertest, die Übergänge vom
CoD-Abspann nach Bastogne und vom UO-Abspann zum United-Fronts-Intro, die
korrigierten Namensanzeigen auf beiden Plattformen, Speichern und Laden
des Linux-Checkpoints, beide geführten Erstinstallationen, den Weg vom
gepackten Linux-Launcher ins Spiel und den Weg mit übersprungener
Vorprüfung. Der letzte lokale Release-Tag ist `v0.6.3`.

[Candidate 31 artifacts / Artefakte von Kandidat 31](evidence/qa-mainline064-run31/evidence/candidate-artifact-inventory31.json) ·
[Installer rebuild / Installer-Neubau](evidence/qa-mainline064-run31/evidence/installer-rebuild.json) ·
[Local platform matrix / Lokale Plattformmatrix](evidence/qa-mainline064-run31/evidence/local-platform-matrix31.json) ·
[Linux upgrade / Linux-Update](evidence/qa-mainline064-run31/evidence/linux-upgrade-063/result.json) ·
[Windows upgrade / Windows-Update](evidence/qa-mainline064-run31/evidence/windows-upgrade-063/result.json)


## Publication status / Veröffentlichungsstatus

Pull request #1 merged to `master` as `ae983ff6`. The master development gates
passed in all four jobs, GitHub Pages was enabled with `build_type: workflow`,
the site is live at https://benjarogit.github.io/CoDCoop/, and the deploy smoke
test passed. Orqen PR #21 merged as `4e722307` and the pinned snapshot is
installed; the installed adapter recognizes this checkout with no missing
inputs.

The `v0.6.4` tag and GitHub release are published with the tested candidate 31
packages and their `SHA256SUMS`. The distribution question is decided and
recorded in [licenses and distribution](provenance-0.6.4.md). The live site
therefore shows the published release and its download links.

Two criteria are still not verified and stay documented: criterion 3 (external
and physical connection matrix) and the complete campaign playthrough on
physical hardware. The published packages are the acceptance-tested candidate
31 artefacts built from `aaca7ff9`; `master` carries later Windows path
hardening from the hosted-CI triage, which is covered by the native probe and
CI but ships with the next build. /

Pull Request #1 wurde als `ae983ff6` nach `master` gemerged. Die
Master-Entwicklungsprüfungen bestanden in allen vier Jobs, GitHub Pages wurde
mit `build_type: workflow` aktiviert, die Seite ist unter
https://benjarogit.github.io/CoDCoop/ live, und der Deploy-Smoke-Test bestand.
Orqen PR #21 wurde als `4e722307` gemerged und der gepinnte Snapshot
installiert; der installierte Adapter erkennt diesen Checkout ohne fehlende
Eingaben.

Der Tag `v0.6.4` und das GitHub-Release sind mit den getesteten Paketen von
Kandidat 31 und den zugehörigen `SHA256SUMS` veröffentlicht. Die Weitergabe ist
entschieden und in [Lizenzen und Weitergabe](provenance-0.6.4.md) festgehalten.
Die Seite zeigt daher das veröffentlichte Release und seine Download-Verweise.

Zwei Kriterien sind weiterhin nicht geprüft und bleiben dokumentiert: Kriterium 3
(externe und physische Verbindungsmatrix) und der vollständige
Kampagnendurchlauf auf physischer Hardware. Die veröffentlichten Pakete sind die
abnahmeprüften Dateien von Kandidat 31 aus `aaca7ff9`; `master` enthält die
spätere Windows-Pfadhärtung aus der Triage der gehosteten CI, die durch die
native Probe und CI belegt ist, aber erst mit dem nächsten Build ausgeliefert
wird.

## Hosted CI at the candidate revision / Gehostete CI am Kandidatenstand

The site workflow passed on pull request #1 at `release/0.6.4-site-automation`:
build and site check took 19 seconds, and the deploy job stayed skipped on a
pull request by design. [Pages run / Pages-Lauf](https://github.com/benjarogit/CoDCoop/actions/runs/46394311683)

The development gates ran on the same revision and are red on Windows. Ubuntu
tools and engine-build passed. `tools (windows-2022)` reported 8 failures and 2
errors out of 463 tests, and `native-checker-windows` reported 13 failures out of
14. [Development gates / Entwicklungsprüfungen](https://github.com/benjarogit/CoDCoop/actions/runs/46394311586)

- `tools (windows-2022)`: `test_coop_suite.SuiteTest.test_quick_check_only_rehashes_content_with_a_changed_stamp`,
  `test_launch_verification_can_abort_during_a_content_hash`,
  `test_installer_suite.InstallerTests.test_uninstall_checks_both_updates_and_restores_original_files`,
  `test_uninstall_rejects_edits_between_updates_before_removing_files`,
  `test_uninstall_recovers_files_after_a_restore_error`,
  `test_each_completed_transaction_records_before_and_after_digests`,
  `test_rollback_removes_only_the_managed_application_icon` for `managed` and
  `custom` icons, `test_coop_session.SessionTests.test_proton_runner_archives_only_the_selected_engine_marker`
  and `test_windows_start_archives_only_a_stale_engine_marker`.
- `native-checker-windows`: the native rollback probe returned exit 1 for `record`
  in the shared fixture, so 13 of 14 rollback tests fail during setup.

**The second hosted run at `1ff9e20f` is green.** All four jobs passed:
`engine-build` in 1m41s, `tools (ubuntu-24.04)` in 1m5s, `tools (windows-2022)`
in 2m10s, and `native-checker-windows` in 31s, which now includes all 14 public
rollback tests. The Pages workflow passed and kept `deploy` skipped on the pull
request as designed.
[Green development gates / Grüne Entwicklungsprüfungen](https://github.com/benjarogit/CoDCoop/actions/runs/46399940493) ·
[Pages run / Pages-Lauf](https://github.com/benjarogit/CoDCoop/actions/runs/46399952829)

Triage of the ten Windows failures and the native probe is complete. The
involved files were identical to `d45b237d` and only this branch's hosted run
executed them on Windows. They split into two real product defects, two
Windows path-identity defects, and two test assumptions:

- **Backup identifier collision (product defect).** Windows reports
  `time.time_ns()` in about 15.6 ms steps. Two transactions created in one tick
  received the same backup directory, so a repair overwrote the previous
  journal and a failing uninstall could not restore a newly added file.
  `InstallTransaction` now takes a strictly increasing stamp
  (`transaction_stamp`). Fixes
  `test_each_completed_transaction_records_before_and_after_digests`,
  `test_uninstall_recovers_files_after_a_restore_error` and
  `test_uninstall_rejects_edits_between_updates_before_removing_files`.
- **Short root versus canonical root (product defect).** The native rollback
  compared the canonical long root from `BackupRoot` with a path built from the
  caller's 8.3 short spelling and rejected it as outside the installation, so
  `record` exited 1. `BackupRelative` now expands short components with
  `GetLongPathNameW`. Fixes all 13 `native-checker-windows` setup failures.
- **Desktop entry path identity (product hardening).** The menu entry stored
  whatever spelling the caller used. A later rollback with a resolved path no
  longer matched its own entry and left the menu behind. The entry now records
  `Path(game).resolve()`. Fixes
  `test_uninstall_checks_both_updates_and_restores_original_files` and
  `test_rollback_removes_only_the_managed_application_icon` for `managed` and
  `custom` icons.
- **Engine marker path identity (product hardening).** `archive_exit_marker`
  compared the command's parent with the resolved game path, so a short caller
  spelling found no engine and skipped the marker. It now resolves the parent.
  Fixes `test_proton_runner_archives_only_the_selected_engine_marker` and
  `test_windows_start_archives_only_a_stale_engine_marker`.
- **Test assumption (test fix).** `SuiteTest` used the unexpanded temporary
  directory as `self.game`, while the suite resolves paths. Setup now resolves
  it. Fixes `test_quick_check_only_rehashes_content_with_a_changed_stamp` and
  `test_launch_verification_can_abort_during_a_content_hash`.

Verification: the full local suite reports 472 passes and 55 skips. The native
probe was cross-compiled with `i686-w64-mingw32-g++` and run under Wine: 14 of
14 public rollback tests pass, including `record` through an 8.3 short path and
rollback through the long path. The retirement probe compiles and its 9 tests
pass under Wine. The green hosted run at `1ff9e20f` confirms the Windows matrix
for these fixes. /

**Der zweite gehostete Lauf bei `1ff9e20f` ist grün.** Alle vier Jobs bestanden:
`engine-build` in 1m41s, `tools (ubuntu-24.04)` in 1m5s, `tools (windows-2022)`
in 2m10s und `native-checker-windows` in 31s, der jetzt alle 14 Tests der
öffentlichen Rücknahme enthält. Die Website-Prüfung bestand und ließ `deploy`
im Pull Request wie vorgesehen übersprungen.

Die Triage der zehn Windows-Fehlschläge und der native Probe ist abgeschlossen.
Die beteiligten Dateien waren identisch zu `d45b237d`; nur der gehostete Lauf
dieses Branches führte sie unter Windows aus. Sie teilen sich in zwei echte
Produktfehler, zwei Windows-Pfadidentitätsfehler und zwei Testannahmen:

- **Kollision der Sicherungskennung (Produktfehler).** Windows meldet
  `time.time_ns()` in Schritten von rund 15,6 ms. Zwei Transaktionen im selben
  Takt erhielten dasselbe Sicherungsverzeichnis; eine Reparatur überschrieb das
  vorherige Journal, und eine scheiternde Deinstallation konnte eine neu
  angelegte Datei nicht wiederherstellen. `InstallTransaction` verwendet jetzt
  einen streng steigenden Zeitstempel (`transaction_stamp`). Behebt
  `test_each_completed_transaction_records_before_and_after_digests`,
  `test_uninstall_recovers_files_after_a_restore_error` und
  `test_uninstall_rejects_edits_between_updates_before_removing_files`.
- **Kurzer Wurzelpfad gegen kanonischen Wurzelpfad (Produktfehler).** Die native
  Rücknahme verglich die kanonische lange Wurzel aus `BackupRoot` mit einem
  Pfad aus der 8.3-Kurzschreibweise des Aufrufers und verwarf ihn als außerhalb
  der Installation; `record` endete mit Exit 1. `BackupRelative` erweitert
  kurze Bestandteile jetzt mit `GetLongPathNameW`. Behebt alle 13
  Einrichtungsfehler von `native-checker-windows`.
- **Pfadidentität des Menüeintrags (Produkthärtung).** Der Menüeintrag
  speicherte die Schreibweise des Aufrufers. Eine spätere Rücknahme mit
  aufgelöstem Pfad erkannte den eigenen Eintrag nicht mehr und ließ das Menü
  stehen. Der Eintrag speichert jetzt `Path(game).resolve()`. Behebt
  `test_uninstall_checks_both_updates_and_restores_original_files` und
  `test_rollback_removes_only_the_managed_application_icon` für `managed` und
  `custom`.
- **Pfadidentität der Engine-Markierung (Produkthärtung).**
  `archive_exit_marker` verglich das Elternverzeichnis des Befehls mit dem
  aufgelösten Spielpfad; eine kurze Schreibweise fand keine Engine und
  übersprang die Markierung. Jetzt wird das Elternverzeichnis aufgelöst.
  Behebt `test_proton_runner_archives_only_the_selected_engine_marker` und
  `test_windows_start_archives_only_a_stale_engine_marker`.
- **Testannahme (Testkorrektur).** `SuiteTest` verwendete das nicht erweiterte
  temporäre Verzeichnis als `self.game`, während die Suite Pfade auflöst. Der
  Aufbau löst es jetzt auf. Behebt
  `test_quick_check_only_rehashes_content_with_a_changed_stamp` und
  `test_launch_verification_can_abort_during_a_content_hash`.

Nachweis: Die vollständige lokale Suite meldet 472 bestandene und 55
übersprungene Tests. Die native Probe wurde mit `i686-w64-mingw32-g++`
gekreuzt übersetzt und unter Wine ausgeführt: Alle 14 Tests der öffentlichen
Rücknahme bestehen, einschließlich `record` über einen 8.3-Kurznpfad und
Rücknahme über den langen Pfad. Die Retirement-Probe kompiliert, ihre 9 Tests
bestehen unter Wine. Der grüne gehostete Lauf bei `1ff9e20f` bestätigt die
Windows-Matrix für diese Korrekturen.

## Product and changes / Produkt und Änderungen

- The default campaign runs SP Improved, United Offensive and United Fronts. The launcher can detect the host's active campaign chapter on IP joins and supervise relaunches. / Standardmäßig läuft die Folge SP Improved, United Offensive und United Fronts. Der Launcher erkennt beim IP-Beitritt den aktuellen Kampagnenabschnitt und begleitet den Neustart.
- Setup supports install, update, repair and uninstall with recorded file history. The launcher can skip the preliminary check, reuse valid verification and perform the required checks when needed. / Das Setup unterstützt Installation, Update, Reparatur und Deinstallation mit aufgezeichnetem Dateiverlauf. Der Launcher kann die Vorprüfung überspringen, gültige Prüfergebnisse übernehmen und notwendige Prüfungen bei Bedarf durchführen.
- Host and join controls show the steps for LAN, Tailscale, public IPv4 and Steam. Copied IP endpoints include the port. The game places common connection notices inside the co-op UI and the lobby identifies the host. / Die Bedienung für Hosten und Beitreten zeigt die Schritte für LAN, Tailscale, öffentliche IPv4 und Steam. Kopierte IP-Adressen enthalten den Port. Das Spiel zeigt gängige Verbindungsmeldungen im Koop-Bereich und kennzeichnet den Host in der Lobby.
- Setup and launcher layout changes cover compact displays and high scaling. Linux supports saved custom UO resolutions in windowed and fullscreen mode. Candidate 31 setup passed the closed resolution selector scroll test. The pinned YAP change handles absolute tablet input in Windows and retains relative mouse input. / Setup und Launcher wurden für kleine Fenster und hohe Skalierung angepasst. Unter Linux sind gespeicherte benutzerdefinierte UO-Auflösungen im Fenster und im Vollbild nutzbar. Das Setup von Kandidat 31 bestand den Scrolltest am geschlossenen Auflösungsfeld. Der verwendete YAP-Stand verarbeitet absolute Tabletteingabe und weiterhin relative Mausbewegungen.
- The game labels visible human teammates and stores each player's display preference. If the local Steam name cannot be displayed in the game font, the game uses the configured player name. The Steam host list can show a generic Host label when a remote host name cannot be displayed. Earlier tests saw `Jäger` and `François` in the lobby and in a mission under Wine. The complete supported character set, live Steam identities and final-package rendering on both OSes still need acceptance. / Das Spiel zeigt Namen sichtbarer menschlicher Mitspieler an und speichert die Einstellung pro Spieler. Kann die Spielschrift den eigenen Steam-Namen nicht darstellen, verwendet das Spiel den eingestellten Spielernamen. Für einen fremden Host mit nicht darstellbarem Namen kann in der Steam-Hostliste die Bezeichnung „Host“ erscheinen. Frühere Wine-Tests zeigten die beiden Namen in Lobby und Mission. Der unterstützte Zeichensatz, echte Steam-Identitäten und die Darstellung der Endpakete auf beiden Plattformen sind noch abzunehmen. [Lobby names](evidence/qa-mainline064-run20/evidence/steam-name-stub/result.json) · [Host view](evidence/qa-mainline064-run20/evidence/nameplate-visual/host-name.jpg) · [Guest view](evidence/qa-mainline064-run20/evidence/nameplate-visual/guest-restored.jpg)
- The release notes list the model-path join fix and larger United Fronts game memory pool. The bilingual changelog records changes and known limits. / Die Versionshinweise führen den Beitrittsfix für Modellpfade und den größeren Speicherpool für United Fronts auf. Das zweisprachige Änderungsprotokoll erfasst Änderungen und bekannte Grenzen. [Release notes](release-0.6.4.md) · [Changelog](../CHANGELOG.md) · [Campaign compatibility](campaign-compatibility.md) · [In-mission names, candidate 20](evidence/qa-mainline064-run20/evidence/nameplate-local/result.json)

## Runtime and transport / Laufzeit und Verbindungen

Host → guest / Host → Gast

- **Windows → Windows.** Candidate 31 passed a two-player run on United Fronts `grave` with two native processes in the same Windows 11 QEMU guest via loopback UDP. Both games became ready and exited normally. The test installation was removed. / Kandidat 31 bestand den Zwei-Spieler-Lauf in United Fronts auf `grave`. Zwei native Spielprozesse in derselben Windows-11-VM waren über Loopback-UDP verbunden. Beide Spiele wurden bereit und endeten regulär. Die Testinstallation wurde entfernt. [Candidate 31 Windows pair / Windows-Paar](evidence/qa-mainline064-run31/evidence/windows-local-pair-run2/result.json)
- **Linux → Linux.** Candidate 31 passed United Offensive Training with four packaged Linux/Wine instances over loopback UDP. Each guest retained a distinct slot and received game updates. The four processes exited normally and the fixtures were removed. Candidate 31 also saved a host checkpoint in UO Training, reloaded it and had the guest rejoin the restored session; both games exited normally and the fixture was removed. / Kandidat 31 bestand die UO-Trainingsmission mit vier installierten Linux-/Wine-Instanzen über Loopback-UDP. Jeder Gast behielt einen eigenen Slot und empfing Spielzustände. Die vier Prozesse endeten regulär und die Testinstallationen wurden entfernt. Kandidat 31 speicherte außerdem einen Host-Checkpoint in UO Training, lud ihn erneut und der Gast trat der wiederhergestellten Sitzung wieder bei; beide Spiele endeten regulär und die Testinstallation wurde entfernt. [Candidate 31 four-player run / Vier-Spieler-Lauf](evidence/qa-mainline064-run31/evidence/installed-four-player/result.json) · [Candidate 31 checkpoint / Checkpoint in Kandidat 31](evidence/qa-mainline064-run31/evidence/installed-checkpoint/result.json)
- **Windows → Linux.** Candidate 31 passed the installed guest's automatic chapter detection and join in United Fronts `grave` in 56.1 seconds over QEMU loopback UDP forwarding. The candidate 27 Windows 11 QEMU host also used local UDP forwarding. The Linux guest switched to the host's United Fronts chapter and joined `grave`. Candidate 31 passed the natural UO credits-to-United Fronts Intro handoff over local QEMU UDP forwarding. The test started on the credits map and the host reported the end of the credits after 621.0 seconds. Both workers restarted in 5.3 seconds and both players were ready in the United Fronts Intro after 24.2 seconds; all four game processes exited normally and the fixtures were removed. / Kandidat 31 bestand die automatische Abschnittserkennung und den Beitritt des installierten Gasts in United Fronts auf `grave` nach 56,1 Sekunden über QEMU-Loopback-UDP-Weiterleitung. Der Windows-11-VM-Host aus Kandidat 27 nutzte ebenfalls lokale UDP-Weiterleitung. Der Linux-Gast wechselte zum Abschnitt des Hosts und trat United Fronts auf `grave` bei. Kandidat 31 bestand den automatischen Übergang vom UO-Abspann zum United-Fronts-Intro über lokale QEMU-UDP-Weiterleitung. Der Test startete auf der Abspannkarte; der Host meldete das Ende des Abspanns nach 621,0 Sekunden. Beide Prozesse starteten in 5,3 Sekunden neu und beide Spieler waren nach 24,2 Sekunden im United-Fronts-Intro bereit. Alle vier Spielprozesse endeten regulär und die Testinstallationen wurden entfernt. [Candidate 31 late join / Beitritt in Kandidat 31](evidence/qa-mainline064-run31/evidence/windows-host-late-join/mixed-package-late-join.json) · [Late join](evidence/qa-mainline064-run27/evidence/windows-host-late-join/mixed-package-late-join.json) · [Candidate 31 credits handoff / Abspannübergang in Kandidat 31](evidence/qa-mainline064-run31/evidence/windows-host-credits/mixed-credits-reconnect.json)
- **Linux → Windows.** The candidate 31 Windows guest used QEMU NAT, switched to the host's United Fronts chapter and joined `kuban1`. Both players were ready after 56.6 seconds. / Der Windows-Gast aus Kandidat 31 nutzte QEMU-NAT, wechselte zum Abschnitt des Hosts und trat United Fronts auf `kuban1` bei. Beide Spieler waren nach 56,6 Sekunden bereit. [Late join / Beitritt](evidence/qa-mainline064-run31/evidence/late-join-mixed/mixed-package-late-join.json)
- **Lobby and simulated WAN / Lobby und simuliertes WAN.** The in-game lobby under Linux/Wine returned to two members after the abruptly stopped guest restarted and rejoined. A separate isolated routing test passed UDP forwarding and firewall behavior, interruption and rejoin. / Die Lobby unter Linux/Wine meldete nach Neustart und Wiederbeitritt des abrupt beendeten Gasts wieder zwei Teilnehmer. Ein isolierter Routingtest bestand UDP-Weiterleitung und Firewall-Verhalten sowie Unterbrechung und Wiederbeitritt. [Candidate 27 native matrix](evidence/qa-mainline064-run27/evidence/native-acceptance.json)
- **Physical LAN, Tailscale, direct public IPv4 and Steam / Physisches LAN, Tailscale, direkte öffentliche IPv4 und Steam.** External preview results cover mixed Tailscale, Steam ID, Friends and invitations with a running guest game. Final-package checks across physical networks, direct public IPv4 and a cold Steam invite remain open. The last preflight lacked a verified independent second Internet route. / Frühere Vorschauen decken Tailscale, Steam-ID, Freundesliste und Einladungen bei offenem Gastspiel in gemischten Paarungen ab. Abnahmen mit den Endpaketen über physische Netze, direkte öffentliche IPv4 und eine Steam-Einladung bei geschlossenem Gastspiel stehen aus. Bei der letzten Vorprüfung war kein unabhängiger zweiter Internetweg nachgewiesen. [Connection matrix](HANDOFF-0.6.md) · [Candidate 31 external preflight](evidence/qa-mainline064-run31/evidence/external-connectivity-preflight.json)
- **Stability / Stabilität.** Candidate 31 passed the 45-minute local UO Training session under Linux/Wine. Both game clocks advanced across all 270 samples and the guest held the same slot. Both games exited normally and the test environment was removed. Full campaign and broader stability coverage remain open. / Kandidat 31 bestand den lokalen 45-Minuten-Lauf in UO Training unter Linux/Wine. Beide Spielzustände liefen über alle 270 Stichproben weiter und der Gast behielt seinen Slot. Beide Spiele endeten regulär und die Testumgebung wurde entfernt. Der Gesamtdurchlauf und die breitere Stabilitätsabnahme stehen aus. [Candidate 31 soak / Dauertest von Kandidat 31](evidence/qa-mainline064-run31/evidence/installed-session-soak/result.json)

### External connection acceptance / Externe Verbindungsabnahme

- **LAN.** Preview evidence covers private IPv4 with Linux hosting and the Windows VM joining a mission. The physical LAN retest needs two machines on one network, with both host roles. / Die Vorschau belegt den Beitritt der Windows-VM in eine Mission beim Linux-Host über private IPv4. Der physische LAN-Nachtest braucht zwei Rechner im gleichen Netz und beide Host-Rollen.
- **Lobby.** Both mixed preview directions reached a two-player lobby before Pathfinder and the guest followed the mission start. Repeat the sequence with the release packages and observe the guest's slot on rejoin. / Beide gemischten Vorschau-Richtungen erreichten vor Pathfinder eine Lobby mit zwei Spielern. Der Gast folgte dem Missionsstart. Mit den Release-Paketen wiederholen und beim Wiederbeitritt die Zuordnung des Gasts prüfen. [Windows host / Windows-Host](evidence/qa-connect064-run1/evidence/lobby-windows-host-linux-guest.json) · [Linux host / Linux-Host](evidence/qa-connect064-run1/evidence/lobby-linux-host-windows-guest-pass.json)
- **Tailscale.** Preview evidence includes a Windows host using mobile egress and a Linux guest using the wired connection. Repeat on both host roles with the installed launcher using the Tailscale address and complete one fresh device-share acceptance with separate accounts. / Die Vorschau belegt unter anderem einen Windows-Host über Mobilfunk mit einem Linux-Gast am Kabelanschluss. Mit dem installierten Launcher und der Tailscale-Adresse für beide Host-Rollen wiederholen und einmal die Gerätefreigabe mit getrennten Konten von Anfang an durchlaufen. [Preview egress and join / Netze und Beitritt der Vorschau](evidence/qa-connect064-run1/evidence/windows-host-hotspot-tailscale-join.json)
- **Public IPv4 / Öffentliche IPv4.** The address lookup and the isolated UDP routing simulation have separate evidence. Actual game joins from a verified second Internet connection remain open in both host roles. Record the connection method, mission and both game logs. / Adressermittlung und isolierte UDP-Routingsimulation sind separat belegt. Ein Spielbeitritt über einen nachweislich zweiten Internetanschluss steht für beide Host-Rollen aus. Verbindungsweg, Mission und beide Spielprotokolle erfassen. [Candidate 31 lookup / Adressermittlung in Kandidat 31](evidence/qa-mainline064-run31/evidence/packaged-linux-public-ipv4-clipboard31.json) · [Routing simulation / Routingsimulation](evidence/qa-mainline064-run27/evidence/native-acceptance.json)
- **Steam address, friends list and invite with the guest game open / Steam-Adresse, Freundesliste und Einladung bei geöffnetem Gastspiel.** Both mixed host roles passed on the preview. Repeat each path independently with the release packages and two signed-in Steam accounts. A pass requires a mission join on the guest and a second live player on the host. / In der Vorschau bestanden beide gemischten Host-Rollen. Jeden Weg mit den Release-Paketen und zwei angemeldeten Steam-Konten separat wiederholen. Für einen bestandenen Test muss der Gast in der Mission ankommen und der Host zwei Spieler führen. [Preview history / Vorschau-Nachweise](archive/HANDOFF-0.6-acceptance-log.md#connection-acceptance--verbindungsabnahme)
- **Steam with the guest game closed / Steam bei geschlossenem Gastspiel.** The preview captured the Steam Friends list confirmation for launching the closed Windows guest with join parameters for a Linux host. Completing a launch and actually entering the hosted mission is still unverified. Test the friends-list action and invitation separately, with the guest game stopped before each attempt. / Die Vorschau belegt den Steam-Startdialog aus der Freundesliste für den geschlossenen Windows-Gast beim Linux-Host. Der vollständige Start mit Beitritt zur Mission ist noch offen. Freundeslisten-Aktion und Einladung separat prüfen und das Gastspiel vor jedem Versuch beenden. [Preview history / Vorschau-Nachweise](archive/HANDOFF-0.6-acceptance-log.md#connection-acceptance--verbindungsabnahme)

## Packages and verification / Pakete und Nachweise

The local candidate 31 release staging directory contains the
Windows ZIP, Linux AppImage, corresponding CoDUO-YAP source ZIP and
`SHA256SUMS` for those three archives. Their SHA-256 hashes were checked
against the candidate inventory. The Windows setup executable was also
verified inside the Windows ZIP. The staged files remain internal. /

Die lokale Release-Ablage für Kandidat 31 enthält das Windows-ZIP,
das Linux-AppImage, das zugehörige CoDUO-YAP-Quellarchiv und
`SHA256SUMS` für diese drei Archive. Ihre SHA-256-Prüfsummen wurden mit
der Artefaktliste abgeglichen. Die Windows-Setup-Datei wurde zusätzlich
innerhalb des Windows-ZIP geprüft. Die Dateien bleiben intern.

[Release checksum file / Release-Prüfsummendatei](evidence/qa-mainline064-run31/release-assets/SHA256SUMS) ·
[Staging verification / Prüfung der Release-Ablage](evidence/qa-mainline064-run31/evidence/release-assets-staging.json)

Candidate 30 archive hashes / Archivprüfsummen von Kandidat 30

- `CoDUO-YAP-633d5517-source.zip` · `1b4e17af211842bb11290595177f9edb86f2c01030f973854a91d77c3280ac3c`
- `Install-CoD-Coop-Linux-x86_64.AppImage` · `e2a97c8551300083d4413004e30f2cc174ce554dab27aec78e45161e7096a96a`
- `Install-CoD-Coop-Windows-x86_64.zip` · `39aca61e352833d3fe4dff191b516a58f84bcd6c347c67ed398e319c4a0410d3`
- `Install-CoD-Coop.exe` · `7186a3d7cd850f4dab95d43b45ed921e15222d8aba6f52199eed61aacb42fb41`

[Archive verification / Archivprüfung](evidence/qa-mainline064-run30/evidence/integrated-package-result.json) · [Version audit / Versionsabgleich](evidence/qa-mainline064-run30/evidence/version-consistency.json) · [Repeat Linux packaging / Wiederholte Linux-Paketierung](evidence/qa-mainline064-run30/evidence/linux-outer-repack-result.json)

Candidate 28 archive hashes / Archivprüfsummen von Kandidat 28

- `Install-CoD-Coop-Linux-x86_64.AppImage` · `1b523e630c910e0d636134d33a483ea204604a12c507a4c2b8e916750c0e4ba1`
- `Install-CoD-Coop-Windows-x86_64.zip` · `4fdc2607a33fff79b5ceeb5c782cb6cc45351d29c6e5a4c6daed69265b07c13a`
- `Install-CoD-Coop.exe` · `7186a3d7cd850f4dab95d43b45ed921e15222d8aba6f52199eed61aacb42fb41`
- `CoDUO-YAP-633d5517-source.zip` · `1b4e17af211842bb11290595177f9edb86f2c01030f973854a91d77c3280ac3c`

Clean installation, repair and uninstall passed for the candidate 28 Linux package and the byte-identical candidate 27 Windows package. The exact staged runtime inventories match candidate 27 and its Windows and Linux update tests. Setup rebuild and repeat packaging were checked separately. The rebuild matched all 946 checked AppDir entries using the same staged inputs. The release still needs evidence for redistribution of the private package inputs. / Neuinstallation, Reparatur und Deinstallation bestanden unter Linux für Kandidat 28 und unter Windows für das bytegleiche Paket aus Kandidat 27. Die Paketdateilisten entsprechen Kandidat 27 mit seinen Windows- und Linux-Update-Tests. Wiederholter Setup-Build und erneute Verpackung wurden getrennt geprüft. Der Setup-Build ergab mit denselben vorbereiteten Eingaben 946 identische geprüfte AppDir-Einträge. Nachweise zur Weitergabe der privaten Paketeingaben stehen aus. [Package evidence](evidence/qa-mainline064-run28/evidence/integrated-package-result.json) · [Input reconstruction](evidence/qa-mainline064-run28/evidence/local-reconstruction-result.json)

The exact candidate 28 Python/Qt test suite had 416 passes and 55 skips. The 36 C++ sanitizer fixtures passed on candidate 26 with identical C++ sources and tests in candidate 28. The hosted exact-head workflow remains open. / Die Python-/Qt-Suite für Kandidat 28 meldete 416 bestandene und 55 übersprungene Tests. Alle 36 C++-Prüffälle mit Sanitizern bestanden auf Kandidat 26. C++-Quellen und Tests sind zu Kandidat 28 identisch. Die gehostete CI am exakten Commit steht aus. [Python log](evidence/qa-mainline064-run28/evidence/exact-commit-python312/unittest.log) · [Handoff test evidence](archive/HANDOFF-0.6-acceptance-log.md#earlier-candidate-milestones--frühere-kandidatenstände)

The bilingual install, connection and Wine guides, eight-page site and changelog are included in the candidate history. Updated screens and equivalent text for the final artifacts still need a complete review. Orqen bound the current handoff task, the project QA harness ran the tests, and the latest documentation changes received independent review. / Zweisprachige Anleitungen für Installation, Verbindung und Wine, die achtseitige Website und das Änderungsprotokoll liegen in der Kandidatenhistorie. Aktuelle Screenshots und gleichwertige Texte für die Endpakete brauchen eine Schlussprüfung. Orqen band die Handoff-Aufgabe. Die Projekt-QA führte die Tests aus und die jüngsten Änderungen am Handoff wurden unabhängig gegengelesen. [Setup EN](setup.md) · [Setup DE](setup.de.md) · [Connect EN](connect.md) · [Connect DE](connect.de.md) · [Linux EN](linux.md) · [Linux DE](linux.de.md) · [Orqen](evidence/qa-mainline064-run28/evidence/orqen-handoff-build-and-version.json)

All eight Pages screens were built locally from the candidate commit. Chromium verified 278 internal references and distinct setup and changed-files image links for both languages. Terminal copy, active section highlighting, viewer focus restoration and the release asset selectors passed in both languages. The release check used a mocked GitHub response, including the fallback when an asset is missing. / Alle acht Pages-Seiten wurden lokal aus dem Kandidatencommit gebaut. Chromium prüfte 278 interne Verweise und die separaten Bildverweise für Setup und Dateiprüfung in beiden Sprachen. Terminal-Kopieren, Abschnittsmarkierung, Fokusrückgabe des Bildbetrachters und die Download-Auswahl bestanden in beiden Sprachen. Die Release-Prüfung nutzte eine simulierte GitHub-Antwort und prüfte den Ersatzlink bei einer fehlenden Datei. [Browser results](evidence/qa-mainline064-run28/evidence/site-browser-audit.json)

Ten setup and launcher guide images were recaptured from candidate 28 build outputs. Six image files changed in the working tree. All four Windows recaptures match the previous image bytes. The Windows setup screenshots were taken from the exact EXE in Wine/Xvfb. The Anker warnings remain the original localized external-app screenshots. The Chromium browser check passed again with the six changed assets. / Zehn Setup- und Launcher-Bilder in den Anleitungen wurden mit den Programmen aus Kandidat 28 neu aufgenommen. Sechs Bilddateien haben sich im Arbeitsbaum geändert. Die vier neuen Windows-Aufnahmen sind bytegleich zu den bisherigen Bildern. Die Windows-Setup-Aufnahmen stammen aus der exakten EXE unter Wine/Xvfb. Die beiden Anker-Warnbilder bleiben die originalen lokalisierten Aufnahmen der externen App. Die Chromium-Prüfung bestand auch mit den sechs geänderten Bildern. [Image inventory](evidence/qa-mainline064-run28/evidence/guide-screenshot-refresh.json) · [Browser retest](evidence/qa-mainline064-run28/evidence/site-browser-refreshed-assets.json)

The native upstream check fetched the four source heads and reconciled selected ports with candidate ancestry. Co-op Anything playbooks supplied guidance for verifying real movement after an intro. The reviewed relay and skill files had no content changes. / Der Projektabgleich holte alle vier Upstream-Stände und prüfte übernommene Änderungen gegen die Kandidatenhistorie. Die Playbooks von Co-op Anything lieferten Hinweise zur Prüfung echter Bewegung nach einem Intro. Die geprüften Dateien für Relay und Skills waren inhaltlich unverändert. [Upstream evidence](evidence/qa-mainline064-run28/evidence/upstream-candidate28-reconciliation.json)

Both packaged base engines match the guarded hardware-prompt sites. The Linux guide now documents the launcher notice and direct-start fallback after an unclean exit in both languages. Three marker source tests and the local site recheck passed. Actual CoD1 hardware-change behavior remains open. / Die Programmdateien beider Basisspiele entsprechen den abgesicherten Stellen der Hardware-Abfrage. Die Linux-Anleitung erklärt in beiden Sprachen den Launcher-Hinweis und den direkten Spielstart nach einer Unterbrechung. Drei Quelltests und der lokale Website-Nachtest bestanden. Der Laufzeittest der CoD1-Hardware-Abfrage steht aus. [Executable checks](evidence/qa-mainline064-run28/evidence/hardware-dialog-site-audit.json) · [Guide check](evidence/qa-mainline064-run28/evidence/startup-guidance-check.json)

The first local Windows 11 QEMU source run used Python 3.11.9 with pinned Qt and cryptography. The log reported two failures, five errors and 63 skips. The isolated retest fixed those cases and found one intermittent Windows ACK-read error in the lobby bridge stress test. The reader fixture now uses delete sharing and still checks every serial. The full follow-up run finished OK with 459 tests and 64 skips. The final shared-reader variant passed the focused 300-request run separately on Linux and Windows. The four test changes are in local commit `7be358c1`. / Der erste lokale Windows-11-Quelltest in QEMU nutzte Python 3.11.9 mit den festgelegten Qt- und cryptography-Versionen. Das Protokoll meldet zwei Fehlschläge, fünf Fehler und 63 übersprungene Tests. Der isolierte Nachtest beseitigte diese Fehler und fand einen sporadischen Zugriffsfehler beim Lesen der Bestätigung im Lobby-Bridge-Stresstest. Der Testleser verwendet jetzt die passende Windows-Dateifreigabe und prüft weiter jede Seriennummer. Der vollständige Nachlauf meldete OK mit 459 Tests und 64 übersprungenen Fällen. Die abschließende Fassung des Tests mit 300 Anfragen bestand separat unter Linux und Windows. Die vier Teständerungen stehen im lokalen Commit `7be358c1`. [First Windows run](evidence/qa-mainline064-run28/evidence/windows-source-qa/unittest.log) · [Isolated retest](evidence/qa-mainline064-run28/evidence/windows-source-qa-run2/unittest.log) · [Full Windows result](evidence/qa-mainline064-run28/evidence/windows-source-qa-run3/result.json) · [Final bridge check](evidence/qa-mainline064-run28/evidence/windows-bridge-targeted-run6/result.json) · [Test commit](evidence/qa-mainline064-run28/evidence/test-source-commit.json)

Five C++ fixtures compiled from the exact candidate also passed natively in Windows 11 QEMU. They cover DObj ABI, the script-pool hook, asset bootstrap, lobby names and game-folder discovery. / Fünf C++-Prüfprogramme aus dem exakten Kandidatenstand bestanden im Windows-11-Gast. Sie decken DObj-ABI, Skriptpool-Hook, Laden von Spielressourcen, Lobby-Namen und Spielordnersuche ab. [Native Windows probe results](evidence/qa-mainline064-run28/evidence/windows-native-probes/result.json)

The native Windows installer fixture run reported OK with 53 tests and three environment-specific skips. It covered receipt interoperability, locale retirement, installer rollback and loopback WinINet download recovery. The six changed guide images and two startup guides are in the local follow-up commit `c78c8991`. A site check from that commit passed all 278 internal references. / Der native Windows-Installerlauf meldete OK mit 53 Tests und drei umgebungsspezifisch übersprungenen Fällen. Er deckte Installationsbelege, Sprachdateien, Rückabwicklung und die Wiederaufnahme unterbrochener WinINet-Downloads über Loopback ab. Die sechs geänderten Bilder und beide Startanleitungen stehen im lokalen Folgecommit `c78c8991`. Dessen Website-Prüfung bestätigte alle 278 internen Verweise. [Installer checks](evidence/qa-mainline064-run28/evidence/windows-native-installer-probes/result.json) · [Guide Git record](evidence/qa-mainline064-run28/evidence/guide-source-commit.json) · [Browser test](evidence/qa-mainline064-run28/evidence/site-browser-guide-commit.json)

The complete Linux suite passed again from the exact local QA follow-up commit `7be358c1` with Python 3.12.16, 471 tests and 55 skips. The same commit passed in Windows 11 QEMU with Python 3.12.10, 459 tests and 64 skips. / Die vollständige Linux-Suite auf dem exakten lokalen QA-Folgecommit `7be358c1` meldete mit Python 3.12.16 erneut OK, 471 Tests und 55 übersprungene Fälle. Derselbe Commit bestand in Windows 11 QEMU mit Python 3.12.10, 459 Tests und 64 übersprungenen Fällen. [Exact-commit Linux suite](evidence/qa-mainline064-run28/evidence/exact-qa-followup-linux/result.json) · [Exact-commit Windows suite](evidence/qa-mainline064-run28/evidence/windows-source-qa312/result.json)

The static package audit checked all 22 locked PK3s per platform, covering 8,172 entries in the matching archives, plus outer PyInstaller entry names and staged Linux AppDir files. It found no flagged names or credential indicators among the checked paths and 94 selected text configuration records up to 512 KiB. Redistribution remains open. / Die statische Paketprüfung erfasste je Plattform alle 22 hinterlegten PK3s mit insgesamt 8.172 Einträgen in den übereinstimmenden Archiven. Dazu kamen äußere PyInstaller-Dateieinträge und Linux-AppDir-Dateien. Die geprüften Pfade und 94 ausgewählte Textkonfigurationen bis 512 KiB enthielten keine auffälligen Dateinamen oder Hinweise auf Zugangsdaten. Die Weitergabe bleibt offen. [Nested content audit](evidence/qa-mainline064-run28/evidence/nested-package-content-audit.json)

The targeted original CoD credits-to-Bastogne run passed on the candidate with two Linux/Wine players over loopback UDP and normal engine speed. Both reached Bastogne 335.54 seconds after the guest became ready, kept their game processes and each moved after their own input command after the intro. Both exited normally. / Der gezielte Übergang vom ursprünglichen CoD-Abspann nach Bastogne bestand auf dem Kandidaten mit zwei Linux/Wine-Spielern über Loopback-UDP bei normaler Spielgeschwindigkeit. Beide erreichten Bastogne 335,54 Sekunden nach der Gastbereitschaft. Die Spielprozesse blieben erhalten und beide Spieler bewegten sich nach ihrem jeweiligen Eingabebefehl nach dem Intro. Beide Spiele endeten regulär. [Bastogne runtime](evidence/qa-mainline064-run28/evidence/installed-cod1-credits/result.json)

Candidate 29 source commit `a518eea0` fixes the compact launcher row layout and scrolls to the Tailscale setup action. All 40 launcher tests passed on Linux and on Windows 11 QEMU with native Qt at 200%. Packaged retests remain open. / Quellcommit `a518eea0` für Kandidat 29 korrigiert die Launcher-Zeilen bei wenig Platz und scrollt zur Tailscale-Einrichtung. Alle 40 Launcher-Tests bestanden unter Linux. Unter Windows 11 QEMU bestanden ebenfalls alle 40 Tests mit nativem Qt bei 200 %. Die Paketnachtests stehen aus. [Linux](evidence/qa-mainline064-run28/evidence/linux-launcher-tailscale-layout.log) · [Windows](evidence/qa-mainline064-run28/evidence/windows-launcher-layout-native-run2/result.json)

Candidate 28 passed eight of ten Linux/Wine display cases on private Xvfb, including 5120×1440 windowed and 1920×1080 borderless. The 4K window configured correctly but the mission readiness check timed out. The 1080p fullscreen run rejected legacy graphics modes. An argument-level retest confirmed 1080p fullscreen with the requested mode and a normal exit. The 4K retry reached Pathfinder after 134.06 seconds with the requested window dimensions and a normal exit. / Kandidat 28 bestand unter Linux/Wine auf privatem Xvfb acht von zehn Anzeigefällen, darunter 5120×1440 im Fenster und 1920×1080 randlos. Das 4K-Fenster wurde korrekt konfiguriert, die Mission erreichte ihr Bereitschaftssignal aber nicht rechtzeitig. Bei 1080p-Vollbild wies das Spiel die alten Grafikmodi zurück. Mit expliziten Startparametern bestand der Vollbild-Gegentest in 1080p und das Spiel endete regulär. Der 4K-Gegentest erreichte Pathfinder nach 134,06 Sekunden in der gewünschten Fenstergröße und endete regulär. [Display matrix](evidence/qa-mainline064-run28/evidence/installed-display/result.json)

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
[Fullscreen retest / Vollbild-Gegentest](evidence/qa-mainline064-run28/evidence/installed-display-retry/1920x1080-fullscreen/result.json) ·
[Candidate 30 source / Quellstand](evidence/qa-mainline064-run30/evidence/source-commit.json) ·
[4K retest / 4K-Gegentest](evidence/qa-mainline064-run28/evidence/installed-display-retry/3840x2160/result.json)

The exact candidate 30 source passed the Linux Python 3.12 suite
with 472 cases and 55 skips. Windows 11 QEMU passed the 53 launcher GUI
and argument tests with native Qt at 200%. /
Der genaue Quellstand für Kandidat 30 bestand den Linux-Testlauf mit
Python 3.12 mit 472 Fällen und 55 übersprungenen Fällen. Windows 11
QEMU bestand die 53 Launcher- und Argumenttests mit nativem Qt bei 200 %.
[Linux suite / Linux-Testlauf](evidence/qa-mainline064-run30/evidence/exact-qa-followup-linux/result.json) ·
[Windows launcher / Windows-Launcher](evidence/qa-mainline064-run30/evidence/windows-launcher-display-native/result.json)

All 36 C++ fixtures listed for AddressSanitizer and
UndefinedBehaviorSanitizer in the workflow passed locally at candidate
30 commit `1d2db0ec`. This covers the native regression fixtures,
including nameplate rules, before practical platform acceptance. /
Alle 36 C++-Prüffälle, für die der Workflow AddressSanitizer und
UndefinedBehaviorSanitizer vorsieht, bestanden lokal am Commit
`1d2db0ec`. Darunter sind die Regeln für Namensanzeigen. Die praktische
Abnahme auf den Zielplattformen bleibt ein eigener Schritt.
[C++ fixtures / C++-Prüffälle](evidence/qa-mainline064-run30/evidence/exact-native-sanitizers/result.json)

The full Python 3.12 source suite at the same commit ran in Windows 11
QEMU with 395 passes and 65 skips. This is separate from the native Qt
200% run of the 53 focused launcher tests. /
Der vollständige Python-3.12-Quelltestlauf am selben Commit lief unter
Windows 11 QEMU mit 395 bestandenen und 65 übersprungenen Fällen.
Die 53 gezielten Launcher-Tests mit nativem Qt bei 200 % liefen separat.
[Windows source suite / Windows-Quelltestlauf](evidence/qa-mainline064-run30/evidence/windows-source-qa312/result.json)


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
[Candidate archives / Kandidatenarchive](evidence/qa-mainline064-run30/evidence/integrated-package-result.json) ·
[Frozen Tailscale screenshot / Tailscale-Aufnahme](evidence/qa-mainline064-run30/evidence/frozen-tailscale-panel-run2/after-selection.png) ·
[Linux launcher scaling / Launcher-Skalierung unter Linux](evidence/qa-mainline064-run30/evidence/linux-launcher-scaling/result.json) ·
[First installed fullscreen test / Erster Vollbildtest aus dem installierten Paket](evidence/qa-mainline064-run30/evidence/linux-installed-fullscreen/result.json) ·
[Installed fullscreen repeat / Vollbild-Nachtest aus dem installierten Paket](evidence/qa-mainline064-run30/evidence/linux-lifecycle-run2/linux-installed-fullscreen/result.json) ·
[Initial Linux lifecycle / Erster Linux-Installationszyklus](evidence/qa-mainline064-run30/evidence/linux-uninstall-package-result.json) ·
[Repeat Linux lifecycle / Wiederholter Linux-Installationszyklus](evidence/qa-mainline064-run30/evidence/linux-lifecycle-run2/linux-uninstall-package-result.json)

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
[Content audit / Inhaltsprüfung](evidence/qa-mainline064-run30/evidence/nested-package-content-audit.json)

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
[Windows lifecycle / Windows-Installationszyklus](evidence/qa-mainline064-run30/evidence/windows-installed-lifecycle.json) ·
[Installed Windows launcher / Installierter Windows-Launcher](evidence/qa-mainline064-run30/evidence/windows-installed-launcher-compact.png)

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
[Launcher captures / Launcher-Aufnahmen](evidence/qa-mainline064-run30/evidence/launcher-guide-run2/result.json) ·
[Browser check / Browserprüfung](evidence/qa-mainline064-run30/evidence/site-browser-guide-commit.json)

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
[Four-player retest / Vier-Spieler-Nachtest](evidence/qa-mainline064-run30/evidence/installed-four-player/result.json)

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
[Linux repack / Erneutes Linux-Paketieren](evidence/qa-mainline064-run30/evidence/linux-outer-repack-result.json) ·
[Windows repack / Erneutes Windows-Paketieren](evidence/qa-mainline064-run30/evidence/windows-outer-repack-result.json) ·
[Linux setup navigation / Linux-Setup-Navigation](evidence/qa-mainline064-run30/evidence/linux-setup-wheel/result.json) ·
[Outer archives / Äußere Archive](evidence/qa-mainline064-run30/evidence/release-content-audit.json)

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
[First Windows pair run / Erster Windows-Paartest](evidence/qa-mainline064-run30/evidence/windows-local-pair/result.json) ·
[Seal diagnostic / Prüfung des Installationsbelegs](evidence/qa-mainline064-run30/evidence/windows-local-pair/seal-diagnostic.log) ·
[First setup probe / Erste Setup-Prüfung](evidence/qa-mainline064-run30/evidence/windows-native-setup-navigation.log)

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
[Windows pair retry / Windows-Paar-Nachtest](evidence/qa-mainline064-run30/evidence/windows-local-pair-run2/result.json)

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
[Mixed late join / Plattformübergreifender Beitritt](evidence/qa-mainline064-run30/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Fixture cleanup / Bereinigung](evidence/qa-mainline064-run30/evidence/mixed-fixtures/cleanup.json)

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
[Linux-host late join / Beitritt zum Linux-Host](evidence/qa-mainline064-run30/evidence/late-join-mixed/mixed-package-late-join.json) ·
[Fixture cleanup / Bereinigung](evidence/qa-mainline064-run30/evidence/mixed-fixtures-reverse/cleanup.json)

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
[Linux startup recovery / Linux-Wiederanlauf](evidence/qa-mainline064-run30/evidence/startup-recovery-linux/result.json) ·
[Second Windows setup probe / Zweite Windows-Setup-Prüfung](evidence/qa-mainline064-run30/evidence/windows-native-setup-navigation-run2.log)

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
[Windows desktop setup / Windows-Setup am Desktop](evidence/qa-mainline064-run30/evidence/windows-native-setup-navigation-desktop.json) ·
[Linux recovery retry / Linux-Wiederanlauf-Nachtest](evidence/qa-mainline064-run30/evidence/startup-recovery-linux-run2/result.json)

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
[Native Windows recovery / Nativer Windows-Wiederanlauf](evidence/qa-mainline064-run30/evidence/windows-hardware-recovery.json)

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
[Candidate 31 Linux recovery / Linux-Wiederanlauf in Kandidat 31](evidence/qa-mainline064-run31/evidence/startup-recovery-linux-run2/result.json) ·
[Managed startup events / Startprotokoll des Launchers](evidence/qa-mainline064-run31/evidence/startup-recovery-linux-run2/800x600/events.jsonl)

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
[Candidate 31 Windows recovery / Windows-Wiederanlauf in Kandidat 31](evidence/qa-mainline064-run31/evidence/windows-hardware-recovery.json)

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
[Candidate 30 rebuild / Neubau von Kandidat 30](evidence/qa-mainline064-run30/evidence/launcher-rebuild/result.json) ·
[Candidate 31 source / Quellstand von Kandidat 31](evidence/qa-mainline064-run31/evidence/source-commit.json) ·
[Candidate 31 rebuild / Neubau von Kandidat 31](evidence/qa-mainline064-run31/evidence/launcher-rebuild/result.json) ·
[Candidate 31 Linux source tests / Linux-Quelltests von Kandidat 31](evidence/qa-mainline064-run31/evidence/exact-qa-followup-linux/result.json)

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
[Archive verification / Archivprüfung](evidence/qa-mainline064-run31/evidence/package-content.json) ·
[Artifact SHA-256 / Artefaktprüfsummen](evidence/qa-mainline064-run31/installers/SHA256SUMS) ·
[Linux setup ABI / Linux-Setup-ABI](evidence/qa-mainline064-run31/evidence/linux-setup-abi.json) ·
[Checksum results / Ergebnis der Prüfsummenprüfung](evidence/qa-mainline064-run31/evidence/package-checksums.log)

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
[Candidate artifact inventory / Artefaktliste des Kandidaten](evidence/qa-mainline064-run31/evidence/candidate-artifact-inventory31.json)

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
[Version consistency / Versionsabgleich](evidence/qa-mainline064-run31/evidence/version-consistency.json) ·
[Archive content / Archivinhalte](evidence/qa-mainline064-run31/evidence/release-content-audit.json) ·
[Nested content / Verschachtelte Inhalte](evidence/qa-mainline064-run31/evidence/nested-package-content-audit.json)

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
[Candidate file groups / Dateigruppen des Kandidaten](evidence/qa-mainline064-run31/evidence/candidate31-distribution-input-groups.json) ·
[SP Improved](https://www.moddb.com/mods/singleplayer-improved/downloads/singleplayer-improved-15-full) ·
[United Fronts](https://www.moddb.com/mods/call-of-duty-united-fronts/downloads/united-fronts-11) ·
[Steamworks SDK](https://partner.steamgames.com/doc/sdk/api) ·
[RAD licensing](https://www.radgametools.com/sales.htm)

The complete GitHub v0.5.4 Extras ZIP matched the pinned SHA-256.
Its two campaign PK3 members match the corresponding candidate 31 files
by SHA-256. Direct MEGA verification, comparison with the mod
authors' archives, and redistribution evidence remain open. /

Das vollständige Extras-ZIP aus GitHub v0.5.4 stimmt mit der erwarteten
SHA-256-Prüfsumme überein. Auch die beiden Kampagnen-PK3 im ZIP stimmen
per SHA-256 mit den entsprechenden Dateien in Kandidat 31 überein.
Der direkte MEGA-Abgleich, der Vergleich mit den Originalarchiven der
Mod-Autoren und die Nachweise zur Weitergabe stehen aus.
[SHA-256 comparison / SHA-256-Abgleich](evidence/qa-mainline064-run31/evidence/campaign-mod-fallback-sha25631.json)


The candidate 31 route preflight found one default IPv4 route on the wired
Linux interface. The Windows QA VM uses its QEMU NAT gateway. The host
Wi-Fi interface was disconnected, so this run provides no evidence of a
second internet egress. /

Bei der Verbindungsprüfung für Kandidat 31 lag die einzige IPv4-Standardroute
auf der kabelgebundenen Linux-Schnittstelle. Die Windows-Test-VM nutzt das
QEMU-NAT-Gateway. Das WLAN des Hosts war getrennt. Ein zweiter Internetzugang
wurde damit noch nicht nachgewiesen.
[Connection preflight / Vorprüfung der Verbindungen](evidence/qa-mainline064-run31/evidence/external-connectivity-preflight.json)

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
[Live lookup and clipboard / Live-Abruf und Zwischenablage](evidence/qa-mainline064-run31/evidence/packaged-linux-public-ipv4-clipboard31.json)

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
[Windows IPv4 worker / Windows-IPv4-Worker](evidence/qa-mainline064-run31/evidence/packaged-windows-public-ipv4-worker31.json)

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
[Partial Windows source run / Unvollständiger Windows-Quelltest](evidence/qa-mainline064-run31/evidence/windows-source-qa312/remote-invocation.log) ·
[Fixture cleanup / Bereinigung der Testumgebung](evidence/qa-mainline064-run31/evidence/windows-source-qa312/timeout-fixture-cleanup.log) ·
[Windows source retry / Windows-Quelltest im Wiederholungslauf](evidence/qa-mainline064-run31/evidence/windows-source-qa312-run2/result.json)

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
[Native input equivalence / Abgleich der nativen Testeingaben](evidence/qa-mainline064-run31/evidence/native-sanitizer-input-equivalence.json)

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
[Four-player runtime / Vier-Spieler-Laufzeit](evidence/qa-mainline064-run31/evidence/installed-four-player/result.json)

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
[Windows-to-Windows runtime / Laufzeit Windows zu Windows](evidence/qa-mainline064-run31/evidence/windows-local-pair-run2/result.json)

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
[Native name and lobby probe / Native Namens- und Lobby-Probe](evidence/qa-mainline064-run31/evidence/native-name-check/result.json)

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
[Name guide browser check / Browserprüfung der Namensanleitung](evidence/qa-mainline064-run31/evidence/site-browser-name-guide-exact.json) ·
[Initial mixed fixture preparation / Erste gemischte Testvorbereitung](evidence/qa-mainline064-run31/evidence/mixed-matrix-attempt1/mixed-matrix-result.json)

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
[Candidate 31 Windows host / Windows-Host in Kandidat 31](evidence/qa-mainline064-run31/evidence/windows-host-late-join/mixed-package-late-join.json) ·
[Fixture cleanup / Bereinigung](evidence/qa-mainline064-run31/evidence/mixed-fixtures/cleanup.json)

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
[Candidate 31 Linux host / Linux-Host in Kandidat 31](evidence/qa-mainline064-run31/evidence/late-join-mixed/mixed-package-late-join.json) ·
[Candidate 31 mixed matrix / Gemischte Matrix für Kandidat 31](evidence/qa-mainline064-run31/evidence/mixed-matrix-result.json)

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
[Runtime evidence / Laufzeitnachweis](evidence/qa-mainline064-run31/evidence/nameplate-visual/result.json) ·
[Guest view / Sicht des Gasts](screenshots/coop-training.jpg) ·
[Browser check / Browserprüfung](evidence/qa-mainline064-run31/evidence/site-browser-nameplate-guide-exact.json)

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
[Native projection assertions / Native Projektionsprüfung](evidence/qa-mainline064-run31/evidence/nameplate-projection-native.json)

The corrected candidate 31 packaged Linux/Wine geometry run passed. With
both name slots synchronized, the renderer drew the teammate from 450
through 1,150 game units. At about 1,400 units the world trace hit an
obstacle at fraction 0.1107 and the renderer skipped the label; at about
1,640 units it rejected the label during projection. The label returned
at the near placement. After the guest restarted in slot 2, the host still
drew all four nameplates and the guest's own label returned once the local
display preference was enabled. All game processes exited normally and the
fixture was removed. /

Der korrigierte installierte Geometrietest von Kandidat 31 unter
Linux/Wine bestand. Nachdem beide Namensfelder abgeglichen waren,
zeichnete der Renderer den Mitspieler von 450 bis 1.150 Spieleinheiten.
Bei rund 1.400 Einheiten traf die Sichtprüfung bei einem Streckenanteil
von 0,1107 auf ein Hindernis und der Name wurde ausgeblendet; bei rund
1.640 Einheiten verwarf die Projektion die Namensanzeige. In der Nähe
erschien der Name erneut. Nach dem Neustart des Gasts auf Platz 2
zeichnete der Host weiterhin alle vier Namensanzeigen, und die eigene
Anzeige des Gasts erschien wieder, sobald die lokale Einstellung aktiv
war. Alle Spielprozesse endeten regulär und die Testinstallation wurde
entfernt. [Geometry measurements / Messwerte zur Sichtbarkeit](evidence/qa-mainline064-run31/evidence/nameplate-geometry-retry/result.json) ·
[Occlusion capture / Aufnahme mit Sichtblockade](evidence/qa-mainline064-run31/evidence/nameplate-geometry-retry/occluded-name-hidden.jpg) ·
[Distance capture / Aufnahme aus der Entfernung](evidence/qa-mainline064-run31/evidence/nameplate-geometry-retry/distant-name-hidden.jpg)

The separate native Windows 11 QEMU run passed with the same packaged
runtime. It drew the label from 450 through 1,150 units at 800×600,
suppressed it at the occluded 1,400-unit placement and at the 1,640-unit
projection cutoff, and restored it after the guest rejoined in slot 2. All
three game processes exited normally and the fixture was removed. /

Der separate Lauf in der nativen Windows-11-VM bestand mit derselben
gepackten Laufzeit. Er zeichnete den Namen von 450 bis 1.150 Einheiten
bei 800×600, blendete ihn an der verdeckten Position bei 1.400 Einheiten
und an der Projektionsgrenze bei 1.640 Einheiten aus und zeigte ihn nach
dem Wiederbeitritt des Gasts auf Platz 2 wieder an. Alle drei
Spielprozesse endeten regulär und die Testinstallation wurde entfernt.
[Windows geometry and restart / Windows-Geometrie und Neustart](evidence/qa-mainline064-run31/evidence/windows-nameplate-runtime/result.json)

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
[Installed fullscreen run / Vollbildtest nach der Installation](evidence/qa-mainline064-run31/evidence/linux-lifecycle-run2/linux-installed-fullscreen/result.json)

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
[Focus verification / Fokusprüfung](evidence/qa-mainline064-run31/evidence/isolated-focus-verified.json) ·
[Original capture / Originalaufnahme](evidence/qa-mainline064-run31/evidence/installed-focus/1920x1080/after-click.jpg)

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
[Linux installer lifecycle / Linux-Installationszyklus](evidence/qa-mainline064-run31/evidence/linux-lifecycle-run2/linux-uninstall-package-result.json)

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
[Windows installer lifecycle / Windows-Installationszyklus](evidence/qa-mainline064-run31/evidence/windows-installed-lifecycle.json) ·
[Integrated package evidence / Paketnachweise](evidence/qa-mainline064-run31/evidence/integrated-package-result.json)

A fresh rebuild of both installers using the pinned, staged game inputs
produced a byte-identical Windows setup EXE and ZIP and a byte-identical
Linux AppImage. The scratch build tree was removed. The launcher rebuild
was checked separately with independent tool runs. /

Beim Neubau beider Installer mit den festgelegten, vorbereiteten
Spieldateien waren die Windows-Setup-EXE, das Windows-ZIP und das
Linux-AppImage jeweils bytegleich mit dem ersten Build. Der temporäre
Build-Ordner wurde entfernt. Die Launcher wurden separat in unabhängigen
Build-Läufen geprüft.
[Installer reproducibility / Reproduzierbarkeit der Installer](evidence/qa-mainline064-run31/evidence/installer-rebuild.json)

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
[Windows upgrade attempt / Windows-Upgrade-Lauf](evidence/qa-mainline064-run31/evidence/windows-upgrade-attempt2/windows-upgrade-063/fixture-logs.log) ·
[Linux upgrade and rollback / Linux-Upgrade und Rücknahme](evidence/qa-mainline064-run31/evidence/linux-upgrade-063/result.json) ·
[Published v0.6.3 checksums / Veröffentlichte Prüfsummen von v0.6.3](evidence/qa-mainline064-run31/evidence/published-v0.6.3-SHA256SUMS) ·
[Linux baseline check / Linux-Prüfung der Ausgangsversion](evidence/qa-mainline064-run31/evidence/legacy-first-linux-check.log) ·
[Windows baseline check / Windows-Prüfung der Ausgangsversion](evidence/qa-mainline064-run31/evidence/legacy-first-windows-check.log)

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
[Windows upgrade and rollback / Windows-Upgrade und Rücknahme](evidence/qa-mainline064-run31/evidence/windows-upgrade-063/result.json)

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
[Guide browser check / Browserprüfung der Anleitung](evidence/qa-mainline064-run31/evidence/site-browser-upgrade-guide-exact-run2.json)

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
[Linux setup at 200% / Linux-Setup bei 200 %](evidence/qa-mainline064-run31/evidence/linux-setup-wheel/result.json)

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
[First-use result / Erstinstallationsnachweis](evidence/qa-mainline064-run31/evidence/linux-appimage-gui-first-use/result.json) ·
[Setup completion / Setup-Abschluss](evidence/qa-mainline064-run31/evidence/linux-appimage-gui-first-use/install-complete-de.png) ·
[Opened launcher / Geöffneter Launcher](evidence/qa-mainline064-run31/evidence/linux-appimage-gui-first-use/installed-launcher-de.png)

The candidate 31 Windows guided first-use retry passed with the exact
packaged setup (SHA-256 `7186a3d7…`). Setup advanced with Next and Back,
selected the isolated game path, installed, and completed through Open
CoDCoop. The installed launcher matched the packaged Windows launcher
(SHA-256 `f178a3ec…`). Two personal test files were retained and the
original shortcuts were verified and restored. The first attempt had
stopped because its guard had not placed Setup inside the isolated folder. /

Der geführte Windows-Erstinstallations-Nachtest von Kandidat 31 bestand mit
dem exakten gepackten Setup (SHA-256 `7186a3d7…`). Das Setup wechselte mit
Weiter und Zurück, wählte den isolierten Spielpfad, installierte und
schloss über „CoDCoop öffnen“ ab. Der installierte Launcher stimmte mit dem
gepackten Windows-Launcher überein (SHA-256 `f178a3ec…`). Zwei persönliche
Testdateien blieben erhalten; die ursprünglichen Verknüpfungen wurden
geprüft und wiederhergestellt. Der erste Versuch hatte gestoppt, weil seine
Pfadprüfung das Setup nicht im isolierten Ordner platziert hatte.
[Windows guided first use / Geführte Windows-Erstinstallation](evidence/qa-mainline064-run31/evidence/windows-guided-first-use-retry.json) ·
[Initial Windows GUI result / Erster Windows-GUI-Lauf](evidence/qa-mainline064-run31/evidence/windows-guided-first-use.raw.log)

The installed candidate 31 Linux launcher passed the path from the
launcher into the game. One installed launcher started Pathfinder with
Start campaign. A second installed launcher chose Join a game, entered
`127.0.0.1:28960` and joined with Join campaign. The host reported two
players, both games were render-ready and Leave session stopped both
games and released both session locks. The test used the exact AppImage
(SHA-256 `15237b24…`) and installed launcher (SHA-256 `ac01585d…`) on
private Xvfb displays with same-namespace loopback UDP. The earlier
attempts stopped on interface automation: the primary footer button is
white on green and the running game window covered the launcher. The
harness now raises the launcher window before reading it and clicks the
primary footer control by its row position. The test fixture was removed. /

Der installierte Linux-Launcher von Kandidat 31 bestand den Weg vom
Launcher ins Spiel. Ein installierter Launcher startete Pathfinder über
„Kampagne starten“. Ein zweiter installierter Launcher wählte „Spiel
beitreten“, trug `127.0.0.1:28960` ein und trat über „Kampagne
beitreten“ bei. Der Host meldete zwei Spieler, beide Spiele waren
darstellungsbereit und „Sitzung verlassen“ beendete beide Spiele und gab
beide Sitzungssperren frei. Der Test verwendete das exakte AppImage
(SHA-256 `15237b24…`) und den installierten Launcher (SHA-256
`ac01585d…`) auf privaten Xvfb-Anzeigen mit Loopback-UDP im selben
Netzwerk-Namespace. Die früheren Versuche stoppten an der
Oberflächenautomatisierung: Die primäre Fußzeilenschaltfläche ist weiß
auf Grün, und das laufende Spielfenster verdeckte den Launcher. Der Test
hebt das Launcher-Fenster nun vor dem Auslesen an und klickt die primäre
Schaltfläche über ihre Zeilenposition an. Die Testinstallation wurde
entfernt.
[Launcher to play / Vom Launcher ins Spiel](evidence/qa-mainline064-run31/evidence/launcher-to-play-retry31/result.json) ·
[Host view / Host-Ansicht](evidence/qa-mainline064-run31/evidence/launcher-to-play-retry31/host-session.png) ·
[Guest view / Gast-Ansicht](evidence/qa-mainline064-run31/evidence/launcher-to-play-retry31/guest-session.png)

The packaged Linux launcher also passed the skip path. The test paused the
running quick check in place, so Skip preliminary check stayed available
next to Start campaign and Cancel check. After the click the launcher
reported Checking the game files required to start… while its session
worker verified the installation, then started Pathfinder. Pathfinder
reached the ready state, Leave session stopped the game and removed the
session lock, and the fixture was removed. The launch used the exact
AppImage and installed launcher hashes. /

Der gepackte Linux-Launcher bestand auch den Weg mit übersprungener
Vorprüfung. Der Test hielt die laufende Schnellprüfung an, sodass
„Vorprüfung überspringen“ neben „Kampagne starten“ und „Prüfung
abbrechen“ verfügbar blieb. Nach dem Klick meldete der Launcher
„Für den Start erforderliche Spieldateien werden geprüft…“, während sein
Sitzungsprozess die Installation prüfte, und startete danach Pathfinder.
Pathfinder erreichte den Bereitzustand, „Sitzung verlassen“ beendete das
Spiel und entfernte die Sitzungssperre, die Testinstallation wurde
entfernt. Der Start verwendete die Prüfsummen des exakten AppImage und
des installierten Launchers.
[Skip check result / Ergebnis der übersprungenen Vorprüfung](evidence/qa-mainline064-run31/evidence/skip-preliminary-linux31/result.json) ·
[Skip offered / Verfügbare Option](evidence/qa-mainline064-run31/evidence/skip-preliminary-linux31/skip-visible.png) ·
[Session-start verification / Prüfung beim Sitzungsstart](evidence/qa-mainline064-run31/evidence/skip-preliminary-linux31/launch-check-00.png)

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
[Linux launcher scaling / Linux-Launcher-Skalierung](evidence/qa-mainline064-run31/evidence/linux-launcher-scaling/result.json) ·
[Compact Tailscale view / Kompakte Tailscale-Ansicht](evidence/qa-mainline064-run31/evidence/frozen-tailscale-panel-run2/result.json) ·
[Isolated launch log / Protokoll der isolierten Testläufe](evidence/qa-mainline064-run31/evidence/launcher-scaling-run.log)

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
[Launcher captures / Launcher-Aufnahmen](evidence/qa-mainline064-run31/evidence/launcher-guide-run2/result.json) ·
[Guide commit browser check / Browserprüfung des Anleitungscommits](evidence/qa-mainline064-run31/evidence/site-browser-guide-exact.json)

## Required acceptance §18 / Verbindliche Abnahme §18

1. **Open / Offen.** Development completion depends on the outstanding checks below. / Der Entwicklungsabschluss hängt von den folgenden offenen Prüfungen ab.
2. **Partial / Teilweise.** Distribution is decided and the release is published. Final external and physical acceptance remains pending. / Die Weitergabe ist entschieden und das Release veröffentlicht. Externe und physische Endabnahme stehen aus.
3. **Partial / Teilweise.** Candidate 31 passed the targeted mixed Windows-host UO credits-to-United-Fronts handoff. Extended stability and other memory scenarios remain open. / Kandidat 31 bestand den gezielten gemischten Abspannwechsel vom UO-Abspann zum United-Fronts-Intro mit Windows-Host. Erweiterte Stabilität und weitere Speicherszenarien sind offen. [Mixed credits / Gemischter Abspann](evidence/qa-mainline064-run31/evidence/windows-host-credits/mixed-credits-reconnect.json)
4. **Evidenced this cycle / Für diesen Zyklus belegt.** Orqen coordination, native QA and independent review have distinct records. / Orqen-Koordination, Projekt-QA und unabhängige Prüfung sind getrennt belegt.
5. **Partial / Teilweise.** Modernized setup and launcher are built. Final end-to-end UI review remains open. / Modernisiertes Setup und Launcher sind gebaut. Die durchgängige Schlussprüfung der Oberfläche steht aus.
6. **Partial / Teilweise.** Co-op menu and navigation changes are included. Repeat exact-package in-game review on both platforms. / Änderungen am Koop-Menü und an der Navigation sind enthalten. Die Sichtprüfung im Spiel steht für beide Endpakete aus.
7. **Partial / Teilweise.** Menu policy and consolidated campaign are implemented. Verify relevant in-game screens on both final installs. / Menüregeln und zusammengefasste Kampagne sind umgesetzt. Die betroffenen Menüs müssen auf beiden Endinstallationen geprüft werden.
8. **Partial / Teilweise.** Group lobby changes and local recovery are exercised. Complete cross-platform and external lobby review. / Änderungen an der Gruppenlobby und lokale Wiederherstellung sind getestet. Plattformübergreifende und externe Lobby-Abnahme stehen aus.
9. **Partial / Teilweise.** Updated notices are present. Review the actual success, progress and failure states in both languages. / Überarbeitete Meldungen sind enthalten. Erfolgs-, Fortschritts- und Fehlerzustände brauchen eine Sichtprüfung in beiden Sprachen.
10. **Partial / Teilweise.** Compact layout and custom window regressions have test evidence. Physical display checks remain open. / Kompakte Layouts und Fenstergrößen wurden getestet. Physische Anzeigen sind noch zu prüfen.
11. **Partial / Teilweise.** Prior aspect-ratio captures and compact virtual displays cover a subset of supported configurations. / Frühere Seitenverhältnis-Aufnahmen und kompakte virtuelle Anzeigen decken einen Teil der unterstützten Konfigurationen ab.
12. **Partial / Teilweise.** Candidate 28 retained Linux/Wine window settings after saving and restart. Candidate 30 adds early startup parameters for stored custom fullscreen modes. The installed Linux/Wine 1920×1080 fullscreen test retained the saved settings. Windows display restoration remains open. / Kandidat 28 behielt die gespeicherten Fenstermaße unter Linux/Wine nach einem Neustart. Kandidat 30 übergibt gespeicherte benutzerdefinierte Vollbildmaße bereits beim Start. Der Nachtest mit dem installierten Paket unter Linux/Wine bestätigte das gespeicherte Vollbildprofil mit 1920×1080. Die Wiederherstellung der Anzeigeeinstellungen unter Windows steht aus.
13. **Partial / Teilweise.** Candidate 31 passed the packaged Linux/Wine rendering, local preference and reconnect check. Further practical cases are listed above. / Kandidat 31 bestand die Prüfung der Darstellung, lokalen Einstellung und des Wiederbeitritts unter Linux/Wine. Die weiteren praktischen Fälle stehen oben.
14. **Evidenced this cycle / Für diesen Zyklus belegt.** Candidate 31 passed native projection, distance and scaling assertions. The corrected packaged Linux/Wine retry passed occlusion, distance suppression, restart and the local preference with both names synchronized. The native Windows 11 QEMU runtime passed the same geometry, restart and slot checks. / Kandidat 31 bestand die nativen Prüfungen zu Projektion, Distanz und Skalierung. Der korrigierte installierte Linux-/Wine-Nachtest bestand Sichtblockade, Distanzausblendung, Neustart und lokale Einstellung bei abgeglichenen Namen. Die native Laufzeit in der Windows-11-VM bestand dieselben Geometrie-, Neustart- und Slot-Prüfungen. [Projection evidence / Projektionsnachweis](evidence/qa-mainline064-run31/evidence/nameplate-projection-native.json) · [Linux retry / Linux-Nachtest](evidence/qa-mainline064-run31/evidence/nameplate-geometry-retry/result.json) · [Windows runtime / Windows-Laufzeit](evidence/qa-mainline064-run31/evidence/windows-nameplate-runtime/result.json)
15. **Partial / Teilweise.** Accented names passed targeted checks. Verify live Steam names and the documented glyph limits. / Umlaute und Akzente bestanden gezielte Prüfungen. Echte Steam-Namen und die dokumentierten Zeichengrenzen sind noch zu prüfen.
16. **Partial / Teilweise.** Candidate 28 verified four-player slot assignments. Candidate 27 exercised lobby rejoin separately. Complete live identity and reconnect checks. / Kandidat 28 bestätigte die Slot-Zuordnung im Vier-Spieler-Test. Kandidat 27 prüfte den Lobby-Wiederbeitritt separat. Identitätsabgleich und erneuter Beitritt über externe Verbindungen stehen aus. [Four-player result](evidence/qa-mainline064-run28/evidence/installed-four-player-run2/result.json) · [Lobby and UDP results](evidence/qa-mainline064-run27/evidence/native-acceptance.json)
17. **Open / Offen.** Final physical and external connection matrix is incomplete. / Die endgültige Matrix für physische und externe Verbindungen ist unvollständig.
18. **Partial / Teilweise.** Late chapter joins passed. Candidate 31 passed the targeted original CoD credits-to-Bastogne handoff and the mixed Windows-host UO credits-to-United-Fronts Intro handoff. Full campaign progression still needs evidence. / Spätere Abschnittsbeitritte bestanden. Kandidat 31 bestand den gezielten Abspannübergang vom ursprünglichen CoD nach Bastogne und den gemischten Übergang vom UO-Abspann zum United-Fronts-Intro mit Windows-Host. Der Gesamtdurchlauf braucht noch Nachweise. [CoD credits / CoD-Abspann](evidence/qa-mainline064-run31/evidence/installed-cod1-credits/result.json) · [Mixed credits / Gemischter Abspann](evidence/qa-mainline064-run31/evidence/windows-host-credits/mixed-credits-reconnect.json)
19. **Partial / Teilweise.** The exact candidate 31 packages passed all four local direct UDP host and guest combinations. External and physical-platform acceptance remains open. / Die exakten Pakete von Kandidat 31 bestanden alle vier lokalen Host-/Gast-Paarungen über direktes UDP. Die externe Abnahme und die Prüfung mit physischer Hardware stehen aus. [All four candidate 31 pairings / Alle vier Paarungen von Kandidat 31](evidence/qa-mainline064-run31/evidence/local-platform-matrix31.json)
20. **Partial / Teilweise.** The candidate 31 45-minute local Linux/Wine run passed over 270 samples with both game clocks advancing and the guest holding slot 1. Extended stability and broader campaign coverage are pending. / Der 45-Minuten-Lauf von Kandidat 31 unter Linux/Wine bestand über 270 Messpunkte, beide Spielzeiten liefen weiter und der Gast behielt Platz 1. Erweiterte Stabilität und Kampagnenabdeckung stehen aus. [Soak results / Dauertest](evidence/qa-mainline064-run31/evidence/installed-session-soak/result.json)
21. **Pass / Bestanden.** The site workflow passed at the exact revision. The ten Windows failures from the first development run were triaged and fixed: a Windows clock-granularity backup collision, an 8.3 short-root rollback comparison, two path-identity hardenings and one test assumption. The second hosted run at `1ff9e20f` passed all four jobs, including `tools (windows-2022)` and `native-checker-windows`, and the pages workflow kept deploy skipped on the pull request. / Die Website-Prüfung bestand am exakten Stand. Die zehn Windows-Fehlschläge des ersten Entwicklungslaufs wurden triagiert und behoben: eine Kollision der Sicherungskennung durch die Windows-Zeitauflösung, ein 8.3-Kurzwurzelvergleich der Rücknahme, zwei Pfadidentitäts-Härtungen und eine Testannahme. Der zweite gehostete Lauf bei `1ff9e20f` bestand alle vier Jobs, einschließlich `tools (windows-2022)` und `native-checker-windows`; die Website-Prüfung ließ `deploy` im Pull Request übersprungen. [Green gates / Grüne Prüfungen](https://github.com/benjarogit/CoDCoop/actions/runs/46399940493)
22. **Partial / Teilweise.** Windows packages were built and locally validated. Final acceptance remains open. / Windows-Pakete sind gebaut und lokal geprüft. Endabnahme steht aus.
23. **Partial / Teilweise.** Linux AppImage was built and locally validated. Final acceptance remains open. / Das Linux-AppImage ist gebaut und lokal geprüft. Endabnahme steht aus.
24. **Partial / Teilweise.** On both platforms, candidate 31 passed a fresh command-line install, repair and uninstall. A separate test on each platform passed upgrade from the published 0.6.3 installer and rollback. The Windows guided first-use retry also passed on the exact package: Next and Back, installation, completion through Open CoDCoop, the installed launcher, retained personal files and restored shortcuts. The guided Linux first use opened the exact packaged launcher on a clean profile. The packaged Linux launch-to-play path passed from both launcher windows: Start campaign to Pathfinder, Join campaign, two players on the host and Leave session. The packaged skip-check retest also passed: with the quick check paused, the launcher kept Skip preliminary check available, the session worker verified the required game files and started Pathfinder, and Leave session stopped it. The Windows launch-to-play path remains a separate case. / Kandidat 31 bestand unter Windows und Linux die Neuinstallation, Reparatur und Deinstallation per Kommandozeile. Ein separater Test je Plattform bestätigte das Upgrade vom veröffentlichten 0.6.3-Installer und die Rücknahme. Der geführte Windows-Erstinstallations-Nachtest bestand ebenfalls mit dem exakten Paket: Weiter und Zurück, Installation, Abschluss über „CoDCoop öffnen“, der installierte Launcher, erhaltene persönliche Dateien und wiederhergestellte Verknüpfungen. Die geführte Linux-Erstinstallation öffnete den exakten gepackten Launcher in einem frischen Profil. Der Weg vom Launcher ins Spiel aus beiden Launcher-Fenstern bestand mit dem Paket: Kampagne starten auf Pathfinder, Kampagne beitreten, zwei Spieler am Host und Sitzung verlassen. Der Paketnachtest für die übersprungene Vorprüfung bestand ebenfalls: Bei angehaltener Schnellprüfung blieb „Vorprüfung überspringen“ verfügbar, der Sitzungsprozess prüfte die für den Start erforderlichen Spieldateien und startete Pathfinder, und „Sitzung verlassen“ beendete das Spiel. Der Weg vom Launcher ins Spiel unter Windows bleibt ein eigener Fall. [Linux upgrade and rollback / Linux-Upgrade und Rücknahme](evidence/qa-mainline064-run31/evidence/linux-upgrade-063/result.json) · [Windows upgrade and rollback / Windows-Upgrade und Rücknahme](evidence/qa-mainline064-run31/evidence/windows-upgrade-063/result.json) · [Windows guided first use / Geführte Windows-Erstinstallation](evidence/qa-mainline064-run31/evidence/windows-guided-first-use-retry.json)
25. **Pass / Bestanden.** Distribution is decided and recorded in [licenses and distribution](provenance-0.6.4.md). Benny confirmed on 2026-11-30 that the licenses for all bundled third-party groups are held and that the license, notice and readme files ship as before. The record lists every component with its shipped license file and SHA-256: 75 notice files in the Windows package and 103 in the Linux package, the four campaign readmes, the GPLv3 notice with the corresponding source archive for CoDUO-YAP, and the launcher, Qt and CPython texts. Candidate inventories, hashes, pinned YAP source and repeat builds were checked before. / Die Weitergabe ist entschieden und in [Lizenzen und Weitergabe](provenance-0.6.4.md) festgehalten. Benny hat am 30.11.2026 bestätigt, dass die Lizenzen für alle enthaltenen Fremdgruppen vorliegen und die Lizenz-, Hinweis- und Readme-Dateien weiterhin mitgeliefert werden. Der Nachweis nennt jede Komponente mit ihrer ausgelieferten Lizenzdatei und SHA-256: 75 Hinweisdateien im Windows-Paket und 103 im Linux-Paket, die vier Kampagnen-Readmes, den GPLv3-Hinweis mit dem zugehörigen Quellarchiv für CoDUO-YAP sowie die Launcher-, Qt- und CPython-Texte. Dateilisten, Prüfsummen, verwendeter YAP-Quellstand und wiederholte Builds wurden zuvor geprüft.
26. **Pass / Bestanden.** Both candidate 31 embedded launchers report 0.6.4 with build `6822d3fc`. The package locks and the changelog and release notes at the candidate revision also agree on 0.6.4, and the published changelog is dated 2026-11-30. Tag and release `v0.6.4` use the tested packages. / Beide eingebetteten Launcher von Kandidat 31 melden 0.6.4 mit Build `6822d3fc`. Die Suite-Prüfdateien sowie Änderungsprotokoll und Versionshinweise am Kandidatenquellstand stimmen ebenfalls bei 0.6.4 überein, und das veröffentlichte Änderungsprotokoll trägt das Datum 30.11.2026. Tag und Release `v0.6.4` verwenden die getesteten Pakete. [Version evidence / Versionsnachweis](evidence/qa-mainline064-run31/evidence/version-consistency.json)
27. **Pass / Bestanden.** German and English guides exist for every player workflow. The site gate enforces page and language parity, internal links, anchors, assets, the screenshot manifest and the version values, and it passed on the published revision. That is an automated parity check, not a native-speaker line review. / Für jeden Spielerablauf liegen deutsche und englische Anleitungen vor. Die Website-Prüfung erzwingt Seiten- und Sprachgleichheit, interne Verweise, Anker, Assets, das Screenshot-Verzeichnis und die Versionswerte; sie bestand am veröffentlichten Stand. Das ist eine automatische Gleichheitsprüfung, keine muttersprachliche Zeilenprüfung.
28. **Pass / Bestanden.** The bilingual changelog is dated `0.6.4 · 2026-11-30` and matches the published notes. / Das zweisprachige Änderungsprotokoll trägt das Datum `0.6.4 · 30.11.2026` und entspricht den veröffentlichten Hinweisen.
29. **Pass / Bestanden.** The bilingual release notes describe the published artifacts and now link the license record. / Die zweisprachigen Versionshinweise beschreiben die veröffentlichten Dateien und verweisen jetzt auf den Lizenznachweis.
30. **Pass / Bestanden.** The handoff records the candidate evidence, the published state and the two remaining unverified criteria. / Der Handoff enthält Kandidatennachweise, den Veröffentlichungsstand und die zwei weiterhin nicht geprüften Kriterien.
31. **Pass / Bestanden.** The candidate source, evidence and final release documentation are reconciled; the artifact hashes were re-verified against `SHA256SUMS` before the tag. / Kandidatenquellstand, Nachweise und finale Release-Dokumentation sind abgeglichen; die Prüfsummen der Dateien wurden vor dem Tag erneut gegen `SHA256SUMS` geprüft.
32. **Draft / Entwurf.** This report tracks readiness with outstanding work. / Dieser Bericht erfasst die Release-Reife einschließlich offener Arbeit.
33. **Open / Offen.** Required checks remain outstanding. / Verbindliche Prüfungen stehen aus.
34. **Changed / Geändert.** Release 0.6.4 is published as tag `v0.6.4` on `1e2a1ed8` with the tested candidate 31 packages, after Benny's approval on 2026-11-30. / Release 0.6.4 ist als Tag `v0.6.4` auf `1e2a1ed8` mit den getesteten Paketen von Kandidat 31 veröffentlicht, nach Bennys Freigabe am 30.11.2026.

## Additional acceptance §28 / Ergänzende Abnahme §28

1. **Partial / Teilweise.** The integrated suite passed local installation and play. Full player journey remains open. / Die integrierte Suite bestand lokale Installation und Spieltests. Der vollständige Spielerablauf steht aus.
2. **Implemented, test coverage partial / Umgesetzt, teilweise geprüft.** The combined improved campaign is the default. Verify every integrated change during practical campaign coverage. / Die kombinierte verbesserte Kampagne ist Standard. Integrierte Änderungen im Spielverlauf durchgängig prüfen. The packaged Linux launcher showed the combined campaign as the default with fresh preferences in both languages. The chapter selector appeared under advanced options and offered the combined campaign and direct United Fronts. / Der gepackte Linux-Launcher zeigte in beiden Sprachen mit frischen Einstellungen die kombinierte Kampagne als Standard. Die Auswahl unter den erweiterten Optionen bot die kombinierte Kampagne und den Direktstart von United Fronts. [Packaged launcher UI / Launcher aus dem Paket](evidence/qa-mainline064-run31/evidence/packaged-campaign-choice-run3/result.json)
3. **Implemented, acceptance open / Umgesetzt, Abnahme offen.** The ordinary launcher workflow uses the combined campaign. Verify entry points and any intentional direct chapter controls. / Der normale Launcher-Ablauf nutzt die kombinierte Kampagne. Einstiegspunkte und vorgesehene Abschnittssteuerungen prüfen.
4. **Partial / Teilweise.** Consolidation and documented compatibility paths exist. Complete final legacy inventory review. / Zusammengefasste Abläufe und dokumentierte Kompatibilitätswege sind vorhanden. Schlussprüfung veralteter Bestandteile steht aus.
5. **Partial / Teilweise.** Defaults and connection workflows have been consolidated. Review remaining duplication with the package inventory. / Standardwerte und Verbindungsabläufe wurden zusammengeführt. Verbleibende Doppelungen anhand der Paketdateiliste prüfen.
6. **Partial / Teilweise.** Both updated installer GUIs are packaged. Complete exact-package visual verification. / Beide überarbeiteten Installer-GUIs sind gepackt. Sichtprüfung am exakten Paket abschließen.
7. **Partial / Teilweise.** The guided German Linux install opened the exact packaged launcher on a clean test profile, and the Windows guided first-use retry passed on the exact package through the installed launcher. The installed Linux launcher then hosted Pathfinder and a second installed Linux launcher joined it through the GUI; both games were ready and Leave session stopped them. Complete the Windows launch-to-play workflow. / Die deutsche geführte Linux-Installation öffnete den exakten gepackten Launcher in einem frischen Testprofil, und der geführte Windows-Erstinstallations-Nachtest bestand mit dem exakten Paket bis zum installierten Launcher. Der installierte Linux-Launcher hostete danach Pathfinder und ein zweiter installierter Linux-Launcher trat über die Oberfläche bei; beide Spiele waren bereit und „Sitzung verlassen“ beendete sie. Der Weg vom Launcher ins Spiel unter Windows ist noch abzuschließen.
8. **Partial / Teilweise.** The packaged launcher has the modernized layout. Final review on both OSes is pending. / Der gepackte Launcher enthält das überarbeitete Layout. Schlussprüfung auf beiden Plattformen steht aus.
9. **Partial / Teilweise.** Host and join have contextual steps. Verify each external path from first use. / Hosten und Beitreten zeigen passende Schritte. Jeden externen Weg aus Erstnutzersicht prüfen.
10. **Partial / Teilweise.** Host, join and connection settings are context-dependent. Review state changes and messages on both OSes. / Einstellungen für Host, Gast und Verbindung folgen dem Kontext. Zustandswechsel und Meldungen unter beiden Betriebssystemen prüfen.
11. **Partial / Teilweise.** Default campaign and verification behavior are implemented. Verify automatic defaults on clean user profiles. / Standardkampagne und Prüfverhalten sind umgesetzt. Automatische Standardwerte mit frischen Benutzerprofilen prüfen.
12. **Partial / Teilweise.** Compact high-DPI setup and launcher evidence exists. Complete current artifact and physical display coverage. / Nachweise zu kompaktem Setup und Launcher bei hoher Skalierung liegen vor. Aktuelle Pakete und physische Anzeigen vollständig prüfen.
13. **Partial / Teilweise.** The public site includes bilingual guides and walkthroughs. Review the complete journey and screenshots before deployment. / Die Website enthält zweisprachige Anleitungen und Abläufe. Gesamtablauf und Screenshots vor Bereitstellung prüfen.
14. **Partial / Teilweise.** Both languages are present. Verify final parity across all guides and screenshots. / Beide Sprachen sind vorhanden. Gleichwertigkeit aller finalen Anleitungen und Screenshots prüfen.
15. **Partial / Teilweise.** Local setup lifecycle and game flows ran on Linux/Wine and Windows 11 QEMU. Complete the first-user and external workflows on both. / Lokaler Installationszyklus und Spielabläufe liefen auf Linux/Wine und Windows 11 QEMU. Erstnutzer- und externe Abläufe auf beiden Plattformen abschließen.
16. **Partial / Teilweise.** Existing local regressions passed within their tested scope. Final matrix and CI remain open. / Bestehende lokale Regressionstests bestanden in ihrem geprüften Umfang. Endmatrix und CI stehen aus.
17. **Open / Offen.** Full campaign coverage of the integrated improvements in co-op is pending. / Die vollständige Prüfung der integrierten Verbesserungen in den Koop-Kampagnen steht aus.

The readiness decision depends on the open acceptance results and evidence for redistribution. The local 45-minute session and the targeted original CoD credits-to-Bastogne test passed. The packaged route and the targeted United Fronts maps were checked in both suites. The external matrix requires a verified second Internet path and live Steam session evidence. / Die Bewertung der Release-Reife hängt von den offenen Abnahmen und dem Nachweis zur Weitergabe ab. Der lokale 45-Minuten-Lauf und der gezielte Übergang vom ursprünglichen CoD-Abspann nach Bastogne sind bestanden. Kampagnenfolge und ausgewählte United-Fronts-Karten wurden in beiden Paketen geprüft. Die externe Matrix setzt einen nachgewiesenen zweiten Internetweg und Nachweise mit echten Steam-Sitzungen voraus. [Packaged route](evidence/qa-mainline064-run28/evidence/packaged-campaign-route.json)
