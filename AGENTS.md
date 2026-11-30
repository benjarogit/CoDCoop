# AGENTS.md — CoDCoop

## Documentation languages

Use English as the default repository language. Keep player instructions for
installation, configuration, and play equivalent in English and German. Update
both language versions when changing a player workflow. Keep the changelog and
release notes bilingual.

## Upstream integration

For each development or release cycle, run `tools/upstream_check.sh` and review
incoming commits from these sources:

- [TheTiranix/CoDCoop](https://github.com/TheTiranix/CoDCoop) is the direct upstream.
- [Clippy95/CoDUO-YAP](https://github.com/Clippy95/CoDUO-YAP) is the United Offensive plugin upstream. Compare with the pinned integration.
- [opencoduo/coduomp](https://github.com/opencoduo/coduomp) is a related United Offensive multiplayer engine. Review its fixes and tests for applicability to campaign co-op.

Cherry-pick compatible commits and necessary dependencies with `-x` where
the code and licensing apply. Port compatible fixes when the runtime boundary
differs and record the source commit. Keep YAP changes under the component's
license and record matching-source provenance for any binary change. Check
license coverage before reusing source from a related project. Record review
decisions, any affected player workflows, and the exact platforms, transport,
and builds actually tested.

## Release acceptance

Add user-reported findings to the current release section in `docs/HANDOFF-0.6.md`
as they are reported. Record the observed build, platform, reproduction steps or
evidence, and whether a fix and packaged retest are still pending. Keep the
connection test result with its actual host, guest, transport, and topology.
Update this handoff before planning the release.

## Project website

The website publishes automatically. A push to the default branch that touches
`site/`, the setup/connect/Linux guides, `docs/screenshots/`, the release notes,
`CHANGELOG.md`, `content/variants.json` or the site tools builds, checks and
deploys. Pull requests run the same build and checks without deploying. There is
no manual deploy step.

`tools/check-project-site.py` must pass before a release candidate is announced.
It verifies links and anchors, English/German guide parity, required pages,
release asset names, image integrity, private paths and the suite version. Do not
publish a candidate whose site check fails.

`docs/screenshots/manifest.json` carries the launcher build, suite version, screen,
language and date for every guide image. Refresh the affected captures in the same
change as any launcher, setup or guide step, and record the new build there.
`tools/capture-guide-screenshots.py` reproduces the launcher views on Linux under
Xvfb; setup and in-game captures still need the matching Windows/Linux setup and a
game session.

## Disk space and QA cleanup

`run/` holds disposable QA work and is listed in `.gitignore`. QA runs can
create complete game copies under `run/<tag>/host/`, `join1/`, `join2/`,
`prefix/`, and `runtime/`, taking about 15 GB per run. In a previous incident,
266 runs took about 596 GB and left only 15 GB free on `/mnt/intern-1tb`.

### Interactive workstation

Keep the host desktop usable during QA. Use a private display or the existing
VM for graphical game tests. Run heavyweight game checks sequentially, lower
their scheduling priority when practical, and cap the frame rate for tests
that do not measure rendering performance. When an actual desktop Steam
interaction is necessary, target only the QA game window.

### Before each QA run

```bash
df -h /mnt/intern-1tb           # Clean up before starting if less than 60 GB is free
home-cleanup --cod-status       # Count QA runs and show the largest ones
```

### After each QA run, in the same session

1. Copy `result.json`, `provenance.json`, `*.log`, `tree-watch.json`,
   and `*-proof.json` to `run/<tag>/evidence/`.
2. Remove the temporary copies in `run/<tag>/{host,join1,join2,join3,prefix,runtime}`.
3. Run `home-cleanup --cod-runs` for runs that are no longer needed. Follow the
   protections below.

Treat a run older than 12 hours with no reference in `docs/` as disposable,
subject to the cleanup protections.

### Run names

Use `run/<family><n>`, such as `qa-noville-m1-union1` through
`qa-noville-m1-union7`. The cleanup tool uses the numeric suffix to group runs
and keeps the newest N members of each family. Avoid names such as
`switch-protocol9-bundled-final-final`.

### Cleanup commands

```bash
home-cleanup --cod-status
home-cleanup --cod-runs --dry-run          # Preview what would be deleted
home-cleanup --cod-runs                    # Remove superseded QA runs
home-cleanup --cod-runs --keep 2 --max-age-d 7
```

The cleanup tool protects runs referenced as `run/<name>` in `docs/`, `notes/`,
`README*.md`, or `CHANGELOG.md`. It also protects runs younger than
`--min-age-h` (12 hours by default) and stops if a process is using a run.

| Free space on `/mnt/intern-1tb` | Required action |
| --- | --- |
| More than 100 GB | Normal QA operation |
| 60–100 GB | Run `home-cleanup --cod-runs` before starting the next QA run |
| Under 60 GB | Clean up before starting any new QA run |
| Under 20 GB | Emergency cleanup of old run families with `--keep 1 --max-age-d 3` |

### Protected files

- Keep `run/<tag>/evidence/` and runs referenced in the documentation.
- Ask before removing anything from `game/` or `build/`.
- Leave `run/` in place while a Wine, Xvfb, or QA process is running.

### Reporting

Every final QA report includes the free space from `df -h /mnt/intern-1tb`
and confirms whether the test run was cleaned up.
