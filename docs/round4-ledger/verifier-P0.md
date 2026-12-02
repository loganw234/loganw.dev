# verifier-P0: round 4's P0, verified at 0e1e98e

Escalation: I sent 'verifier-P0: test escalation' to the lead with SendMessage at the start of this pass; my runtime can message. Who verified: verifier-P0 (Haiku), on the lead's own commit, so this report is not held.


## 2026-12-02 04:44:50 -0700 - verifier-P0 report on 0e1e98e: NOT READY on three defects

Measured:

Setup. Worktree at <scratch>/r4-verifier-P0/loganw.dev, detached at 0e1e98e, clean. With LOGANW_REPOS set to <repos> and LOGANW_FETCH=1, Python 3.12.15: build.py --check: 43 files as the pins render; --numbers: 0 problems, 5420 marks; --links: 0; --local-only: 0; --verify-facts: 3252 read again and the same, 60 stated, 0 skipped. No gate run: my list needed no stage the quick commands lack.

1. Pins. gh api repos/loganw234/<name>/commits/HEAD for the 12 changed or new pins: all 12 exist; heads equal the pins for ten. cft-rebound's pin 6137773 is 12 commits behind main b4df656 (committed 2026-12-01 23:56 -0700, after the snapshot's 20:31 -0700 stamp). Undertone's pin 8ee0978 is one behind main 15c5ba0 (after the snapshot). Both pins were the mains at the snapshot's time. The snapshot's pins block equals pins.json for all 30 repos; pins.json names the snapshot exactly. Workflow classes read at the pins: muse-softfloat ci.yml "Library CI" (verifies); edsdk-bridge ci.yml "CI" runs tools/check.py and --control (verifies); Portal-ML ci.yml "CI" runs tools/check.py --control (verifies); cft-fp256 gates.yml runs pytest (verifies); its pages.yml deploys.
   DEFECT (classing): cft-rebound's ci is classed verifies, but at its pin 6137773 the repository has no .github directory (git ls-tree -r --name-only 6137773 lists no workflow). ci.yml first appears after the pin, at b4df656. facts.check_workflows compares classes only with the snapshot's listing, so the build passes. Page effect now nil: last_verified counts runs only at the pin or an ancestor, none is, and the page's "Last verified: 2026-09-14" comes from the ledger.
   DEFECT (dash reason, a judgement): ML-AirHockey's pages.yml runs node tools/check.ts 2>&1 | tee check.log, then grep -q '^VERDICT: PASS' check.log, before deploying; ProbeTab's pages.yml runs node --test app/test/*.test.ts. Both are classed deploys only (one class per workflow). The map rows show a dash with the reason "no workflow of it verifies", which is not true of what those workflows run. The lead's call: the class or the reason.

2. Requotes. At 6137773, docs/VALIDATION.md lines 124, 3639, 2706 and 3071 are the headings P0 names; at 039e3c3, lines 123, 3638, 2705 and 3070 are the same entries. CLAUDE.md costs at 6137773: check-quick "42 min cold, 13 s warm", check-light "63 min cold", check "2 h 52 min" and "3 h 17 min"; the old "5 s warm" is at 039e3c3. Muse's README quotes at b78af18 match the patterns. Confirmed: no sentence around a quote claims more than its source.

3. Map & Ledger rows. Each new README at its pin matches its cell: cft-debris "held to the methods of ... HonestFramework ... ParcelRound"; toy "Thirteen cartridges so far"; ProbeTab "Status, 2026-12-01: Phase 0 ..."; ML-AirHockey "Phase 0, the headless spike, measured (2026-11-26)", and 210 weights in docs/PHASE0.md; Undertone "Round 7 is done", 2026-12-01. Portal-ML's row quotes CHANGELOG 1.0.0 (2026-11-27) "First full 4-layer core release". edsdk-bridge's newest entry is its last heading, line 289, 2026-12-01. Undertone's dash is true (no workflow, no declared ledger line). The ProbeTab and ML-AirHockey dashes: see 1. Otherwise confirmed.

4. Edges. All six patterns are found at their pins: cft-debris README line 5 ("Round DEBRIS-I wrote M1's force model as a cft program, run on libcft's software executor"); toy "Built on ... (vendored as a pinned submodule at its sealed v1.0.0 tag)"; Undertone line 79 "Under two methods of the owner's: HonestFramework ... and ParcelRound ..."; cft-debris "held to the methods of" for both. Confirmed.

5. Layouts. An ad-hoc SVG check of public/map-ledger.html (both maps' 28 nodes; labels at 11px, 0.6 em per character, 11.08 above and 3.32 below the baseline; markers 7x7): 0 labels past the viewBox, 0 label-on-label, 0 label-on-marker, 0 label nearer another marker than its own. Self-test: a planted label moved onto another node's marker was caught. Build: a copy with ParcelRound's narrow_row set to 9 was refused by name: "the map's node ParcelRound has narrow_row 9; its lane has rows 0 to 3". Not checked: real browser text widths, and the wide map's font size (I assumed 11px). The mapgen comments I read match the code.

6. Dossiers. git diff 83b075c HEAD -- site/pages/_dossier.py changes only prove_it_wrong_opening; list order is untouched. "Cheapest first" is gone from public/ (the phrase remains in a comment in _dossier.py). Confirmed.

7. Resume. be0653b site/nightly.json: newest night 32, date 2026-11-30; totals nights 32, cases 99753655317762, disagreements 0 (the totals object at line 3806). public/resume.txt line 21: "nightly sweeps to 2026-11-30: 32 nights, 99,753,655,317,762 cases, 0 disagreements". resume.pdf has 2 pages. Confirmed.

8. Method and Record. Muse at b78af18: 221 commits, each with one Co-Authored-By Muse Code trailer; Method's 221/221 is counted by commit. Record: Undertone's headings 48, edsdk-bridge's 10; the rows' lines and titles match the headings (Undertone 11, 43, 2943, 2990; edsdk 9 to 289). Confirmed.

9. SPEC decisions 57 to 62 against lead.md's twelve answers and the approval (stamps 19:51:59, 19:54:18, 19:57:31, 03:08:58): the quotes match word for word.
   DEFECT (decision 59): "eight verified rounds" is in the option the decision quotes. 969b8f4's README names thirteen rounds, DEBRIS-A to DEBRIS-M, and states no count of verified rounds. Unread at the pin.
   Side note (decision 60): "move to their mains" was true at the snapshot; cft-rebound's main is now 12 ahead of its pin.

10. Commit message. Checked the pins, the requotes, the rows, the edges, the Record counts, the resume and the SPEC claim. Side note: "the axis is 1100 long, not 900": NARROW_Y1 is the axis end, 1100; the axis runs 232 to 1100 (868 long; it was 668). "Checked in a browser" not reproduced.

11. Anything else. The snapshot is a committed file that names private repositories (visibility PRIVATE); some such names also appear in published public/facts.json and two pages, unchanged from 83b075c. The privacy stage passes; not determined whether each is read by the site. Not P0's change; names not repeated here.

Verdict: NOT READY. Defects 1 (dash reason, ML-AirHockey and ProbeTab) and 2 (decision 59's "eight") are wording or classing fixes. Defect 3 (cft-rebound's class not read at its pin; check_workflows compares only with the snapshot) is a gate gap: a stated limit or a fix. No page is wrong because of it.

For: the lead, and verifier-P0's record

Believed:
- Nothing else sends work back. The phone map's placement is confirmed only as a reading of the SVG, not in a browser.
- The side notes (cft-rebound's main moved after the snapshot, the wording of "1100 long") are for the lead's judgement.

Did not do: no browser check (none available); no full gate run; no read of the keys folder or of any other parcel's files; other repositories read only at commits; nothing fetched into an owner's clone; no tracked file written. I deleted my ad-hoc checker and the planted copy. No background process of mine is running. I did not write a separate scratch report file, because the Write tool refused it; this ledger entry is the report.

## 2026-12-02 05:20:57 -0700 - verifier-P0, second pass on 15f1017 (scoped to 0e1e98e..15f1017): NOT READY on one classing

Measured:

Setup: worktree detached at 15f1017, clean, .cache kept. LOGANW_REPOS and LOGANW_FETCH=1 as before. No gate run; no other gate was running at my start.

1. The three new classes. Each workflow read at its pin with git show. ML-AirHockey pages.yml at 0f78163: a front-door step runs node tools/check.ts and greps VERDICT: PASS before the build; deploy only on main. ProbeTab Pages at 90d3fe1: npm ci, node --test app/test/*.test.ts, two tsc builds, then deploy only on main. muse-softfloat-toy "Deploy live emulator to GitHub Pages" at b74a0aa: site/build.py --cc "zig cc" calls check_wasm.mjs (build.py lines 62-64 return on nonzero exit) unless --skip-check, which the workflow does not pass. All three true.
   The other classed workflows, read at their pins. Verifies: atlas-darkroom tests (pytest, ruff); atlas-optical tests; atlas-film tests; atlas-engine gates (verify-*.mjs); cft-fp256 gates (pytest); edsdk-bridge CI (check.py, --control); Portal-ML CI (check.py --control); muse-softfloat Library CI (smoke, standard); mercs2-lua-essentials CI (manifest and nodes checks, tests); mercs2-modkit CI (build, clippy -D warnings); mercs2-qol-mods CI (make, then verifies each .asi); mercs2-wad-simulator CI (nextest, doc tests); binary-sites build (asserts the module hash; smoke test). Deploys, each with no check step found by grep for test, check, verify, assert, lint: cft-fp256 pages; muse Deploy demo site; Quantum-Film Pages; binary-sites deploy-domains; Mercenaries2 Release mod-ports; Merc2-Mods-Exp Release mods; mercs2-modkit Release; mercs2-qol-mods build-release; mercs2-wad-simulator Release; atlas-darkroom cadence-image.
   DEFECT (classing, one): mercs2-lua-essentials "Release on version bump" (3430c0b, .github/workflows/release.yml) is classed deploys. Its job runs luac5.1 -p dist/Ess.lua in the step "Build, syntax-check, and package", and has a step named "Install Lua 5.1 (syntax gate)". The publish step has no always() or continue-on-error, so a failing syntax check stops the publish. That is the case SPEC section 4 now states as classed verifies (ML-AirHockey, ProbeTab, muse-softfloat-toy). No row's value changes today, since its CI already verifies, but the class contradicts the rule the fix states.

2. The new snapshot, sources/github-2026-12-02-0454.json. taken 2026-12-02T04:54:09-07:00. Pins equal pins.json for all 30. Field by field against the old one: command, owner, owners, pins, repos, workflows and github_only are equal, and the keys match. Runs differ in five repositories: ML-AirHockey (3 new, at or after its pin commit), ProbeTab (18 new), muse-softfloat-toy (81 new), cft-rebound (5 new; 2 changed, conclusion null to success for 407b0b0 and 4ba2ce6), Mercenaries-Fan-Build/mercs2-wad-simulator (1 new, 66f8c9b). All 9 distinct cft-rebound run shas are not ancestors of 6137773 (git merge-base --is-ancestor in the owner's clone). 66f8c9b is absent from the owner's clone and from the site's clone; the site's clone of d18af76 is complete (not shallow), so it is not an ancestor.
   What reaches a page: diffing the published facts.json by value, the only changed values are the 42 snapshot_date facts (2026-12-01 to 2026-12-02) and the three last_verified facts. Every other difference is the snapshot filename in the where field. Across public/*.html the visible text changes are the snapshot date and filename, plus the three rows. No other value changes.
   Confirmed.

3. The three rows' last verified. Each is a pass of its workflow at the pinned commit itself. ML-AirHockey: pages run 0f78163, success, created 2026-12-01T22:41:28Z; author date 2026-12-01 15:41 -0700, so 2026-12-01. ProbeTab: Pages run 90d3fe1, success, created 2026-12-02T00:23:23Z; author date 2026-12-01 17:20 -0700, run 17:23 -0700 on 12-01, so 2026-12-01. muse-softfloat-toy: run b74a0aa, success, created 2026-11-09T04:11:13Z; author date 2026-11-08 21:03 -0700, run 21:11 -0700 on 11-08, so 2026-11-08. All three as the rows say. The toy's history has a red run (af2529b, 2026-11-04) at another commit, which does not count; no red run at its pin.
   Confirmed.

4. SPEC. Decision 59's note: cft-debris's README at 969b8f4 names thirteen rounds, DEBRIS-A to DEBRIS-M, and each row has a verification (verified by or checked by). "Gives no count of verified rounds": true. Confirmed. Its second point, that muse-softfloat-toy is not "the RP2040 desk toy", is a judgement: the README says RP2350 target, proven today on RP2040. Side note.
   Decision 60's "as they were on 2026-12-01": true for all five (cft-rebound's 6137773 was main before its 12-01 commits; it is now 12 behind main). Confirmed.
   The three limits in section 4's Last verified: (a) "the build never reads the workflow": true; check_workflows compares names only. Confirmed. (b) "GitHub lists a workflow that has run on any branch": not checked by me. "a round-6 commit on 2026-12-01 ... not at its pin": true (407b0b0 dated 2026-12-01 18:59 -0700; ci.yml absent at 6137773). "no run of it is at or before the pin, so none counts": true for all nine shas. Confirmed, with the first clause unverified. (c) "with the old one the build finds no pass for that workflow, and says so, though it never looked": the build's dash reads "no pass recorded at or before the pin, by ...". It says no pass is recorded; it does not say the snapshot never looked. Side note: "says so" claims more than the dash text.
   The section 4 rule that a workflow which checks and deploys only when they pass is classed verifies is contradicted by item 1's mercs2-lua-essentials.

5. mapgen.nearest() and the map at the new snapshot. The comment says (Round 4's cft-rebound, born days before three other Determinism nodes, moves up out of their way). createdAt: cft-rebound 2026-09-10; ParcelRound 2026-09-11, HonestFramework 2026-09-13, binary-sites 2026-09-14, so cft-rebound is born days before three: true. Its label sits 17.5 above its marker's centre, so up: true. The comment's other sentences (steps 0 to 120, strict then non-strict, pushed down past 120) match the code. Confirmed.
   The map at the new snapshot, by reading public/map-ledger.html: a checker (deleted) with the same model as before (11px at 0.6 em per character; 11.08 above and 3.32 below the baseline; 7x7 markers). Phone (380x1140) and wide (1100x544), 28 nodes each: 0 labels past the viewBox, 0 label on label, 0 label on marker, 0 label nearer another marker than its own. Limit: a model, not a browser; the lead's browser check is not reproduced.
   Confirmed as a reading.

6. The commit message. Checked: the classes and their reasons (true); the snapshot's sameness (true, though its taken stamp also differs, trivially); "differs only in runs of cft-rebound and of mercs2-wad-simulator" (true for the runs); "none of them at or before its pin" (true); the three rows' passes on the pinned commit (true); decision 60's restatement (true); the two corrections (the stretch ends at 1100 and starts at 232; three labels moved, not one): true. "None is red" is ambiguous, since the toy's history holds a red run at af2529b, not at its pin. "Checked again in a browser": not reproduced.

7. Anything else. (a) The fix did not touch mercs2-lua-essentials (item 1). (b) The map's three rows carry "(GitHub snapshot 2026-12-02)", as expected. (c) No other row's value changed. (d) I found no other classed-deploy workflow with a failing check at its pin apart from mercs2-lua-essentials.

Verdict: NOT READY, on one defect. mercs2-lua-essentials's release workflow is classed deploys, though its publish waits on a syntax check, the case section 4 now classes as verifies. Fix: class it verifies, or state why its check is not part of the deploy. No page value changes either way, since its CI already verifies.

Side notes: decision 59's toy point is a judgement; the dash text does not say the snapshot never looked (section 4, limit c); "None is red" should say "at the pin"; the taken stamp also differs between snapshots.

For: the lead, and verifier-P0's record

Believed:
- GitHub lists a workflow that has run on any branch (section 4). I did not check that.

Did not do: no browser check; no full gate run; no read of the keys folder or other parcels' files; other repositories read only at commits; nothing fetched into an owner's clone; no tracked file written. I deleted my checker and scratch copies. No background process of mine is running.

## third pass on 6589b3b (scoped to git diff 15f1017 6589b3b, docs/SPEC.md alone)

Measured:

Setup: worktree detached at 6589b3b, clean, .cache kept. LOGANW_REPOS and LOGANW_FETCH=1 set for each build command. build.py --check: 43 files exactly as the pins render. build.py --local-only: 0 problems in 43 files. build.py --verify-facts was started and stopped before it finished (it outlasted the shell timeout). The full gate on 6589b3b, recorded in lead.md, covers it, and SPEC.md does not feed the facts. I did not rerun docs or privacy.

1. SPEC section 4's rule, checked against every classed workflow at its pin (read with git show; trigger, job and step conditions read from each file).
   Verifies, every pass: atlas-darkroom tests, atlas-optical tests, atlas-film tests, cft-fp256 gates (paths filter: no run, no pass), edsdk-bridge CI, Portal-ML CI (check.py --control runs the gates and exits 1 on FAIL), muse-softfloat Library CI (its always() steps are uploads), mercs2-lua-essentials CI (luac5.1 -p on push to master and on pull_request, as SPEC says), mercs2-modkit CI, mercs2-qol-mods CI (make, then the .asi check exits 1), mercs2-wad-simulator CI (always() on doctests and summary only), atlas-engine gates (always() on an echo step), ML-AirHockey pages (the gate job has no if; only the deploy job is conditioned), ProbeTab Pages (build job has no if; only deploy is conditioned), muse-softfloat-toy Deploy live emulator (no ifs; build.py returns on check_wasm failure).
   Candidate, the binary-sites build (verifies, dacdcb8): its smoke step, when no chromium is found, prints "skipping the browser check" and exits 0. A pass then runs no browser check. The module-hash assert always runs. Under the rule as written ("every pass of it means the repository's checks ran and passed"), this is a pass that skipped one of its checks. Lead's call: a stated limit, or a wording change.
   Deploys, every pass: a candidate misclass. binary-sites deploy-domains (deploys, dacdcb8) runs build.py on every push to main before its publish step. build.py refuses on a module-hash mismatch (die at line 193, "cft_runtime.js does not match MANIFEST.json") and on unfilled template tokens (lines 48 and 53). Those can fail on a wrong result, which is the pins.json definition of verifies, and every pass of deploy-domains runs them. Under the new rule, deploy-domains is a verifies candidate. The other deploys (cft-fp256 pages, muse demo, Quantum-Film Pages, Mercenaries2 Release mod-ports, Merc2-Mods-Exp Release mods, mercs2-modkit Release, mercs2-qol-mods build-release, mercs2-wad-simulator Release, atlas-darkroom cadence-image, mercs2-lua-essentials Release) run no check step at their pins (grep for test, check, verify, assert, lint, luac, clippy); their steps are builds, publishes and uploads.
   The builds class is used by no workflow.
   Verdict: a misclass candidate (deploy-domains), and a rule-edge (the smoke skip). Not determined which the lead wants.

2. The three limits and decision 59's note.
   (a) "a class is the lead's reading ... the build holds only that every listed workflow has a class ... It never reads the workflow": true; check_workflows compares names only. Confirmed.
   (b) "a listed workflow need not exist at the pin. The snapshot of 2026-12-01 listed cft-rebound's ci, which a round-6 commit added on 2026-12-01 and which is not at its pin; no run of it is at or before the pin, so none counts": true. The 2026-12-01 snapshot lists ci for cft-rebound; 407b0b0 (round 6 R2, CI for the CPU tiers) is dated 2026-12-01 18:59 -0700 and is absent from 6137773; none of the nine run shas in the 2026-12-02 snapshot is an ancestor of 6137773 (git merge-base --is-ancestor). Confirmed.
   (c) "the snapshot records the runs only of the workflows pins.json classes verifies when it is taken ... with the old one, the build finds no run of that workflow, and the row prints no pass recorded at or before the pin, though the snapshot never looked up its runs": the recording rule is true (site/snapshot_github.py, the wanted list around its lines 128 to 131). The quoted phrase is the source text of facts.last_verified. It appears in no published page and in no facts.json entry now, so it is printed only in a fact's detail, and only when that case occurs. "The row prints" says more than the build does: the row shows a dash with a fact reference. Side wording, not a page value.
   Decision 59's note: "cft-debris's README names thirteen rounds, DEBRIS-A to DEBRIS-M, each with its own verification, and gives no count of verified rounds" is true (969b8f4 README: thirteen rounds, each row carries a verifier line, no count). "muse-softfloat-toy's names the RP2350 as its target, proven so far on the RP2040, which the RP2040 desk toy leaves out" is true (README: RP2350 target; proven today on RP2040).

3. The commit message.
   "SPEC's rule as 15f1017 wrote it ... would be classed verifies": true of the 15f1017 words.
   "That workflow runs on every push to master, runs its gate only when a new version is due, and otherwise passes after reading the version": true (triggers push to master; steps after the version read are conditioned on release; CI runs the gate on push to master and on pull_request).
   Its header quote "finds the tag already there and stops after a quick check": true, exact.
   "ML-AirHockey's, ProbeTab's and muse-softfloat-toy's workflows run their checks on every run, with no condition on those steps": true (only the deploy jobs carry an if).
   "None is red ... at or before each pin, the newest verdict is a pass": true for ML (0f78163 pass) and ProbeTab (90d3fe1 pass). For the toy, af2529b (red, 2026-11-04) is an ancestor of b74a0aa (merge-base checked), and the pass on b74a0aa is newer (2026-11-09 04:11 UTC).
   "A change to SPEC alone: build, manifest, docs and privacy pass on this tree": build --check and --local-only re-run by me, true; manifest, docs and privacy not re-run by me. git diff --stat shows docs/SPEC.md only.
   "The full gate is recorded in the round's ledger": true (lead.md, 05:46:16).

4. Anything else.
   The two binary-sites points (item 1) are the only new findings. The three rows' passes are unchanged by this commit. The overstatements in the earlier wording are gone, except the row prints phrase in limit (c).

Verdict: NOT READY. One classing question with a concrete failure under the rule as written: deploy-domains runs build.py's refusing checks on every pass, so by the rule it is a verifies candidate. And one rule-edge: the binary-sites build's pass can skip the browser check. Neither changes a page value.

Side notes: the row prints phrase in limit (c); the builds class is unused; the detail phrase is on no page today.

Did not do: no full gate; no verify-facts run to completion (I stopped task buonp7jj4); no docs or privacy re-run; no read of the keys folder or other parcels' files; other repositories read only at commits; nothing fetched into an owner's clone; no tracked file written. No background process of mine is running.
