# CoDCoop 0.6.x checkpoint and old acceptance list / Arbeitsstand und alte Abnahmeliste

Archived on 2026-11-30. These sections described intermediate 0.6.x states
and were superseded by the published 0.6.4 release and by
[docs/release-readiness-0.6.4.md](../release-readiness-0.6.4.md). /

Am 30.11.2026 archiviert. Diese Abschnitte beschrieben Zwischenstände von
0.6.x und wurden durch das veröffentlichte Release 0.6.4 und
[docs/release-readiness-0.6.4.md](../release-readiness-0.6.4.md) ersetzt.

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

