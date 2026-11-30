# CoDCoop 0.6.4 QA scripts / QA-Skripte

The files in this folder are the reproduction scripts of the accepted 0.6.4
candidate 31 run. They were taken from `run/qa-mainline064-run31/` before the
disposable QA trees were deleted; the complete game copies, staged suites and
installers in that folder were not preserved.

- Evidence for every documented claim is archived under
  [`docs/evidence/`](../../docs/evidence) with size and SHA-256 in
  [`manifest.json`](../../docs/evidence/manifest.json).
- The acceptance record is
  [`docs/release-readiness-0.6.4.md`](../../docs/release-readiness-0.6.4.md);
  the cycle log is
  [`docs/archive/HANDOFF-0.6-acceptance-log.md`](../../docs/archive/HANDOFF-0.6-acceptance-log.md).
- The scripts expect a prepared QA tree. Recreate one with the tools in
  `tools/`; paths inside the scripts refer to the original run folder.

Die Dateien in diesem Ordner sind die Reproduktionsskripte des abgenommenen
Laufs von Kandidat 31 (0.6.4). Sie stammen aus `run/qa-mainline064-run31/`,
bevor die flüchtigen QA-Bäume gelöscht wurden; vollständige Spielkopien,
vorbereitete Suites und Installer aus diesem Ordner wurden nicht aufbewahrt.

- Die Nachweise zu jeder dokumentierten Aussage liegen unter
  [`docs/evidence/`](../../docs/evidence), mit Größe und SHA-256 in
  [`manifest.json`](../../docs/evidence/manifest.json).
- Das Abnahmeprotokoll ist
  [`docs/release-readiness-0.6.4.md`](../../docs/release-readiness-0.6.4.md);
  das Zyklusprotokoll ist
  [`docs/archive/HANDOFF-0.6-acceptance-log.md`](../../docs/archive/HANDOFF-0.6-acceptance-log.md).
- Die Skripte erwarten einen vorbereiteten QA-Baum. Er lässt sich mit den
  Werkzeugen in `tools/` neu aufbauen; Pfade in den Skripten verweisen auf den
  ursprünglichen Lauf-Ordner.

## Scripts / Skripte

| Script | Purpose / Zweck |
| --- | --- |
| `candidate_session_soak.py` | 45-minute installed session soak / 45-Minuten-Dauertest |
| `exercise-launcher-to-play.py`, `run-installed-four-player.py` | launcher to in-game flow, four players / Launcher bis ins Spiel, vier Spieler |
| `exercise-installed-nameplates.py` | packaged nameplate geometry / Namensanzeigen im Paket |
| `checkpoint_play.py` | checkpoint save and reload / Checkpoint speichern und laden |
| `run-installed-cod1-credits.py`, `run-mixed-credits-retry31.py` | credits and campaign handoff / Abspann und Kampagnenwechsel |
| `run-windows-host-credits.py` | mixed Windows-host credits run / gemischter Lauf mit Windows-Host |
| `test-linux-upgrade.py` | upgrade from 0.6.3 with rollback / Update von 0.6.3 mit Rücknahme |
| `audit-package-contents.py`, `check-linux-setup-wheel.py`, `check-packaged-campaign-choice.py` | package content and setup checks / Paketinhalt und Setup-Prüfungen |
| `stage-after-launchers.sh`, `build-packages-after-stage.sh`, `build-windows-delta.py`, `stage-windows-delta.py` | staging and packaging / Staging und Paketierung |
| `run-bilingual-site-release-notes-qa.sh` | bilingual site and release-notes check / zweisprachige Website- und Release-Prüfung |
| `retire-project-path-alias.py` | path relocation cleanup / Aufräumen nach dem Pfadumzug |
