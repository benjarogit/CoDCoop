# CoDCoop 0.6 handoff / Übergabe

## Release 0.6.4 / Veröffentlichung 0.6.4

Status as of 2026-11-30 / Stand vom 30.11.2026

Release 0.6.4 is published as tag `v0.6.4` on `1e2a1ed8`, after Benny's
approval on 2026-11-30. The packages are the acceptance-tested candidate 31
artefacts built from `aaca7ff9` with launcher build `6822d3fc`, unchanged and
re-verified against `SHA256SUMS` before the tag.

- Release: https://github.com/benjarogit/CoDCoop/releases/tag/v0.6.4
- Windows ZIP `Install-CoD-Coop-Windows-x86_64.zip`, 1,453,300,057 bytes
- Linux AppImage `Install-CoD-Coop-Linux-x86_64.AppImage`, 1,371,888,120 bytes
- CoDUO-YAP source `CoDUO-YAP-633d5517-source.zip`, 943,961 bytes
- Licences and distribution: [provenance-0.6.4.md](provenance-0.6.4.md)
- Acceptance status: [release-readiness-0.6.4.md](release-readiness-0.6.4.md)

Release 0.6.4 ist als Tag `v0.6.4` auf `1e2a1ed8` veröffentlicht, nach Bennys
Freigabe am 30.11.2026. Die Pakete sind die abnahmegestesteten Artefakte von
Kandidat 31 aus `aaca7ff9` mit Launcher-Build `6822d3fc`, unverändert und vor
dem Tag erneut gegen `SHA256SUMS` geprüft.

Not verified and documented as such / Nicht geprüft und so dokumentiert:
criterion 3 (external and physical connection matrix) needs a second verified
Internet route and physical displays/input; a complete campaign playthrough on
physical hardware is outstanding. Windows path hardening that reached `master`
after the build (`LongRollbackPath`, transaction stamps, resolved parents)
ships with the next build. / Kriterium 3 (externe und physische
Verbindungsmatrix) braucht einen zweiten verifizierten Internetweg sowie
physische Displays und Eingaben; ein vollständiger Kampagnendurchlauf auf
physischer Hardware steht aus. Die Windows-Pfadhärtung, die erst nach dem Bau
auf `master` kam (`LongRollbackPath`, Transaktionsstempel, aufgelöste
Elternpfade), wird mit dem nächsten Build ausgeliefert.

## Earlier cycles / Frühere Zyklen

The 0.6.4 acceptance log and the superseded intermediate states are archived
and kept verbatim so their evidence links stay resolvable:

- [0.6.4 acceptance log and historical checkpoints](archive/HANDOFF-0.6-acceptance-log.md)
- [Superseded 0.6.x checkpoint and old acceptance list](archive/HANDOFF-0.6-checkpoint.md)
- [0.6.3 build readiness](archive/build-readiness-dev5.md)

Das Abnahmeprotokoll für 0.6.4 und die überholten Zwischenstände liegen
unverändert im Archiv, damit ihre Nachweisverweise auflösbar bleiben.

## Start here

Work in `/mnt/intern-1tb/Projekte - Vibe Coding/call-of-duty-coop-mod`.
The move from the previous project path preserved local refs, the worktree
state and the release files.
[Relocation evidence](evidence/qa-mainline064-run31/evidence/project-relocation.json) ·
[Entrypoint checks in the new directory](evidence/qa-mainline064-run31/evidence/project-relocation-smoke.json) ·
[Legacy archive inventory](evidence/legacy-home-cleanup-run1/evidence/relocation.json)
Read [AGENTS.md](../AGENTS.md). The master objective is available on this
host at `~/.codex/attachments/1dccf353-a9a5-4d64-a23c-de81b7b31ee4/goal-objective.md`.
Use the installed Orqen skill at `~/.agents/skills/orqen/SKILL.md`.
Its `project-handoff` command records source context. Actual tests and
independent reviews supply acceptance evidence.

- Release **0.6.4** is published as tag `v0.6.4` for Windows and Linux.
  Two acceptance criteria remain unverified; see the publication status
  below.
- `master` is the working branch and the checkout is clean. The main
  checkout was reconciled with `origin/master`; the pre-reset state stays
  in `archive/pre-reset-2026-11-30` and in one stash entry for audit. Run
  `git status --short --branch` before editing.
- The current packages come from **candidate 31** at
  `aaca7ff93f164504d2152654a2f6c767b74753eb` on
  `release/0.6.4-candidate31-build`. The launcher build is `6822d3fc`.
- Website and release documentation have a newer local ref,
  `release/0.6.4-candidate31-release-notes` at
  `d45b237d5ab7abf3954a8c7e313bbab35b7a3f87`. Its parent includes the
  tested upgrade guide. Keep source and documentation revisions distinct.
- Local release files are under
  `run/qa-mainline064-run31/release-assets/`. That folder contains the
  Windows ZIP, Linux AppImage, corresponding CoDUO-YAP source ZIP and
  `SHA256SUMS`. The large files are hard links to the verified packages.
  Treat them as read-only and recheck hashes against the inventory if
  selecting files for eventual publication.
  [Asset inventory](evidence/qa-mainline064-run31/evidence/candidate-artifact-inventory31.json) ·
  [Checksum verification](evidence/qa-mainline064-run31/evidence/release-assets-sha256sum.log)

## Website automation

`release/0.6.4-site-automation` carried the site sources, the guides and the
screenshot set and is merged into `master`. The shipped pins stayed at their
release revisions: YAP `f9126b51…` in `content/variants.json`, `reviewed_yap_dll` in
`tools/stage_suite.py`, the wheel-event fix in `tools/install-gui.py`, and the
`d45b237d` versions of `CHANGELOG.md`, `docs/release-0.6.4.md` and
`third_party/yap/NOTICE.md`. Do not replace those with other copies.

- `.github/workflows/pages.yml` now builds and checks every relevant pull
  request and deploys on every push to the default branch. The post-deploy step
  fails when a published page returns an error. `workflow_dispatch` remains for
  a manual redeploy.
- `tools/check-project-site.py` checks links and anchors, required pages,
  release asset names and fallback URLs, image integrity, the screenshot
  manifest, private paths, English/German guide parity and the suite version
  against the release notes and `CHANGELOG.md`. A failing check blocks a
  candidate.
- `tools/build-project-site.py` injects `suite_version` from
  `content/variants.json`. The pages work without JavaScript and state that a
  newer version is still in testing while the latest GitHub release differs.
- `docs/screenshots/manifest.json` records launcher build `6822d3fc`, suite
  version `0.6.4` and every guide capture with screen, language and date.
  `tools/capture-guide-screenshots.py` reproduces the launcher views on Linux
  under Xvfb; setup and in-game captures still need the matching platform and a
  game session.

Updating the default branch requires Benny's approval and hosted CI at the
exact revision. The site deploys automatically from `master`.

First hosted result at this revision (pull request #1): the Pages workflow is
green — build and site check 19 seconds, deploy skipped on a pull request as
designed. The development gates were red on Windows: Ubuntu tools and
engine-build passed, `tools (windows-2022)` reported 8 failures and 2 errors of
463 tests, and `native-checker-windows` reported 13 of 14 rollback tests failing
in setup because the native rollback probe returned exit 1 for `record`.

Triage is complete. Two real product defects — a Windows clock-granularity
backup identifier collision and an 8.3 short-root comparison in the native
rollback — plus two Windows path-identity hardenings (desktop menu entry and
engine marker) and one test assumption are fixed. The local suite passes 472
tests; the native rollback probe was cross-compiled and passes 14 of 14 under
Wine, including a short-path `record`. The second hosted run at `1ff9e20f`
passed all four development jobs and the Pages build, with deploy correctly
skipped on the pull request.
[Green development gates](https://github.com/benjarogit/CoDCoop/actions/runs/46399940493) ·
[Pages run](https://github.com/benjarogit/CoDCoop/actions/runs/46399952829) ·
[First red gates](https://github.com/benjarogit/CoDCoop/actions/runs/46394311586) ·
[First Pages run](https://github.com/benjarogit/CoDCoop/actions/runs/46394311683)

## Orqen adapter

Orqen now recognizes this checkout directly. `codex/codcoop-adapter` in
`Projekte - Vibe Coding/Orqen` adds a discovery-only `codcoop` profile with
identity from `content/variants.json` and `tools/stage_suite.py`, the native CI
workflow and a launcher test as required inputs, and `AGENTS.md` plus `docs/` as
instructions. Versioned handoff and release documents are deliberately not
bound, so a release cycle cannot turn a healthy checkout into `incomplete`.
PR #21 merged as `4e7223079bf4aebb30c1bebd74158ac1793ec5d6`, and the pinned
snapshot is installed at that commit. The installed skill lists `codcoop` and
recognizes the checkout with `status: recognized`, `missing: []` and
`execution_authorized: false`. The merged `main` passes 635 tests.

## Publication status

Pull request #1 merged to `master` as `ae983ff6`. The master development gates
are green in all four jobs, GitHub Pages is live, and the deploy smoke test
passed. Orqen PR #21 is merged and the pinned snapshot installed.

Release 0.6.4 is published as tag `v0.6.4` with the tested candidate 31
packages and their `SHA256SUMS`: the Windows ZIP, the Linux AppImage and the
corresponding source archive for CoDUO-YAP. The distribution question is
recorded in [licenses and distribution](provenance-0.6.4.md). The live site
therefore switches from "in testing" to the published release and its
download links.

Two criteria are still not verified and stay documented as such: criterion 3
(external and physical connection matrix) needs a second verified Internet
route and physical displays/input, and a complete campaign playthrough on
physical hardware is still outstanding. The published packages are otherwise
the acceptance-tested candidate 31 artefacts, and their hashes match
`SHA256SUMS`.

## What candidate 31 establishes

- Both installer rebuilds and archive integrity checks passed. The
  installed packages passed local install, repair and uninstall checks
  through the command-line paths. Upgrade from published v0.6.3 and
  rollback passed on both platforms with personal test files retained.
  Linux also passed German graphical setup via the extracted AppImage’s
  AppRun and opened the installed launcher on private Xvfb.
  [Installer rebuild](evidence/qa-mainline064-run31/evidence/installer-rebuild.json) ·
  [Linux upgrade](evidence/qa-mainline064-run31/evidence/linux-upgrade-063/result.json) ·
  [Windows upgrade](evidence/qa-mainline064-run31/evidence/windows-upgrade-063/result.json) ·
  [Linux graphical setup](evidence/qa-mainline064-run31/evidence/linux-appimage-gui-first-use/result.json)
- All four local direct-UDP Windows/Linux host–guest combinations passed.
  Linux-only used four players. The mixed runs used the Windows 11 QEMU VM
  and a Linux/Wine guest or host. This evidence covers local play.
  [Local platform matrix](evidence/qa-mainline064-run31/evidence/local-platform-matrix31.json)
- The installed UO-engine startup recovery passed in native Windows and
  under Linux/Wine with existing settings retained. The original CoD
  hardware-change path still needs its own runtime check.
  [Windows recovery](evidence/qa-mainline064-run31/evidence/windows-hardware-recovery.json) ·
  [Linux recovery](evidence/qa-mainline064-run31/evidence/startup-recovery-linux-run2/result.json)
- The corrected packaged nameplate checks passed on both platforms. The
  Linux/Wine retry drew teammate labels from 450 through 1,150 game units,
  skipped the label at the occluded 1,400-unit placement and at the
  1,640-unit projection cutoff, and restored it after the guest rejoined in
  slot 2 with both name slots synchronized. The native Windows 11 QEMU
  runtime passed the same geometry, restart and slot checks at 800×600. All
  game processes exited normally and both fixtures were removed.
  [Linux retry](evidence/qa-mainline064-run31/evidence/nameplate-geometry-retry/result.json) ·
  [Windows runtime](evidence/qa-mainline064-run31/evidence/windows-nameplate-runtime/result.json)
- The Linux checkpoint save/reload and the Windows guided first-use retry
  passed on candidate 31. The host reloaded the saved UO Training
  checkpoint and the guest rejoined the restored session. The guided
  Windows setup advanced with Next and Back, installed, completed through
  Open CoDCoop, opened the exact packaged launcher, retained two personal
  test files and restored the original shortcuts.
  [Checkpoint](evidence/qa-mainline064-run31/evidence/installed-checkpoint/result.json) ·
  [Guided first use](evidence/qa-mainline064-run31/evidence/windows-guided-first-use-retry.json)
- The mixed Windows-host UO credits handoff passed. The host reported the
  end of the credits after 621.0 s, both workers restarted in 5.3 s and
  both players were ready in the United Fronts Intro after 24.2 s. All four
  game processes exited normally and both fixtures were removed. The first
  attempt had timed out only because a concurrent unit held the shared
  Linux fixture lock.
  [Mixed credits](evidence/qa-mainline064-run31/evidence/windows-host-credits/mixed-credits-reconnect.json)
- The installed Linux launcher passed the launcher-to-play path through
  the packaged GUI. One launcher started Pathfinder with Start campaign, a
  second launcher joined with Join a game at `127.0.0.1:28960`, the host
  reported two players, both games were render-ready and Leave session
  stopped both. The test used the exact AppImage and installed launcher
  hashes on private Xvfb displays with loopback UDP.
  [Launcher to play](evidence/qa-mainline064-run31/evidence/launcher-to-play-retry31/result.json)
- The packaged Linux launcher kept Skip preliminary check available while
  the quick check was paused. The click handed over to the session worker,
  which reported Checking the game files required to start…, started
  Pathfinder, and stopped through Leave session with the lock removed. The
  fixture was removed and the frame with the verification status is kept
  as evidence.
  [Skip check](evidence/qa-mainline064-run31/evidence/skip-preliminary-linux31/result.json)
- Local Linux source tests ran 472 cases with 55 skips. The
  [release-readiness report](release-readiness-0.6.4.md) links detailed
  evidence and documents checked platforms, builds and remaining cases.
  [Exact source test](evidence/qa-mainline064-run31/evidence/exact-qa-followup-linux/result.json)

## Running work and next actions

**QA trees purged / QA-Bäume gelöscht.** After the release, the disposable
trees under `run/` were deleted: 447 runs, about 264 GB. Every document now
cites its proof under [docs/evidence](evidence) with size and SHA-256 in the
[manifest](evidence/manifest.json), and the candidate 31 reproduction scripts
are kept in [qa/0.6.4](../qa/0.6.4/README.md). Older cycle documents still
name `run/...` paths in prose; those trees are gone by design. Free space on
`/mnt/intern-1tb` after the purge: 481 GB.

Nach dem Release wurden die flüchtigen Bäume unter `run/` gelöscht: 447 Läufe,
rund 264 GB. Jedes Dokument verweist jetzt auf seinen Nachweis unter
[docs/evidence](evidence) mit Größe und SHA-256 im
[Manifest](evidence/manifest.json); die Reproduktionsskripte von Kandidat 31
liegen in [qa/0.6.4](../qa/0.6.4/README.md). Ältere Zyklusdokumente nennen
weiterhin `run/...`-Pfade im Fließtext; diese Bäume sind bewusst entfernt.
Freier Speicher auf `/mnt/intern-1tb` nach dem Aufräumen: 481 GB.

**Übergabestand.** Der 45-Minuten-Dauertest mit Kandidat 31 ist bestanden.
Beide Spieler blieben während 270 Messpunkten in der lokalen Mission.
Beide Spielprozesse endeten regulär, die Testumgebung wurde entfernt. Der
Weg vom installierten Linux-Launcher ins Spiel bestand mit zwei
Launcher-Fenstern (Pathfinder hosten und beitreten). Der Paketnachtest
für „Vorprüfung überspringen“ bestand ebenfalls: Der Launcher prüfte die
erforderlichen Spieldateien beim Sitzungsstart und startete Pathfinder.
[Dauertest](evidence/qa-mainline064-run31/evidence/installed-session-soak/result.json)

The existing units are sequential. Check their authoritative state first.
Start a retry only after confirming the existing job has stopped and
reading its logs. After the 45-minute run, each following unit waits for the
preceding unit to finish.

```sh
systemctl --user list-units --all --no-legend --plain 'codcoop-064-*31*.service' |
  awk '{print $1, $3, $4}'
tail -1 run/qa-mainline064-run31/evidence/installed-session-soak/samples.jsonl
```

1. Collect results from the candidate 31 chain. It ran the local soak,
   original CoD credits, Linux nameplate geometry, Windows nameplates,
   Linux launcher-to-game flow, Windows guided first use retry, mixed UO
   credits to United Fronts, then Linux checkpoint save and restore, with
   retries for the nameplate, mixed-credits and launcher-to-play cases. All
   units are inactive now and the results are recorded in the readiness
   report. The QA folder contains the test scripts. To identify a unit’s
   script and dependencies, run `systemctl --user show <unit> -p ExecStart`.
   Check each exit receipt, evidence JSON, actual assertions and cleanup
   before relying on a pass. Earlier candidate results remain useful
   comparison evidence.
2. Complete broader campaign play and transitions, synchronization and
   reconnect checks, display and input on physical systems, and proper
   Windows/Linux clean first-use coverage. Verify hosted CI at the
   selected release source revision. Keep the complete acceptance list
   from the objective and the readiness report.
3. Repeat physical LAN and the external cases with the final packages.
   Test both host roles, separate Tailscale accounts with device sharing,
   direct public IPv4 over two verified egress routes, and the Steam
   address, friends list and invite independently. For Steam also test
   the guest game closed through successful mission arrival. Earlier
   preview tests are recorded. The latest candidate route check found
   a single wired egress and Windows QEMU over host NAT.
   [External preflight](evidence/qa-mainline064-run31/evidence/external-connectivity-preflight.json)
4. **Closed / Geschlossen.** The distribution question is decided and
   recorded in [licenses and distribution](provenance-0.6.4.md). Benny
   confirmed on 2026-11-30 that the licenses for all bundled third-party
   groups are held and that the license, notice and readme files ship as
   before. That record lists every component with its shipped license file
   and SHA-256, including the four campaign readmes, the GPLv3 notice and
   corresponding source for CoDUO-YAP, and the launcher, Qt and CPython
   notices. The shipped campaign PK3s still match the GitHub Extras ZIP
   members by SHA-256 and the complete GitHub ZIP matches its pinned digest.
   [GitHub fallback digest comparison](evidence/qa-mainline064-run31/evidence/campaign-mod-fallback-sha25631.json) ·
   [Third-party inventory](evidence/qa-mainline064-run31/evidence/candidate31-distribution-input-groups.json) ·
   [Runtime locks](evidence/qa-mainline064-run31/evidence/runtime-lock-windows.json)
5. **Done / Erledigt.** The published packages are the tested candidate 31
   artefacts built from `aaca7ff9`; their SHA-256 values are unchanged and
   were re-verified against `SHA256SUMS` before the tag. `master` carries
   later Windows path hardening (`LongRollbackPath`, transaction stamps,
   resolved parents) that reached the branch through the hosted-CI triage
   after the packages were built. It is covered by the native probe, CI and
   hosted runs, but it is not part of the 0.6.4 binaries; it ships with the
   next build. The release notes therefore make no claim about it.

For packaged QA use isolated Wine displays or the dedicated QA VM. Check
space before and after heavy work, and follow the retention rules in
AGENTS.md. Keep the evidence and avoid rerunning a live job.

## Website and product decisions

The bilingual GitHub Pages site was updated locally throughout 0.6.4
development. Revision `d45b237d` passed Chromium checks across eight pages
and 284 internal references. This covers active guide navigation,
terminal-copy buttons, screenshot viewers, the new upgrade/rollback
section and platform download selection and counts with mocked GitHub
release data. The implemented GitHub API request updates the published
version, date, platform downloads and counts at page load. GitHub Pages is now
enabled with `build_type: workflow`; the site is live at
https://benjarogit.github.io/CoDCoop/ and the deploy smoke test passed at
`ae983ff6`. The page reads the latest GitHub release at load time and shows its date
and platform downloads. With `v0.6.4` published the "in testing" note is
hidden. The release notes link to
setup headings on `master`, so those guides must be available there when
the notes become public. Keep player documentation and screenshots
aligned in German and English as UI changes.
[Browser evidence](evidence/qa-mainline064-run31/evidence/site-browser-release-notes-exact.json) ·
[Pages build](../.github/workflows/pages.yml)
The local Chromium test also verified both languages against the live
GitHub API for v0.6.3 after the move.
[Live API test](evidence/qa-mainline064-run31/evidence/site-browser-live-release31-run2.json)

The normal player path is the combined improved campaign through Call of
Duty, United Offensive and United Fronts. The user wants the fully
integrated campaign and consistent launcher features across platforms.
Stability, display, input and existing campaign support take priority.
Better Bangs is the first optional mod candidate. Beyond Rostov and
Market Garden are the next named campaign priorities. The Windows/Linux
Rust migration for setup and launcher is requested. The current
candidate still uses the existing Python/Qt launcher, with C++ setup on
Windows and Python/Qt setup on Linux. Carry those decisions forward
without folding them into already verified implementation claims.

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
