# CoDCoop 0.6.4 agent handoff

## Start here

Work in `/mnt/intern-1tb/Projekte - Vibe Coding/call-of-duty-coop-mod`.
The previous project path is a temporary symlink for queued QA jobs. The
move preserved local refs, the worktree state and the release files.
[Relocation evidence](../run/qa-mainline064-run31/evidence/project-relocation.json) ·
[Entrypoint checks in the new directory](../run/qa-mainline064-run31/evidence/project-relocation-smoke.json)
The legacy CoDCoop notes and PR prototype were moved out of the
separate `home-cleanup` directory.
[Legacy archive inventory](../run/legacy-home-cleanup-run1/evidence/relocation.json)
The desktop task may open in the separate `home-cleanup` project. Read [AGENTS.md](../AGENTS.md) and the
[full handoff](HANDOFF-0.6.md). The master objective is available on this
host at `/home/benny/.codex/attachments/1dccf353-a9a5-4d64-a23c-de81b7b31ee4/goal-objective.md`.
Use the installed Orqen skill at `/home/benny/.agents/skills/orqen/SKILL.md`.
Its `project-handoff` command records source context. Actual tests and
independent reviews supply acceptance evidence.

- The last public release is **v0.6.3**. The goal is a verified **0.6.4**
  release candidate for Windows and Linux. Publication requires Benny's
  explicit approval.
- Local `master` is at `44c38d14` and has substantial tracked and untracked
  work. Inspect `git status --short --branch` before editing. Preserve
  existing changes and use the exact candidate refs for comparisons.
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
  [Asset inventory](../run/qa-mainline064-run31/evidence/candidate-artifact-inventory31.json) ·
  [Checksum verification](../run/qa-mainline064-run31/evidence/release-assets-sha256sum.log)

## Website automation branch

`release/0.6.4-site-automation` is based on `d45b237d` and carries the site
sources, the guides and the screenshot set. The QA documentation from this
working tree was carried over; the shipped pins stayed at their release
revisions: YAP `f9126b51…` in `content/variants.json`, `reviewed_yap_dll` in
`tools/stage_suite.py`, the wheel-event fix in `tools/install-gui.py`, and the
`d45b237d` versions of `CHANGELOG.md`, `docs/release-0.6.4.md` and
`third_party/yap/NOTICE.md`. Do not replace those with working-tree copies.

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

Updating the default branch and publishing the site still require Benny's
explicit approval. The branch must pass hosted CI at its exact revision first.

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
  [Installer rebuild](../run/qa-mainline064-run31/evidence/installer-rebuild.json) ·
  [Linux upgrade](../run/qa-mainline064-run31/evidence/linux-upgrade-063/result.json) ·
  [Windows upgrade](../run/qa-mainline064-run31/evidence/windows-upgrade-063/result.json) ·
  [Linux graphical setup](../run/qa-mainline064-run31/evidence/linux-appimage-gui-first-use/result.json)
- All four local direct-UDP Windows/Linux host–guest combinations passed.
  Linux-only used four players. The mixed runs used the Windows 11 QEMU VM
  and a Linux/Wine guest or host. This evidence covers local play.
  [Local platform matrix](../run/qa-mainline064-run31/evidence/local-platform-matrix31.json)
- The installed UO-engine startup recovery passed in native Windows and
  under Linux/Wine with existing settings retained. The original CoD
  hardware-change path still needs its own runtime check.
  [Windows recovery](../run/qa-mainline064-run31/evidence/windows-hardware-recovery.json) ·
  [Linux recovery](../run/qa-mainline064-run31/evidence/startup-recovery-linux-run2/result.json)
- The corrected packaged nameplate checks passed on both platforms. The
  Linux/Wine retry drew teammate labels from 450 through 1,150 game units,
  skipped the label at the occluded 1,400-unit placement and at the
  1,640-unit projection cutoff, and restored it after the guest rejoined in
  slot 2 with both name slots synchronized. The native Windows 11 QEMU
  runtime passed the same geometry, restart and slot checks at 800×600. All
  game processes exited normally and both fixtures were removed.
  [Linux retry](../run/qa-mainline064-run31/evidence/nameplate-geometry-retry/result.json) ·
  [Windows runtime](../run/qa-mainline064-run31/evidence/windows-nameplate-runtime/result.json)
- The Linux checkpoint save/reload and the Windows guided first-use retry
  passed on candidate 31. The host reloaded the saved UO Training
  checkpoint and the guest rejoined the restored session. The guided
  Windows setup advanced with Next and Back, installed, completed through
  Open CoDCoop, opened the exact packaged launcher, retained two personal
  test files and restored the original shortcuts.
  [Checkpoint](../run/qa-mainline064-run31/evidence/installed-checkpoint/result.json) ·
  [Guided first use](../run/qa-mainline064-run31/evidence/windows-guided-first-use-retry.json)
- The mixed Windows-host UO credits handoff passed. The host reported the
  end of the credits after 621.0 s, both workers restarted in 5.3 s and
  both players were ready in the United Fronts Intro after 24.2 s. All four
  game processes exited normally and both fixtures were removed. The first
  attempt had timed out only because a concurrent unit held the shared
  Linux fixture lock.
  [Mixed credits](../run/qa-mainline064-run31/evidence/windows-host-credits/mixed-credits-reconnect.json)
- The installed Linux launcher passed the launcher-to-play path through
  the packaged GUI. One launcher started Pathfinder with Start campaign, a
  second launcher joined with Join a game at `127.0.0.1:28960`, the host
  reported two players, both games were render-ready and Leave session
  stopped both. The test used the exact AppImage and installed launcher
  hashes on private Xvfb displays with loopback UDP.
  [Launcher to play](../run/qa-mainline064-run31/evidence/launcher-to-play-retry31/result.json)
- The packaged Linux launcher kept Skip preliminary check available while
  the quick check was paused. The click handed over to the session worker,
  which reported Checking the game files required to start…, started
  Pathfinder, and stopped through Leave session with the lock removed. The
  fixture was removed and the frame with the verification status is kept
  as evidence.
  [Skip check](../run/qa-mainline064-run31/evidence/skip-preliminary-linux31/result.json)
- Local Linux source tests ran 472 cases with 55 skips. The
  [release-readiness report](release-readiness-0.6.4.md) links detailed
  evidence and documents checked platforms, builds and remaining cases.
  [Exact source test](../run/qa-mainline064-run31/evidence/exact-qa-followup-linux/result.json)

## Running work and next actions

**Übergabestand.** Der 45-Minuten-Dauertest mit Kandidat 31 ist bestanden.
Beide Spieler blieben während 270 Messpunkten in der lokalen Mission.
Beide Spielprozesse endeten regulär, die Testumgebung wurde entfernt. Der
Weg vom installierten Linux-Launcher ins Spiel bestand mit zwei
Launcher-Fenstern (Pathfinder hosten und beitreten). Der Paketnachtest
für „Vorprüfung überspringen“ bestand ebenfalls: Der Launcher prüfte die
erforderlichen Spieldateien beim Sitzungsstart und startete Pathfinder.
[Dauertest](../run/qa-mainline064-run31/evidence/installed-session-soak/result.json)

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
   [External preflight](../run/qa-mainline064-run31/evidence/external-connectivity-preflight.json)
4. **Closed / Geschlossen.** The distribution question is decided and
   recorded in [licenses and distribution](provenance-0.6.4.md). Benny
   confirmed on 2026-11-30 that the licenses for all bundled third-party
   groups are held and that the license, notice and readme files ship as
   before. That record lists every component with its shipped license file
   and SHA-256, including the four campaign readmes, the GPLv3 notice and
   corresponding source for CoDUO-YAP, and the launcher, Qt and CPython
   notices. The shipped campaign PK3s still match the GitHub Extras ZIP
   members by SHA-256 and the complete GitHub ZIP matches its pinned digest.
   [GitHub fallback digest comparison](../run/qa-mainline064-run31/evidence/campaign-mod-fallback-sha25631.json) ·
   [Third-party inventory](../run/qa-mainline064-run31/evidence/candidate31-distribution-input-groups.json) ·
   [Runtime locks](../run/qa-mainline064-run31/evidence/runtime-lock-windows.json)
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
`ae983ff6`. Because the latest GitHub release is still v0.6.3, the page shows
"Next version 0.6.4 in testing" and falls back to the v0.6.3 downloads. When
the release is published, recheck the Windows, Linux, source and
checksum links against the approved release. The release notes link to
setup headings on `master`, so those guides must be available there when
the notes become public. Keep player documentation and screenshots
aligned in German and English as UI changes.
[Browser evidence](../run/qa-mainline064-run31/evidence/site-browser-release-notes-exact.json) ·
[Pages build](../.github/workflows/pages.yml)
The local Chromium test also verified both languages against the live
GitHub API for v0.6.3 after the move.
[Live API test](../run/qa-mainline064-run31/evidence/site-browser-live-release31-run2.json)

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
