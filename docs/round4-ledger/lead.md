# lead.md - the lead's file, round 4

## 2026-12-01 19:59:44 -0700 - the round is asked for; the survey of what moved; Logan's twelve answers

Measured:
- **Logan's request**, in chat at 2026-12-01 19:41:32 -0700 (the transcript's own timestamp), verbatim: "Its time again to update the site, including potentially adding an AI/ML track along with the other three".
- **The site** at the start: main is `3c61c2c`, which is GitHub's main (`git ls-remote`), with a clean tree. The local `round3` branch is at the same commit.
- **What moved**, by `gh api repos/<owner>/<name>/compare/<pin>...<default branch>` for every pin in pins.json, run by `<scratch>/r4-survey.py` before the first question:
  - cft-fp256: `19de866`, 477 commits behind main at `be0653b`;
  - cft-rebound: `039e3c3`, 177 behind at `6137773`;
  - HonestHarness: `b69ed76`, 27 behind at `e20f7ee`;
  - muse-softfloat: `a2241fc`, 36 behind at `b78af18`;
  - QRO-Crate: `8858978`, 20 behind at `4ddb35a`;
  - Mercenaries-Fan-Build/mercs2-modkit: `9acb750`, 66 behind at `068ed6b`;
  - Mercenaries-Fan-Build/mercs2-wad-simulator: `d18af76`, 3351 behind at `4afe6c4`;
  - Mercenaries-Fan-Build/notes-on-the-released-game: `dac773d`, 530 behind at `126caef`;
  - the other 15 pins: identical.
- **New on the account**, public, against the 2026-10-31 snapshot's list (`gh repo list`):
  - loganw234: muse-softfloat-toy (created 2026-11-04), Leasehold (11-09), cft-debris (11-13), ProbeTab (11-15), Undertone (11-21), ML-AirHockey (11-26), Portal-ML (11-26), edsdk-bridge (12-02 UTC);
  - Mercenaries-Fan-Build: notes-on-reversing-just-cuase (created 2026-08-16, not in the snapshot's list), mercs2-debugger (11-07), blow-it-up-again-shipment (11-14);
  - private repositories not in the snapshot: 3 on loganw234's account and none in the organisation's, counted and not named.
- **Each new public repository's README**, read at GitHub's main (`gh api repos/<owner>/<name>/readme`), with its records and workflows (`gh api .../contents`, `.../actions/workflows`):
  - Leasehold: Lemonade model endpoints on rented AMD GPUs or an owner's box, "the deployment kit that HonestHarness's research notes call for". Status early; docs/FINDINGS.md.
  - ML-AirHockey: "A small neural network that learns to play air hockey by neuroevolution", played in the browser; records/, a Pages workflow, and a front door, `node tools/check.ts`.
  - Portal-ML: "A 4-layer decoupled neuroevolutionary reasoning agent for Portal 1"; records/, a CI workflow, and `python tools/check.py --control`.
  - Undertone: "a small machine-learning model in FPGA fabric whose weights stay adaptable while it runs, on one AMD Alveo U50"; seven rounds; docs/VALIDATION.md.
  - cft-debris: space-debris propagation held to HonestFramework and ParcelRound; rounds DEBRIS-A to H in studies/.
  - muse-softfloat-toy: a deterministic desk toy on the RP2040, built on muse-softfloat's sealed v1.0.0; docs/RECORD.md and a Pages workflow.
  - ProbeTab: Vernier's LabPro in a browser tab; Phase 0; a Pages workflow.
  - edsdk-bridge: Python bindings and a browser studio for Canon's EDSDK; docs/VALIDATION.md and CI.
- **The organisation's profile** pins six repositories (GraphQL `pinnedItems`): mercs2-wad-simulator, mercs2-modkit, pmc-blackbox, notes-on-the-released-game, notes-on-reversing-the-saboteur, mercs2-shipment-template. pins.json pins three of them, and mercs2-qol-mods.
- **The spec's threads**: docs/SPEC.md section 1, "Threads (the organizing spine — three, not a project list)". The map has three lanes, DETERMINISM, FILM & PHOTOGRAPHY and PRESERVATION (site/data/relations.json).
- **Logan's twelve answers**, through the question tool. Each question is given whole, then the option he chose with the words the lead wrote for it; his choice is his word.
  1. "Which projects should an AI/ML thread hold? It would be a fourth thread, with its own account page, a fourth map lane and its own door. The spec now says "three, not a project list"." (multiple choice) - "Learning agents": "ML-AirHockey (a 210-weight network that learns air hockey by neuroevolution, in the browser) and Portal-ML (an evolved reasoning agent in Portal, with a LoRA-tuned 1.2B model)."; and "Undertone": "A small adaptive detector in FPGA fabric on the Alveo U50: seven rounds, its own docs/VALIDATION.md." Not chosen: "Open-weight models" (HonestHarness and Leasehold) and "Models under the methods" (muse-softfloat and softfloat-bootstrap).
  2. "Which other new public repositories should the site carry, each as a Map & Ledger row and a map node?" (multiple choice) - all three: "Determinism additions": "cft-debris (space-debris propagation on cft arithmetic, eight verified rounds) and muse-softfloat-toy (the RP2040 desk toy built on muse-softfloat)."; "edsdk-bridge": "Canon EDSDK bindings with a browser studio and its own docs/VALIDATION.md, in the Film & photography lane after CanonBracketTool."; "ProbeTab": "Vernier LabPro sensors in a browser tab. It fits no current thread; the nearest is Preservation's door, "dead things"."
  3. "Eight pins are behind GitHub's main. Which move this round?" - "All but the organisation's": "The Preservation thread's three pins wait for a later round; the other five move."
  4. "Decision 48 held muse-softfloat's dossier until the hackathon closed on 2026-11-04, and it has. Which new Work dossiers does this round add?" - "None this round": "Rows, nodes and thread pages only."
  Answers 1 to 4 came by 19:51:59.
  5. "What should the new thread be called? The others are Determinism, Film & photography and Preservation." - "Machine learning (Recommended)": "Plain, as the other three names are. It covers the neuroevolution, the LoRA-tuned planner and the learner in fabric."
  6. "Each thread page ends with its own door, in your words. Which sentence, if either, should the new thread's door be?" - "A task, a budget, a test": ""bring a task, a budget and a test that can fail — and see how small a model learns it, with every run dated.""
  7. "Where should ProbeTab sit on the map? It brings Vernier's LabPro, a retired classroom sensor interface, back into use." - "Preservation lane": "Its door is "dead things". ProbeTab revives a retired interface, beside the Mercenaries2 work."
  8. "Round 3 left you four choices: the dossiers' "Cheapest first;", issue 1's limit "the gate ran on the desktop, not on the box", the Determinism thread's budget figures, and Verify's cardstress beside the nightly sentence. Settle them in this round?" - "Settle them now (Recommended)": "The lead asks each one next, and the round carries your answers. cft-fp256's pages are read again anyway."
  Answers 5 to 8 came by 19:54:18.
  9. "Each dossier's "Prove it wrong" list opens "Cheapest first;", your spec's wording. Decision 56 dropped the same ranking from Verify, since no figure ranks the checks. What should the dossiers do?" - "Keep order, drop the word (Recommended)": "The attack lists keep their order. The opening no longer says "Cheapest first", since nothing on the page measures it, as decision 56 did for Verify."
  10. "Issue 1's entry lists four known limits, and leads with "the gate ran on the desktop, not on the box". Corrections' row quotes two others, and the dossier one. Should the row quote this one too?" - "Quote it (Recommended)": "The row's "among its known limits" gains it, read from the entry at cft-fp256's new pin. If a later entry ran the box's gate, the row says that instead."
  11. "The Determinism thread quotes CLAUDE.md's budgets, "~20 min" and "~2 h quiet", which name no machine or date; Verify gives where and when its source says. What should the thread do?" - "Commands only (Recommended)": "The thread names make verify-quick and make verify-gate and leaves the costs to Verify, which says where and when they were measured."
  12. "Verify lists the cardstress stage, "the stress driver's own suite", just above "The card's nightly stress run is none of the checks above." Should the page tell them apart?" - "Add the source's clause (Recommended)": "The cardstress item quotes cft-fp256's own line on what the stage runs (the driver's suite and the nightly page's test), so it can't be read as the nightly run itself."
  Answers 9 to 12 came by 19:57:31.

Believed:
- The round is round 3's shape (decision 52): the lead's P0, Sonnet parcels, Haiku verifiers on planted copies, the lead's own work on Haiku. The plan of record asks Logan to approve that.
- Every new pin goes in with no `dir`, read from the site's own clone (CLAUDE.md trap 9), since the lead has not compared Logan's clones of them with GitHub.

For: the round's record, verifier-plan

## 2026-12-01 20:21:37 -0700 - the trial: the five pins moved and the seven added in a scratch worktree of main; what breaks

Measured:
- In `<scratch>/r4-trial`, a detached worktree of main at `3c61c2c`, with the site's `.cache/` copied in and muse-softfloat's cached clone fetched (the site's own clone, never the owner's), `<scratch>/r4-trial-pins.py` made these changes to pins.json:
  - moved cft-fp256 to `be0653b`, cft-rebound to `6137773`, HonestHarness to `e20f7ee`, muse-softfloat to `b78af18` and QRO-Crate to `4ddb35a`;
  - added cft-debris `969b8f4`, muse-softfloat-toy `b74a0aa`, edsdk-bridge `e530c71`, ProbeTab `90d3fe1`, ML-AirHockey `0f78163`, Portal-ML `8b4a029` and Undertone `8ee0978`, each with no `dir`.
  Each new commit is its repository's main at the survey (`gh api repos/loganw234/<name>/commits/main`). The four owner's clones the moved `dir` pins read hold their new commits (`git cat-file -e`).
- **The snapshot.** `site/snapshot_github.py` wrote `sources/github-2026-12-01-2005.json`: 76 repositories, 7 read through the API only.
- **Workflows** the snapshot lists, which pins.json must class:
  - cft-rebound's `ci` is on its round-6 branches, not on main at `6137773`, whose tree has no `.github/`;
  - muse-softfloat's "Library CI (Linux gate)" is now "Library CI";
  - the new pins' workflows: muse-softfloat-toy's "Deploy live emulator to GitHub Pages", edsdk-bridge's "CI", ProbeTab's "Pages", ML-AirHockey's "pages" and Portal-ML's "CI".
- **A slip, caught.** The trial's first build read cft-fp256 from the site's cache, not the owner's clone, until `LOGANW_REPOS` was set: a worktree outside `<repos>` does not find the owner's clones without it.
- **What the moves break,** by `<scratch>/r4-trial-pages.py`, which renders each page alone:
  - **muse-softfloat's README at `b78af18`** now carries Markdown links inside the sentences the site quotes: "[hackathon bootstrap kit](...)", "[ParcelRound](...)" and "[REBOUND](...)". Four patterns no longer match:
    - the map's edge from softfloat-bootstrap to muse-softfloat, which refused nine pages, since the map is drawn on each;
    - the Determinism thread's three quotes of that README.
  - **cft-rebound's docs/VALIDATION.md at `6137773`** has one line more above its cited headings. Its dossier's line citations 123, 3638, 2705 and 3070 are now 124, 3639, 2706 and 3071, the same headings (`grep -x`). Its CLAUDE.md row for `make check-quick` no longer reads "5 s warm".
  - **Every other page rendered** at the new pins, before the trial's patches to those two pages: cft-fp256's dossier, Verify, Corrections, the resume, Method, the Record, Map & Ledger once its map drew, and the other dossiers and threads. Their quotes still match. Whether each is still the current truth is a reading, not a match.
- The trial stopped there. The full build, with its printout and numbers stages, has not run on the moved pins.

Believed:
- P0 requotes what the moves break, so that the build passes at the new pins before any parcel starts, as in round 3.

For: the round's record, verifier-plan

## 2026-12-01 20:26:47 -0700 - the plan, draft 1, at 9399eb5 on round4; verifier-plan dispatched on Haiku

Measured:
- `round4` is cut from main at `3c61c2c`. The local `round3` branch, at the same commit, was deleted (`git branch -d`, merged).
- docs/ROUND4.md, draft 1, is committed at `9399eb5`. `python site/build.py --docs` found 0 problems in 10 documents, the plan among them.
- The round's ledger is made: this README, which is round 3's with round 3's lessons added as rules; `tools/make_plant.py` and `tools/round_metrics.py`, round 3's with this round's names; and three tools carried from round 3's scratch work, `extract_reports.py`, `live_check.py` and `page_controls.py`.
- verifier-plan's worktree: `<scratch>/r4-verifier-plan/loganw.dev`, detached at `9399eb5`, with the trial's `.cache/` copied in.

Decided:
- **verifier-plan** is dispatched now, model requested: haiku, described "R4 verifier-plan: ...". Its briefs: `briefs/_verifier.md` and `briefs/verifier-plan.md`.

For: verifier-plan, the round's record

## 2026-12-01 20:56:45 -0700 - verifier-plan's first report: NOT READY on six defects, each true at its source; draft 2 at 38e34fe; P0's finding on the resume

Measured:
- verifier-plan's test escalation reached the lead at 20:27:12, addressed to "main".
- **verifier-plan's report on draft 1** reached the lead at 20:54:26: NOT READY, on six defects. Its file holds the report, appended by a command. The lead's exact copy, read from the runtime's record by `tools/extract_reports.py`, is `<scratch>/r4-held/exact/a9a192ae4006269ca-1.md`. The runtime's figures: 68 tool uses, 1,648,638 ms; its "tokens", 238,350, is the context at the run's end.
- **The lead checked each defect at its source:**
  - **(1a) holds.** cft-debris's README at `969b8f4` names DEBRIS-A to DEBRIS-M (`grep -o "DEBRIS-[A-Z]\b"`). The plan said A to H.
  - **(1b) holds.** cft-fp256's commits in `19de866..be0653b` are dated 2026-11-02 to 2026-12-01 (`git log --format=%ad`). The plan said from 2026-10-30.
  - **(4) holds.** `site/pages/propose.py` prints each thread's door from its module (`DOORS`), and no parcel owned it.
  - **(6) holds.** `.cache/` is not tracked, and facts.py reads it from the tree being built. A parcel's fresh worktree has none, so its pins with no `dir` would be skipped by name.
  - **(7) holds.** `site/pages/threads.py`'s description and its door check name three threads, beyond the list entry P3 was given.
  - **(8) holds.** `tools/round_metrics.py` takes its start in UTC, and the plan gave 19:41:32 with no zone.
  - Its side notes, each checked:
    - "SPEC.md keeps them as decisions 57 to 62" is to come, since SPEC ends at 56;
    - decision 36's second half was not carried;
    - muse-softfloat-toy's README says its target is the RP2350, proven so far on the RP2040;
    - SPEC's decision 12, "Only three repositories keep a ledger", is out of date;
    - the `LOGANW_REPOS` lesson is this round's, from its trial, not round 3's;
    - the trial's pins script rewrote pins.json's layout, which P0 keeps by editing lines only.
- **Draft 2**, at `38e34fe`, answers every one:
  - it gives the rounds as A to M, and the commit dates;
  - P3 owns threads.py and Propose's fourth door, and the three land together;
  - the lead copies its `.cache/` into each worktree it cuts, every build runs with `LOGANW_FETCH=1`, and `--verify-facts` must skip none;
  - the metrics' start is given in UTC;
  - decision 36 is whole;
  - muse-softfloat-toy is as its README says;
  - decision 12's record stands as of its date;
  - the lesson is attributed to this round, and P0's edits to P5's page are named.
  - It also adds P0's finding on the resume (below).
- **P0 is under way** on `round4`, uncommitted: pins.json, the snapshot `sources/github-2026-12-01-2031.json`, the requotes, the seven rows, the dossiers' opening, and CHANGELOG.md in build.SOURCE_PATHS for Portal-ML's row.
- **P0's finding on the resume.** Its nightly item read the date from the data file's newest night and its totals from the ledger's last "Totals:" line. At `be0653b` those are night 32, 2026-11-30, and night 10: the ledger stopped writing that line, so the resume printed "nightly sweeps to 2026-11-30: 10 nights, 20,759,013,456,650 cases". Every quote matched, and every gate passed. A new fact in resume.py, `nightly_totals`, reads `totals.nights`, `totals.cases` and `totals.disagreements` from the data file beside its date. The item now reads "nightly sweeps to 2026-11-30: 32 nights, 99,753,655,317,762 cases, 0 disagreements", and the printout keeps two pages.

Decided:
- verifier-plan is resumed for its second pass, scoped to `git diff 9399eb5 38e34fe -- docs/ROUND4.md`. Its worktree is moved to `38e34fe`.

For: verifier-plan, the round's record

## 2026-12-01 21:00:53 -0700 - verifier-plan's second pass: READY; draft 3 at 83b075c takes its two wording points; the plan goes to Logan

Measured:
- verifier-plan reported its second pass at 21:15:03 (the runtime's record), READY, with two minor wording points; its file holds the report (20:59:41). Each answer of draft 2 holds at its source, and the resume paragraph holds against `site/nightly.json` and the ledger at `be0653b`: summing nights 1 to 10 gives the last "Totals:" line's 20,759,013,456,650. The runtime's figures for the pass: 13 tool uses, 173,633 ms; its "tokens", 268,958. The lead's exact copy is `<scratch>/r4-held/exact/a9a192ae4006269ca-2.md`.
- The lead checked both points and both observations:
  - decision 36 was not quoted whole, since draft 2 dropped "(such as a Corrections gap)";
  - decision 12 has no date of its own;
  - propose.py's comments count the doors (`door_method`'s "fourth"), and the Propose page prints no count;
  - P3's door control had no stated home.
- **Draft 3**, at `83b075c`, quotes decision 36 whole, says decision 12 records what was true when it was decided, and gives P3 its door control in its own module and `propose.py`'s counting comments.

Decided:
- The plan goes to Logan for approval now, with the round's shape.

For: Logan, the round's record

## 2026-12-01 21:01:06 -0700 - a correction to the entry before: the time of verifier-plan's second report was typed, and is wrong

Measured:
- The entry before says verifier-plan's second pass reached the lead "at 21:15:03 (the runtime's record)". The lead typed that time instead of reading it. The runtime's record gives 2026-12-02T03:59:47Z, that is 20:59:47 -0700, which `tools/extract_reports.py` printed as the first line of `<scratch>/r4-held/exact/a9a192ae4006269ca-2.md`. The rest of that entry stands.
- This is the round's first time typed instead of read, against the README's rule written for this round. From here the lead reads every time from a command's output before writing the entry that holds it.

For: the round's record

## 2026-12-02 03:08:58 -0700 - Logan approves the plan at 83b075c, in round 3's shape

Measured:
- Logan, through the question tool, by the stamp above: "Round 4's plan is at draft 3 (docs/ROUND4.md, 83b075c). Its verifier passed it as READY on its second pass, and the lead took its two wording points. Approve it in round 3's shape (the lead's P0, five Sonnet parcels designing first, Haiku verifiers on planted copies, the lead's own work on Haiku), and start the parcels once P0 is verified?" - "Approve and start (Recommended)": "P0 is finished and goes past verifier-P0, then P1 to P5 design, and build after the seam commit. The push waits on your word."

Decided:
- P0 is finished on `round4`, the map's fourth lane and SPEC's decisions 57 to 62 next, then committed, gated and verified by verifier-P0 on Haiku. The parcels' worktrees are cut from P0's tip.

For: the round's record

## 2026-12-02 04:16:35 -0700 - P0 committed at 0e1e98e: the map re-laid at both widths, the phone labels beside their own markers; SPEC decisions 57 to 62; the briefs for wave 1 and verifier-P0

Measured:
- **The phone map as P0 first laid it**, round 3's placement at four columns with the axis 900 long: by `<scratch>/r4-narrow-probe.py`, which reads the SVG `svg_narrow` writes, names landed up to 181.1 below their own markers (nextpnr-xilinx 181.1, HonestHarness 177.1, muse-softfloat-toy 132.1), under other nodes' markers, though no box covered another. With the axis 1700 long the largest gap was still 60.3.
- **The placement now** (`site/mapgen.py`, `svg_narrow`): eight places next to a marker; the label with the fewest places that fit goes first; a place fits only where no other node's marker centre is nearer the label's box than its own (a tie holds, for two markers born the same day); a label with no place moves away 2 at a time. Text keeps 6 units of side room from other text. The axis is 1100 long, and the snapshot's label sits under its line.
- **`narrow_row`.** At their wide-map rows, ParcelRound had no place that fit, in a knot of four Determinism markers born within five days. `<scratch>/r4-narrow-rows.py` tried all 24 orders of the four nodes' rows on the phone map: 7 left one label moved 6 and every other in its place. relations.json's new `narrow_row` swaps ParcelRound's and binary-sites' rows on the phone only; the wide map keeps its rows, which its own labels need.
- **The text boxes**, measured in the browser (`getBBox`, the phone map at 375 px wide): 11px text reaches 11.08 above its baseline and 3.32 below, 9.5px text 9.97 and 3.32, and they advance 6.6 and 5.7 per character. Round 3's code used 10.6 and 3.8, and 9.2 and 3.3. With those, Portal-ML's label sat above its marker, nearer Undertone's centre than its own by the browser's box (5.52 against 6.18); with the measured ones it sits under its marker.
- **The wide map** had three overlaps at desktop width at the new snapshot: atlas-engine's label into ParcelRound's label and marker, and cft-fp256's over binary-sites' marker. The axis runs 29 days further than round 3's. Both labels now sit left of their markers. An earlier "0 problems" of the lead's for the wide map was measured at phone width, where that map is hidden, so it proved nothing; it is not cited anywhere.
- **The browser check** on the tree P0 commits, one script at every width, through the preview server on `public/`: the wide map at 1024 and 1440 px, the phone map at 320, 375 and 599 px. At each: 0 labels over another label or another node's marker, none past its viewBox, none nearer another node's marker centre than its own, and the page no wider than the window. The phone label farthest from its own marker's centre is cft-rebound's, 12.15 to 12.86 by width, moved 6 above its place.
- **The quick stages**, run `20261202-040604-83b075c-dirty` (`verify/run.sh --skip controls,runner-control`), on the tree before the measured boxes and the comments naming them: 9 passed, 0 failed. build; manifest; facts, 3252 read again and the same, 60 stated, 0 skipped; numbers, 5420 marks; links; local-only; docs, 10 documents; privacy; github, 30 pins.
- **The rest of P0, read in `public/`:** the Record merges Undertone's 48 entries and edsdk-bridge's 10, and the lead read every one of those rows; Work lists all seven; Method reads Muse's trailers as 221/221 at `b78af18`; the resume's printout has 2 pages (`public/resume.pdf`).
- **P0's commit:** `0e1e98e` on `round4`, on `83b075c`.
- **The briefs**, written from round 3's: `briefs/_common.md`, `P1.md` to `P5.md`, and `verifier-P0.md`. The parcels' verifiers' briefs wait for the parcels' work, as round 3's did.

Decided:
- The full gate runs on `0e1e98e`, alone. verifier-P0 is dispatched on Haiku after it, in a worktree at `0e1e98e`.

For: verifier-P0, the round's record

## 2026-12-02 04:28:33 -0700 - the full gate passes on 0e1e98e; verifier-P0 dispatched on Haiku

Measured:
- **The full gate** on `0e1e98e`, run `20261202-041600-0e1e98e` (`verify/run.sh --require-all`, alone): passed 11, failed 0, skipped 0. build, 43 published files; facts, 3252 read again and the same, 60 stated, 0 skipped by name; numbers, 5420 marks; privacy, 0 problems; github, 30 pins; controls, 512 caught, 0 did not fail, 0 skipped by name, in 533 s; runner-control, CAUGHT.
- **verifier-P0's worktree:** `<scratch>/r4-verifier-P0/loganw.dev`, detached at `0e1e98e`, with the lead's `.cache/` copied in (24 clones).

Decided:
- **R4 verifier-P0** is dispatched on Haiku at the stamp above, with `briefs/_verifier.md` and `briefs/verifier-P0.md`, to verify `0e1e98e`. No other gate is running.

For: verifier-P0, the round's record

## 2026-12-02 05:00:58 -0700 - verifier-P0's first report: NOT READY on three defects, each true at its source, and a fourth row with the first one's fault; P0's fix at 15f1017 with a new snapshot; two statements of the lead's corrected

Measured:
- **verifier-P0's test escalation** reached the lead at 04:29:07, read by `date` when it arrived (`<scratch>/r4-times.txt`).
- **verifier-P0's report** reached the lead at 04:45:19 (the runtime's record, 2026-12-02T11:45:19.957Z): NOT READY on three defects. It filed the report in its own file, since it did not verify a planted copy. The lead's exact copy, read from the runtime's record by `tools/extract_reports.py`, is `<scratch>/r4-held/exact/a2b9f5e3aa6efe793-1.md`. The runtime's figures: 75 tool uses, 996,353 ms; its "tokens", 219,105, is the context at the run's end.
- **The lead checked each finding at its source:**
  - **(1) holds, and reaches a third row.** ML-AirHockey's `pages` at `0f78163` runs `node tools/check.ts`, then `grep -q '^VERDICT: PASS'`, and deploys from main only after that job; ProbeTab's `Pages` at `90d3fe1` runs `node --test app/test/*.test.ts` and its two builds, and deploys only when they pass. Both rows said "no workflow of it verifies", the dash of `facts.last_verified`. muse-softfloat-toy's "Deploy live emulator to GitHub Pages" at `b74a0aa`, which the verifier did not name, has the same fault: its `site/build.py` fails unless `check_wasm.mjs` proves the WebAssembly build against pinned native hashes. The other rows whose workflows are all non-verifying hold: PrettyCloud's `pages-build-deployment` is GitHub's own Pages build, with no file under `.github` at `5161daa`; Mercenaries2's "Release mod-ports" at `e51dcbe` packages and releases and runs no check; Quantum-Film's row reads a declared ledger line.
  - **(2) holds.** cft-debris's README at `969b8f4` names thirteen rounds, DEBRIS-A to DEBRIS-M (`grep -oE 'DEBRIS-[A-Z]\b' | sort -u`), each with its own verification line, and gives no count of verified rounds.
  - **(3) holds.** `git ls-tree -r 6137773 -- .github` lists nothing. `ci.yml` was added by `407b0b0`, "CI for the CPU tiers on Linux and Windows (round 6, R2)", dated 2026-12-01. No run of it is at or before the pin.
  - **The side notes.** cft-rebound's main is past the pin: true, and decision 60 is restated as of 2026-12-01. "The axis is 1100 long" is loose: true, corrected below. Private names in the snapshot and in published files: the privacy stage looks for every private repository the site does not read (3) and passes, so any private name published is of one the site reads; nothing there changed since `83b075c`.
- **The snapshot records runs only for workflows classed `verifies`** (`site/snapshot_github.py`, its docstring and its line 130), and does not record which ones it looked up. So the reclassing needed a new snapshot: `sources/github-2026-12-02-0454.json`, taken at 04:54:09 with pins.json's pins and the three new classes. Against the old one: the same repositories, workflows, pins and owners. It adds runs for the three repositories (ML-AirHockey 3, ProbeTab 18, muse-softfloat-toy 81). cft-rebound's runs differ in 7 records, 5 new and 2 whose conclusion has settled, and mercs2-wad-simulator has one new run. None of those is at or before its pin: `git merge-base --is-ancestor` for cft-rebound's, and `66f8c9b` is absent from the site's clone of mercs2-wad-simulator, which holds its pin and every ancestor.
- **The three rows now:** ML-AirHockey and ProbeTab last verified 2026-12-01, muse-softfloat-toy 2026-11-08, each a pass of its workflow on the pinned commit itself; none is red.
- **The map at the new snapshot**, whose date moves the axis by a day. The browser check at 1024 and 1440 px (wide) and at 320, 375 and 599 px (phone): 0 labels over another label or another node's marker, none past its viewBox, none nearer another node's marker than its own, and no sideways scroll. Three phone labels sit off their places (`<scratch>/r4-narrow-probe.py`): cft-rebound's 8 above, ML-AirHockey's 4 up and Portal-ML's 2 down. The farthest from its own marker's centre is cft-rebound's, 14.15 to 14.86 by width.
- **P0's fix:** `15f1017` on `round4`, on `0e1e98e`: the three classes, the new snapshot, SPEC decisions 59 and 60 restated, three stated limits in SPEC section 4's "Last verified", and the comment in `mapgen.nearest()`.

Corrected, in the entry of 04:16:35 and in `0e1e98e`'s message:
- The entry says the phone map's axis was "900 long" and "1700 long", and "is 1100 long"; `0e1e98e`'s message says "The axis is 1100 long, not 900". Each number is where the main stretch ends (`NARROW_Y1`). The stretch starts at 232, so it was 668 long, and is 868.
- The entry says `r4-narrow-rows.py`'s best row orders left "one label moved 6". That was measured with round 3's text boxes. With the measured boxes, `0e1e98e`'s tree moved three labels: cft-rebound's 6 above, ML-AirHockey's 4 up and Portal-ML's 2 down. `0e1e98e`'s message says one was moved, and so did a comment in `mapgen.nearest()`; both were wrong. The comment no longer counts them, and `15f1017`'s message corrects the message.

Decided:
- Defects (1) and (2) are wrong answers: a sentence its source contradicts. (3) is a gap, now a stated limit. So P0 is fixed, not merged with a limit.
- verifier-P0 is resumed for its second pass once the full gate on `15f1017` passes, scoped to `git diff 0e1e98e 15f1017`, the fix commit's own parent.

For: verifier-P0, the round's record

## 2026-12-02 05:13:18 -0700 - the full gate passes on 15f1017; verifier-P0 resumed for its second pass

Measured:
- **The full gate** on `15f1017`, run `20261202-050006-15f1017` (`verify/run.sh --require-all`, alone): passed 11, failed 0, skipped 0. facts, 3252 read again and the same, 60 stated, 0 skipped by name; numbers, 5420 marks; privacy, 0 problems in 196 files; github, 30 pins; controls, 512 caught, 0 did not fail, 0 skipped by name, in 558 s; runner-control, CAUGHT.
- **verifier-P0's worktree** is moved to `15f1017` (`git checkout --detach`): clean, its `.cache/` kept.

Decided:
- **R4 verifier-P0** is resumed at the stamp above for its second pass, scoped to `git diff 0e1e98e 15f1017`, with the lead's answers in the entry of 05:00:58. No other gate is running.

For: verifier-P0, the round's record

## 2026-12-02 05:28:47 -0700 - verifier-P0's second report: NOT READY on one defect, which held, and whose fault was SPEC's rule, not the class; P0's second fix at 6589b3b

Measured:
- **verifier-P0's second report** reached the lead at 05:23:33 (the runtime's record, 2026-12-02T12:23:33.157Z): NOT READY on one defect. It appended the report to its own file. The lead's exact copy is `<scratch>/r4-held/exact/a2b9f5e3aa6efe793-2.md`. The runtime's figures for the run so far: 44 tool uses, 613,186 ms; its "tokens", 312,135, is the context at the run's end.
- **The defect holds, and the fault is in the rule.** mercs2-lua-essentials's "Release on version bump" at `3430c0b` runs `luac5.1 -p dist/Ess.lua` before it publishes, which 15f1017's SPEC rule ("a workflow that runs the repository's checks and deploys only when they pass") would class `verifies`. But every one of its steps after reading the version is conditioned `if: steps.check.outputs.release == 'true'`, and its header says it "runs on EVERY push to master" and that a push which does not change the version "finds the tag already there and stops after a quick check". So most of its passes ran no check, and a pass of it does not mean a check passed. Its CI, classed `verifies`, runs the same gate and its other checks on every push to master and every pull request (`ci.yml`'s `on:`). ML-AirHockey's, ProbeTab's and muse-softfloat-toy's workflows have no condition on their check steps.
- **Its side notes, each checked:** decision 59's "so it is not 'the RP2040 desk toy'" was a judgement (true: the README says the RP2040 is where it is proven so far); the third limit's "says so" claimed more than the row prints (true); "None is red" in `15f1017`'s message is ambiguous (true: muse-softfloat-toy's run at `af2529b`, 2026-11-04T22:18:16Z, failed; it is an ancestor of the pin, and the pass on the pinned commit itself, 2026-11-09T04:11:13Z, is newer, so the row shows no red); the second limit's claim about GitHub in general was not checked (true, and the claim is withdrawn).
- **P0's second fix:** `6589b3b` on `round4`, on `15f1017`, SPEC alone. Section 4 now classes a workflow `verifies` when every pass of it means the repository's checks ran and passed, and names mercs2-lua-essentials's release workflow as a case that is not. The second limit cites the snapshot of 2026-12-01's listing of cft-rebound's `ci`, not GitHub in general; the third quotes the row's "no pass recorded at or before the pin"; decision 59's note says what the option's words leave out. Before the commit, the stages a SPEC-only change can reach passed on its tree (run `20261202-052540-15f1017-dirty`: build, manifest, docs, privacy).

Decided:
- The defect was a wrong rule, not a wrong class: no class moves, and no page changes. The full gate runs on `6589b3b`, alone. verifier-P0's third and last pass is scoped to `git diff 15f1017 6589b3b`.

For: verifier-P0, the round's record

## 2026-12-02 05:46:16 -0700 - the full gate passes on 6589b3b; verifier-P0 resumed for its third pass

Measured:
- **The full gate** on `6589b3b`, run `20261202-052825-6589b3b` (`verify/run.sh --require-all`, alone): passed 11, failed 0, skipped 0. facts, 3252 read again and the same, 60 stated, 0 skipped by name; numbers, 5420 marks; docs, 10 documents; privacy, 0 problems in 196 files; github, 30 pins; controls, 512 caught, 0 did not fail, 0 skipped by name, in 824 s; runner-control, CAUGHT.
- **verifier-P0's worktree** is moved to `6589b3b`: clean, its `.cache/` kept.

Decided:
- **R4 verifier-P0** is resumed at the stamp above for its third and last pass, scoped to `git diff 15f1017 6589b3b`, with the lead's answers in the entry of 05:28:47. No other gate is running.

For: verifier-P0, the round's record

## 2026-12-02 06:02:00 -0700 - verifier-P0's third report: NOT READY on two points, both true at binary-sites' pin; SPEC's classing rule is wrong a second time; the question goes to Logan

Measured:
- **verifier-P0's third report** reached the lead at 05:59:00 (the runtime's record, 2026-12-02T12:59:00.398Z): NOT READY on two points, both under SPEC section 4's rule as `6589b3b` words it, neither changing a page value. It appended the report to its own file. The lead's exact copy is `<scratch>/r4-held/exact/a2b9f5e3aa6efe793-3.md`. The runtime's figures for the run so far: 25 tool uses, 763,641 ms; its "tokens", 354,055, is the context at the run's end.
- **The lead checked both at the source, at binary-sites' pin `dacdcb8`:**
  - **binary-sites' `build`, classed `verifies`:** after `python3 build.py` and a Python check, its browser step runs `echo "no chromium on the runner; skipping the browser check"; exit 0` when it finds no chromium. A pass of it may have skipped that check. So the rule's "every pass of it means the repository's checks ran and passed" is not true of it as written.
  - **binary-sites' `deploy-domains`, classed `deploys`:** it runs `python3 build.py` on every push to main before it deploys, and `build.py` refuses on a module-hash mismatch and on unfilled tokens (the verifier's reading of its lines 193, 48 and 53). Under the rule as written, every pass of it ran checks, so it would be classed `verifies`.
  - Both hold. The rule is what is wrong again: it tries to class by a mechanical test what earlier rounds classed by the workflow's purpose, the lead's reading.
- **The rest of the third report:** every other classed workflow fits the rule as the verifier read them; the limits (a) and (b) and decision 59's note are true; (c)'s "the row prints" overstates, since the phrase is source text in `facts.last_verified`, printed in no published page now (true: no row shows that dash today); `6589b3b`'s message is true; it stopped its own `--verify-facts` before the end, and ran no full gate.

Decided:
- This is the third pass. The plan (ROUND4.md, "What READY means"): "If a third pass still finds a wrong answer, the lead records it and asks Logan before going on." The wrong answer is in SPEC's statement of the rule, not in any class, row or page. Logan is asked how to settle it before wave 1 starts.

For: Logan, the round's record

## 2026-12-02 06:13:49 -0700 - Logan settles the classing rule (decision 63, "Purpose rule, go on"); P0 closed at cd34825; wave 1 starts

Measured:
- **Logan's answer**, through the question tool, by 06:06:01 (read from `date` right after it). The question, whole: "verifier-P0's third and last pass found SPEC's new rule for classing a CI workflow "verifies" wrong twice. The rule says a workflow is "verifies" when every pass means the repository's checks ran. But binary-sites's "build" (verifies) skips its browser check when the runner has no chromium, and its "deploy-domains" (deploys) runs build.py's checks before every publish. No class, row or page is wrong; only SPEC's sentence is. How should P0 settle it before the five parcels start?" - "Purpose rule, go on (Recommended)": "SPEC classes by a workflow's purpose, as rounds 1 to 3 did, and states a skipped check as a limit. No class, row or page changes. The integration verifier reads the new wording at the round's end, and the five parcels start designing now." Not chosen: "Reclass deploy-domains" and "State no general rule".
- **P0's third fix:** `cd34825` on `round4`, on `6589b3b`, SPEC alone: decision 63, section 4's "Last verified" in the purpose rule's words (the option's preview), and the third limit's dash in the conditional. On its tree, run `20261202-060830-cd34825`: build, manifest, docs and privacy pass; the other stages did not run, and none of them reads SPEC.
- `briefs/_common.md` now names decisions 1 to 63.

Decided:
- P0 is closed at `cd34825` with verifier-P0's three passes used. Decision 63's wording goes past no verifier now: verifier-I reads it at the round's end, with every SPEC change of P0's since `0e1e98e`.
- Wave 1 starts: P1 to P5, on Sonnet, each in its own worktree on a branch `r4-<name>` cut from `round4` at `cd34825`, with the lead's `.cache/` copied in, designing first (`briefs/_common.md`, "Phase 1").

For: P1 to P5, verifier-I, the round's record

## 2026-12-02 06:15:36 -0700 - wave 1 dispatched: P1 to P5 on Sonnet, designing first

Measured:
- **The five worktrees**, `<scratch>/r4-<name>/loganw.dev`, each on its own branch `r4-<name>` cut from `round4` at `cd34825`, clean, with the lead's `.cache/` copied in (24 clones each).

Decided:
- **R4 P1** (cft-fp256's dossier), **R4 P2** (Verify and Corrections), **R4 P3** (the Machine learning thread), **R4 P4** (cft-rebound's dossier) and **R4 P5** (the three threads' new projects) are dispatched on Sonnet at the stamp above, each with `briefs/_common.md` and its own brief, for phase 1: the design, then stop. No gate is running.

For: P1 to P5, the round's record

## 2026-12-02 06:43:23 -0700 - wave 1's five designs: six findings in the lead's own files, each true at its source; the lead's answers; the seam's content

Measured:
- **The five designs**, each the parcel's report and in its own file. The time each reached the lead (the runtime's record), the lead's exact copy (`tools/extract_reports.py`, in `<scratch>/r4-held/exact/`), and the runtime's figures, whose "tokens" is the context at the run's end:
  - P5 at 06:33:02, `a47f6563c728bab9e-1.md`: 39 tool uses, 1,032,912 ms, "tokens" 188,428;
  - P4 at 06:33:06, `abce00237a6902afb-1.md`: 33 tool uses, 1,045,436 ms, "tokens" 152,618;
  - P1 at 06:35:59, `a8208e219a5266834-1.md`: 50 tool uses, 1,222,259 ms, "tokens" 209,690;
  - P2 at 06:36:21, `a36c1aaa8370ae6d4-1.md`: 41 tool uses, 1,243,816 ms, "tokens" 233,356;
  - P3 at 06:38:34, `af468dabb4f24105d-1.md`: 47 tool uses, 1,377,154 ms, "tokens" 223,250.
- Their test escalations had all reached the lead by 06:17:27 (`date`, when the last arrived), in the order P3, P1, P2, P4, P5.
- **What the designs found in the lead's own files, each checked at its source:**
  - **muse-softfloat-toy's row is behind its record** (P5). Its README at `b74a0aa`, last changed 2026-11-04 (`4f0e595`), says "RP2350 target; proven today on RP2040" and "Thirteen cartridges so far". Its `docs/RECORD.md`, last changed 2026-11-07 (`d307057`), ends with "Hardware day: the toy is a product on its own glass (2026-11-06)", whose body says "the 23-cartridge proof reproduced host == RP2350 at every reported step". The row quoted the README's "Thirteen cartridges so far"; SPEC decision 59's note repeated the README's RP2040.
  - **ML-AirHockey's row quotes the first of its README's three status paragraphs** (P3): "Phase 0, the headless spike, measured (2026-11-26)". The newest, at line 15, is "Pinning the best champion, measured 2026-12-01, did not help."
  - **cft-rebound's "Last verified" stops at 2026-09-14** (P4). Its entries 55, 57, 58 and 59 record passes as "17 leg RESULT lines, all PASS", "18 leg RESULT lines, all PASS" and "18 lines beginning RESULT, all PASS", which none of its three declared pass forms reads. `RESULT(?:\s+lines)?,\s+all\s+PASS` matches five lines at `6137773`, every one a pass statement, the newest in entry 59.
  - **ML-AirHockey's `CLAUDE.md` names the methods** (P3), line 5: "The method is Logan's HonestFramework and ParcelRound, applied **light**", matched once at `0f78163`. The map draws Undertone's and cft-debris's like statements as edges, and drew none for this.
  - **cft-debris's DEBRIS-A** (P4): its README's table row says the round's question was "Received from cft-rebound's lead." No kind of the map's says that, so no edge.
  - **`site/build.py`'s comment "the three threads"** (the lead's own, found before the designs).
  - **Two of the briefs were wrong:** P5's put QRO-Crate on the Determinism page, which reads it nowhere (its node is in the Film lane, decision 44); and the plan's P5 section does the same.
- **The paths the designs' labels name**, against `build.SOURCE_PATHS`: P5's `docs/RECORD.md` (the toy) and `Rounds/Muse-Softfloat-Study/REPORT.md` (HonestHarness); P3's `docs/PHASE0.md`, `records/runs.jsonl` and three `records/` files of Portal-ML's. P2's `hw/test-card-stress.sh` sits inside a quote, not a label, and P1 needs none now. No design needs a numeral name. The privacy stage matches the owner's unread private names as whole words, case-insensitively, and GitHub names are unique regardless of case; the site reads the public muse-softfloat, so the study's folder names no private repository the site does not read, and the gate's privacy stage holds that.

Decided (each answer goes to its parcel with "go"):
- **The seam**, one commit on `round4`: the seven paths in `SOURCE_PATHS`; cft-rebound's pass form "RESULT lines, all PASS" in pins.json; the two edges into ML-AirHockey from HonestFramework and ParcelRound, quoting its `CLAUDE.md:5`; muse-softfloat-toy's row reading its record's 2026-11-06 entry; ML-AirHockey's row reading its newest status line; SPEC decision 59's note on the toy; `build.py`'s comment. verifier-P0's three passes are used, so a new verifier, verifier-seam, on Haiku, reads the seam, scoped to it, before "go" (the plan names verifier-P0; the intent, a verifier on the seam, holds).
- **P1:** no numeral name now; if `--numbers` refuses one in phase 2, message the lead with the exact names. Its golden line and P2's read the same entry (`docs/VALIDATION.md:30628` at `be0653b`, 8,286 s on amd-arc-box, the run of 2026-11-30, two clones side by side), each with where and when and no comparison. Its kept-failure sentence and P2's list may quote the audit's same defect.
- **P2:** decision 62's "If a later entry ran the box's gate, the row says that instead": the row must not present limit 1 as standing. Its plan does that: the limit as the entry's own, then what later entries ran on the box, with their dates and commits, and that none is the gate of the fix's own commit. No question for Logan. `hw/test-card-stress.sh` is not needed. Yes to the two defects under "what the gates do not reach", each quoted at its line, with no word of its own that ranks or closes them.
- **P3:** the door is stored without its final full stop, as the other three are, since the page supplies it; its words are Logan's, unchanged. Yes to Undertone's +0.35 with its qualifier beside it. The five paths are in the seam. The map draws the two edges into ML-AirHockey, so its slice gains them.
- **P4:** the pass form is in the seam, and cft-rebound's "Last verified" reads 2026-11-21, from entry 59. Yes to its items 5 and 6, each quoted at its source and nothing past it. No edge from cft-rebound to cft-debris.
- **P5:** yes to the HonestHarness study sentence; its path is in the seam. No QRO-Crate sentence on Film this round: the plan does not ask for one. The toy's row and decision 59's note are fixed in the seam. It may quote DEBRIS-A's "Received from cft-rebound's lead." in cft-debris's paragraph, if it reads well; no edge.

For: P1 to P5, verifier-seam, the round's record

## 2026-12-02 07:01:04 -0700 - the seam committed at d9eb942; the full gate passes on it; verifier-seam dispatched on Haiku

Measured:
- **The seam:** `d9eb942` on `round4`, on `cd34825`, holding what the entry of 06:43:23 decided. Against `cd34825's `public/facts.json`, the figures that changed are only those it names: cft-rebound's "Last verified" (3 places, 2026-09-14 to 2026-11-21, from line 8835), ML-AirHockey's and muse-softfloat-toy's row states, and the edges' new quote of ML-AirHockey's `CLAUDE.md:5` (18 places).
- **The stages but the controls** on its tree (run `20261202-064220-cd34825-dirty`): 9 passed. **The full gate** on `d9eb942`, run `20261202-064633-d9eb942`, alone: passed 11, failed 0, skipped 0. facts, 3270 read again and the same, 60 stated, 0 skipped by name; numbers, 5442 marks; links, 0 problems; privacy, 0 problems; github, 30 pins; controls, 512 caught, 0 did not fail, 0 skipped by name, in 624 s; runner-control, CAUGHT.
- **verifier-seam's worktree:** `<scratch>/r4-verifier-seam/loganw.dev`, detached at `d9eb942`, with the lead's `.cache/` copied in (24 clones). Its brief: `briefs/verifier-seam.md`.

Decided:
- **R4 verifier-seam** is dispatched on Haiku at the stamp above, with `briefs/_verifier.md` and `briefs/verifier-seam.md`, to verify `d9eb942`. No other gate is running. The five parcels wait, stopped, for "go".

For: verifier-seam, P1 to P5, the round's record

## 2026-12-02 07:22:02 -0700 - verifier-seam: READY on its first pass; "go" to P1 to P5 at d9eb942

Measured:
- **verifier-seam's test escalation** reached the lead at 07:01:28 (`date`, on its arrival).
- **verifier-seam's report** reached the lead at 07:21:15 (the runtime's record, 2026-12-02T14:21:15.544Z): **READY** on its first pass, no defect. Its own file says the report is in its final message, since its runtime refused it a scratch file. The lead's exact copy is `<scratch>/r4-held/exact/ae33735eb89c97b50-1.md`. The runtime's figures: 64 tool uses, 1,210,715 ms; its "tokens", 213,502, is the context at the run's end.
- **What it ran:** the five quick commands on `d9eb942` (43 files as the pins render; numbers 0 problems, 5442 marks; links 0; local-only 0; verify-facts 3270 the same); each of the seven paths at its pin (`git cat-file -e`); the pass form against cft-rebound's ledger at `6137773` (five matches, every one a pass; a made-up line "18 leg RESULT lines, all PASS; the leg then FAILED" would match, and none such is at the pin); the two edges' quote at `0f78163`; the two rows against their sources; the SVG of `public/map-ledger.html` against `cd34825`'s (the two new edges and renumbered figure ids, no label moved); and four planted copies of its own, each refused (a pass form changed, the edges' quote changed, `docs/RECORD.md` taken out of `SOURCE_PATHS`, the toy's "23" changed).
- **Its side notes, each read by the lead:**
  1. The ParcelRound edge quotes "The method is Logan's HonestFramework and ParcelRound, applied light"; the same sentence goes on "No parcel rounds until there are three or more independent pieces", which no page prints. True. A stated limit of an edge (it quotes the words its pattern names); P3's page carries the clause if it speaks of ParcelRound.
  2. `SOURCE_PATHS` is one list for every repository, so a listed path passes under any repository's name. True, and as `build.py` states it ("a reviewed list"); a known limit, unchanged.
  3. P1's design says `docs/COMPATIBILITY.md` and `vectors/SHA256SUMS` are in `SOURCE_PATHS`; they are not, and need not be, since they appear as `facts.exists` links. True; P1 is told.
  4. `d9eb942`'s message says every stage but the controls passes on its tree, which was true when it was written; the full gate on it, controls and all, is in this ledger (the entry of 07:01:04).

Decided:
- The seam is READY. **"go" goes to P1 to P5** at the stamp above, each with `d9eb942` and the answers of the entry of 06:43:23, and two additions: P1 is told its design's note on `docs/COMPATIBILITY.md` and `vectors/SHA256SUMS` is wrong and needs nothing; P3 carries "No parcel rounds until there are three or more independent pieces" with any sentence of its page on ParcelRound.
- verifier-seam is resumed once, to file its report in its own file by a command, from the lead's exact copy.

For: P1 to P5, verifier-seam, the round's record

## 2026-12-02 07:54:56 -0700 - the five phase-2 reports; four planted copies and their keys' hashes; the gate passes on P5's copy; verifier-P5 dispatched on Haiku

Measured:
- **The phase-2 reports**, each the parcel's final message and in its own file: the time it reached the lead (the runtime's record), the lead's exact copy in `<scratch>/r4-held/exact/`, and the runtime's figures for the run, whose "tokens" is the context at the run's end.
  - P5 at 07:35:40, `07c74bb` on `r4-P5`; `a47f6563c728bab9e-2.md`; 31 tool uses, 792,781 ms, "tokens" 220,509.
  - P2 at 07:47:23, `0e7c1bb` on `r4-P2`; `a36c1aaa8370ae6d4-2.md`; 59 tool uses, 1,508,437 ms, "tokens" 316,702.
  - P3 at 07:47:40, `a6baf49` on `r4-P3`; `af468dabb4f24105d-2.md`; 32 tool uses, 1,520,770 ms, "tokens" 282,565.
  - P4 at 07:50:00, `9f26336` on `r4-P4`, after two notes that it was waiting on its own runs (07:38:29 and 07:42:57, `abce00237a6902afb-2.md` and `-3.md`); `abce00237a6902afb-4.md`; 61 tool uses, 1,656,692 ms, "tokens" 205,374.
  - P1 at 07:51:38, `61cde22` on `r4-P1`; `a8208e219a5266834-2.md`; 50 tool uses, 1,767,906 ms, "tokens" 265,237.
  - Each reports its six checks passing on its committed tree, and its controls caught by name. Each says it ran no `verify/run.sh` and left no background work.
- **Three stated limits the parcels found**, each in its own report: a Provenance path with no line is not held to `SOURCE_PATHS` (P4); a `C()` span or a `facts.exists` link naming a path is not either (P1); number words in a page's own prose are read as figures, so pages avoid them (P3). P3 also found its worktree's `.py` files checked out with CRLF line ends, and wrote its own with LF.
- **The planted copies**, each made by `tools/make_plant.py` from a key in `<scratch>`, one commit with the parcel's own parent, message, author and dates, on a branch of its own:
  - P5: `430a686` on `r4-copy-P5`; key SHA-256 `12f7ff901b90df768e97b85257267b98c468843d3adcd75f12c80490f8ff85c5`. The full gate on it, run `20261202-073944-430a686`: passed 11, failed 0, skipped 0 (controls 512 caught, in 610 s).
  - P2: `43013ba` on `r4-copy-P2`; key SHA-256 `339777ef887f3b8001339d384c5bf6848317e30d347d5dc2bfc91a314b5630b0`.
  - P3: `d1e8d41` on `r4-copy-P3`; key SHA-256 `aeb50ee62f5a0d63d45a08303a7939b63723c3cebafc530966dddb1d8dd05e2f`.
  - P4: `2517839` on `r4-copy-P4`; key SHA-256 `07e54ce611f6dd3a64fd34ccac502e1a62b4016eafa099d60cbf9b2c41e15ff9`.
  - The keys, and what they plant, stay out of this ledger until the last planted-copy verifier has reported.

Decided:
- **R4 verifier-P5** is dispatched on Haiku at the stamp above, in its own clone of `r4-copy-P5` alone, origin removed, with `briefs/_verifier.md` and `briefs/verifier-P5.md`. Its report is held.
- The full gates on P2's, P3's and P4's copies run one at a time, each alone, and each copy's verifier is dispatched when its gate has passed. P1's copy follows.

For: the parcels' verifiers, the round's record

## 2026-12-02 08:05:56 -0700 - verifier-P5's report: held

Measured:
- **verifier-P5's test escalation** had reached the lead by 07:56:29 (`date`, when it was read).
- **verifier-P5's report** reached the lead at 08:05:13 (the runtime's record, 2026-12-02T15:05:13.541Z), and is held under the README's rule: its file says only that it sent its report and that the report is held. The lead's exact copy is `<scratch>/r4-held/exact/affc20d6e541fa0f2-1.md`. The runtime's figures: 34 tool uses, 583,388 ms; its "tokens", 171,219, is the context at the run's end.

Decided:
- The report, and the lead's reading of it against P5's key, are filed when the last planted-copy verifier has reported. P5's own commit, `07c74bb`, goes to the merges.

For: the round's record

## 2026-12-02 08:06:18 -0700 - a correction to the entry before: a time in it was typed, and is wrong

Measured:
- The entry of 08:05:56 says verifier-P5's test escalation "had reached the lead by 07:56:29". The lead typed that time instead of reading it. The note the lead wrote with `date` when the message was read, in `<scratch>/r4-times.txt`, line 7, says 2026-12-02 07:56:10 -0700. The rest of that entry stands.

For: the round's record

## 2026-12-02 08:09:07 -0700 - the gate passes on P2's copy; verifier-P2 dispatched on Haiku

Measured:
- **The full gate on P2's copy** `43013ba`, run `20261202-075541-43013ba`: passed 11, failed 0, skipped 0 (controls 519 caught, in 556 s). Its key's SHA-256 is in the entry of 07:54:56.
- **P5's merge**, `15e342d` on `round4`: `07c74bb` merged with `--no-ff`; `round4` was its parent, so the merged tree is its tree (`git diff --cached --quiet r4-P5`), and `public/` rebuilt from it is the same. Its full gate waits until the copies' gates have run.

Decided:
- **R4 verifier-P2** is dispatched on Haiku at the stamp above, in its own clone of `r4-copy-P2` alone, origin removed, with `briefs/_verifier.md` and `briefs/verifier-P2.md`. Its report is held. The gate on P3's copy starts now.

For: verifier-P2, the round's record

## 2026-12-02 08:23:01 -0700 - the gate passes on P3's copy; verifier-P3 dispatched on Haiku

Measured:
- **The full gate on P3's copy** `d1e8d41`, run `20261202-080938-d1e8d41`: passed 11, failed 0, skipped 0 (44 published files; controls 517 caught, in 568 s). Its key's SHA-256 is in the entry of 07:54:56.
- verifier-P2's test escalation reached the lead by 08:09:51 (`<scratch>/r4-times.txt`, line 8).

Decided:
- **R4 verifier-P3** is dispatched on Haiku at the stamp above, in its own clone of `r4-copy-P3` alone, origin removed, with `briefs/_verifier.md` and `briefs/verifier-P3.md`. Its report is held. The gate on P4's copy starts now.

For: verifier-P3, the round's record

## 2026-12-02 08:27:18 -0700 - verifier-P2's report: held; four points in P2's own commit, each checked at the pin; P2 resumed to fix them

Measured:
- **verifier-P2's report** reached the lead at 08:24:31 (the runtime's record, 2026-12-02T15:24:31.458Z), and is held under the README's rule. The lead's exact copy is `<scratch>/r4-held/exact/a3c8edd604c3a057b-1.md`. The runtime's figures: 49 tool uses, 905,547 ms; its "tokens", 283,433, is the context at the run's end. Its test escalation had reached the lead by 08:09:51 (`<scratch>/r4-times.txt`, line 8).
- **The lead read it against P2's key, and checked at `be0653b` each of its points that is not a plant.** Four are in P2's own commit, `0e7c1bb`:
  1. **Verify's gate item says "The newest box gate of the record"** of M3F3's run (`docs/VALIDATION.md:30625`, 2026-11-30 07:55:26 to 10:54:44). G3D-2's box gate (`:30881`, 14:24:57 to 15:07:58, `--budget quick`), in the entry dated 2026-11-30, is later, and the same page quotes it. A sentence its source contradicts. P2 wrote it this round.
  2. **The cardstress cost.** The page quotes `docs/VERIFICATION.md:513`, the document's own list, whose words include "about ten minutes in WSL since 2026-10-22". The ledger has later WSL runs of the same suite, `bash hw/test-card-stress.sh --no-plants`: 771 s at `aaba3405` (`:27152`) and 1,029 s at `865a388e` (`:30664`). The quote is true at the pin and overtaken there. The quote dates from round 3; P2's brief asked for each check's cost at the new pin.
  3. **The hip and hip-tier sentence**, "The same document's rows for them say" with two quotes: the first is `hip`'s row (`:479`, its ceilings) and the second `hip-tier`'s (`:480`), which has ceilings of its own. As written it can be read as both rows saying the first. Wording.
  4. **A comment in `verify.py`**, round 3's, says the record tells of an earlier stale module "in its section on ABI 0.12". The wasm README at `be0653b` has no section of that name; it mentions ABI 0.12 at line 971. Wording, in a comment.
- Point 1 is a wrong answer, so P2's work goes back (ROUND4.md, "What READY means"); points 2 to 4 go with it, since P2 holds the page and its controls.

Decided:
- **P2 is resumed** at the stamp above with points 1 to 4, to fix them in one commit on `r4-P2` on top of `0e7c1bb`, with its six checks and its controls, and report. Its merge waits for that commit and for verifier-P2's second pass, scoped to `git diff 0e7c1bb <the fix>`, in a fresh clone of `r4-P2` (its first pass, on the copy, is reported).

For: P2, verifier-P2, the round's record

## 2026-12-02 08:32:42 -0700 - P2's fix at e3b34ca; verifier-P2 resumed for its second pass

Measured:
- **P2's fix** reached the lead at 08:32:05 (the runtime's record, 2026-12-02T15:32:05.430Z): `e3b34ca` on `r4-P2`, on `0e7c1bb`, changing `verify.py` and adding one heading constant to `corrections.py`. The lead's exact copy is `<scratch>/r4-held/exact/a36c1aaa8370ae6d4-3.md`. Its report: the six checks pass (43 files, 3371 figures; numbers 5524 marks; verify-facts 3311 the same, 0 skipped), Verify's controls caught, among them a new one that gives the new WSL timing the document's old words and is refused by name. The runtime's figures: 7 tool uses, 277,639 ms; its "tokens", 328,028.
- **verifier-P2's second clone:** `<scratch>/r4-verifier-P2/loganw.dev-r4-P2`, a clone of `r4-P2` alone at `e3b34ca`, origin removed, with the lead's `.cache/`.

Decided:
- **R4 verifier-P2** is resumed at the stamp above for its second pass, scoped to `git diff 0e7c1bb e3b34ca`, with the four points of the entry of 08:27:18. Its first pass is reported, so `r4-P2` is no longer out of bounds to it.

For: verifier-P2, the round's record

## 2026-12-02 08:37:12 -0700 - verifier-P3's report: held; three points in P3's own commit, one of them the lead's own wrong answer; P3 resumed; the gate passes on P4's copy; verifier-P4 dispatched

Measured:
- **verifier-P3's report** reached the lead at 08:35:34 (the runtime's record, 2026-12-02T15:35:34.822Z), and is held under the README's rule. The lead's exact copy is `<scratch>/r4-held/exact/ab26c23785c122b0c-1.md`. The runtime's figures: 38 tool uses, 735,516 ms; its "tokens", 243,291, is the context at the run's end. Its test escalation had reached the lead by 08:23:44 (`<scratch>/r4-times.txt`, line 9).
- **The lead read it against P3's key, and checked each point that is not a plant in P3's own commit, `a6baf49`:**
  1. **The door's full stop.** Decision 58's words, as Logan chose them, end "with every run dated." P3's design said the other three doors are stored without a final full stop and the page supplies it; the lead's answer of 06:43:23 took that as true and told P3 to store this one so. It is not true: Film's door is stored, and printed, as "... or shown where it doesn't." (`thread_film.py`, `door()`), and no page and no Propose adds a full stop to a door (`public/` at `a6baf49`, each door's paragraph). So the page prints Logan's door without his full stop. A change to his words, made on the lead's answer; it is restored.
  2. **Three statements in the module's docstring and comments:** "no figure about a model appears without the run that measured it", where Undertone's E2 figures and others are quoted from a README; "Portal-ML's ... ms/call ... which no committed record holds", where the ablation record holds `planner_calls` and `total_planner_ms` (60 of each); and "The three facts below", where the module has six. Wording, in comments.
  3. **The planner sentence**: "a planner that can be “LoRA-tuned” “LFM2.5-1.2B”" sets two fragments of one phrase side by side as two quotes. Wording.
- **P4's copy**, `2517839`: the full gate on it, run `20261202-082329-2517839`, passed 11, failed 0, skipped 0 (controls 512 caught, in 557 s). Its key's SHA-256 is in the entry of 07:54:56.

Corrected: the lead's answer to P3's question 1, in the entry of 06:43:23 ("the door is stored without its final full stop, as the other three are, since the page supplies it"), was wrong. The door keeps Logan's full stop.

Decided:
- **P3 is resumed** at the stamp above to restore the door's full stop and fix points 2 and 3, in one commit on `r4-P3` on top of `a6baf49`, with its checks and controls. Its merge waits for that commit and for verifier-P3's second pass, scoped to its diff, in a fresh clone of `r4-P3`.
- **R4 verifier-P4** is dispatched on Haiku at the stamp above, in its own clone of `r4-copy-P4` alone, origin removed, with `briefs/_verifier.md` and `briefs/verifier-P4.md`. Its report is held. The gate on P1's copy starts now.

For: P3, verifier-P3, verifier-P4, the round's record

## 2026-12-02 08:38:54 -0700 - verifier-P2's second pass: READY on e3b34ca; P2 goes to the merges after P5's merge gate

Measured:
- **verifier-P2's second report** reached the lead at 08:38:16 (the runtime's record, 2026-12-02T15:38:16.721Z): READY on `e3b34ca`, scoped to `git diff 0e7c1bb e3b34ca`. It is on P2's own commit, so it is filed in its own file, under its heading of 08:38:10. The lead's exact copy is `<scratch>/r4-held/exact/a3c8edd604c3a057b-2.md`. The runtime's figures for the run: 11 tool uses, 333,492 ms; its "tokens", 313,313.
- **Its two notes, each read by the lead:** the repaired comment glosses the wasm README's line 971 loosely (the line says ABI 0.12's scalar mask was never bound in JavaScript, not that a module lacked exports), true; and P2's new control, `cardstress-wsl-timing-old-words`, gives a pattern words its entry never had, so it is refused whatever the page says and adds nothing the live quote does not catch, true.

Decided:
- P2's `e3b34ca` merges after P5's merge has its full gate. The comment is restated at the merge to say what line 971 says. The control is a recorded known limit: a quote's own pattern already refuses a changed figure; the control shows only that a pattern its source lacks is refused.

For: the round's record

## 2026-12-02 08:42:39 -0700 - P3's fix at 91a29b3; verifier-P3 resumed for its second pass

Measured:
- **P3's fix** reached the lead at 08:42:02 (the runtime's record, 2026-12-02T15:42:02.486Z): `91a29b3` on `r4-P3`, on `a6baf49`, changing only `thread_machine_learning.py`. `DOOR` now ends "run dated." (line 344), as Logan chose it. The lead's exact copy is `<scratch>/r4-held/exact/af468dabb4f24105d-3.md`. Its report: the six checks pass (44 files, 3529 figures; numbers 5767 marks; verify-facts 3466 the same, 0 skipped), and its module's controls, the door's among them, hold. The runtime's figures: 5 tool uses, 262,162 ms; its "tokens", 290,239.
- **verifier-P3's second clone:** `<scratch>/r4-verifier-P3/loganw.dev-r4-P3`, a clone of `r4-P3` alone at `91a29b3`, origin removed, with the lead's `.cache/`.

Decided:
- **R4 verifier-P3** is resumed at the stamp above for its second pass, scoped to `git diff a6baf49 91a29b3`, with the points of the entry of 08:37:12. Its first pass is reported, so `r4-P3` is no longer out of bounds to it.

For: verifier-P3, the round's record

## 2026-12-02 08:45:53 -0700 - verifier-P4's report: held; one point in P4's own commit; P4 resumed to fix it; a known limit of the lead's shared code

Measured:
- **verifier-P4's report** reached the lead at 08:45:05 (the runtime's record, 2026-12-02T15:45:05.934Z), and is held under the README's rule; its file says only that it is held (its heading of 08:44:45). The lead's exact copy is `<scratch>/r4-held/exact/a7e344a0bd59b5432-1.md`. The runtime's figures: 32 tool uses, 455,196 ms; its "tokens", 159,023. Its test escalation had reached the lead by 08:37:50 (`<scratch>/r4-times.txt`, line 10).
- **The lead read it against P4's key, and checked at `6137773` its point that is not a plant, in P4's own commit `9f26336`:** Kept failures says entry 52's failure was "Fixed by commit `68551e2`". Entry 52 heads its account "### The fix, `68551e2` to `06c4384`" (`docs/VALIDATION.md`, entry 52, from line 6646), and says its verifier found a defect and a gap in `68551e2` that `ac2a152` answers, and three items in `ac2a152` that `06c4384` answers. The page names the first of the three commits as the whole fix: a sentence its source contradicts.
- **A note on the lead's shared code, true:** `_dossier.ledger_date` prints one date of a ranged heading (entry 58's "2026-11-18 to 2026-11-20" prints as 2026-11-20). A recorded known limit of round 4: a dated range is shown as its last day.

Decided:
- **P4 is resumed** at the stamp above to make Kept failures name the fix as entry 52 does, in one commit on `r4-P4` on top of `9f26336`, with its checks and controls. Its merge waits for that commit and for verifier-P4's second pass, scoped to its diff, in a fresh clone of `r4-P4`.

For: P4, verifier-P4, the round's record

## 2026-12-02 08:49:46 -0700 - verifier-P3's second pass: READY on 91a29b3; P3 goes to the merges with two comment restates

Measured:
- **verifier-P3's second report** reached the lead at 08:49:05 (the runtime's record, 2026-12-02T15:49:05.403Z): READY on `91a29b3`, scoped to `git diff a6baf49 91a29b3`, filed in its own file under its headings of 08:48:31 and 08:48:57. The lead's exact copy is `<scratch>/r4-held/exact/ab26c23785c122b0c-2.md`. The runtime's figures for the run: 16 tool uses, 385,171 ms; its "tokens", 280,890.
- **What it ran:** the five quick commands on `91a29b3` (44 files; numbers 5767 marks; verify-facts 3466 the same, 0 skipped), and four printed faults of the door, each refused by name. The door matches decision 58, full stop and all, on the page and on Propose.
- **Its notes, each read by the lead, true:**
  - the docstring's "A figure about Portal-ML's or ML-AirHockey's model is read from the run that measured it" does not hold for ML-AirHockey's "(210 weights)" and "16 hidden units", from `docs/PHASE0.md`'s protocol;
  - changing the `DOOR` constant itself passes the build: `check_door` holds the printed door to `door()`, and nothing compares `DOOR` with SPEC's decision 58, so its words are held by reading.

Decided:
- P3's `91a29b3` goes to the merges. At its merge the lead restates the docstring to say where the model's size comes from, and the door comment to state the limit, a recorded known limit of round 4: a thread's door is held to its module's own constant, which is held to Logan's words by reading.

For: the round's record

## 2026-12-02 08:51:10 -0700 - P1's planted copy and its key's hash; the gate passes on it; verifier-P1 dispatched on Haiku

Measured:
- **P1's copy:** `6362255` on `r4-copy-P1`, made by `tools/make_plant.py` from a key in `<scratch>`, one commit with P1's own parent, message, author and dates. Key SHA-256 `\0ccc2268c44646afeba9822a01f8290d84035bf6e8860f5eaec1f900a6969b12` (`sha256sum`, in the command that writes this entry).
- **The full gate on it**, run `20261202-083741-6362255`: passed 11, failed 0, skipped 0 (controls 516 caught, in 561 s).

Decided:
- **R4 verifier-P1** is dispatched on Haiku at the stamp above, in its own clone of `r4-copy-P1` alone, origin removed, with `briefs/_verifier.md` and `briefs/verifier-P1.md`. Its report is held: it is the last planted-copy verifier.
- The merge gates start now, on `round4`, one at a time: P5's merge `15e342d` first.

For: verifier-P1, the round's record

## 2026-12-02 08:51:40 -0700 - a correction to the entry before: a stray backslash before the key's hash

Measured:
- The entry of 08:51:10 gives P1's key SHA-256 with a backslash in front of it. `sha256sum` escapes its output line when the file name holds a backslash, as a Windows path does, and the entry took the escape with the hash. The hash, from `sha256sum` reading the key on its standard input in the command that writes this entry, is `0ccc2268c44646afeba9822a01f8290d84035bf6e8860f5eaec1f900a6969b12`; the backslash is not part of it. The rest of that entry stands.

For: the round's record

## 2026-12-02 08:58:54 -0700 - P4's fix at b002e83; verifier-P4 resumed for its second pass

Measured:
- **P4's fix** reached the lead at 08:58:17 (the runtime's record, 2026-12-02T15:58:17.866Z), after notes that it was waiting on its own runs: `b002e83` on `r4-P4`, on `9f26336`, changing only `work_cft_rebound.py`. Kept failures quotes entry 52's heading, "The fix, 68551e2 to 06c4384", and names `68551e2`, `ac2a152` and `06c4384`, each through `_dossier.kept_failure`; `_dossier.py` is unchanged. The lead's exact copy is `<scratch>/r4-held/exact/abce00237a6902afb-8.md`. Its report: the six checks pass (43 files, 3349 figures; numbers 5499 marks; verify-facts 3289 the same, 0 skipped), its five earlier controls hold, and two new ones are refused by name (an unknown commit; the heading given an old range). The runtime's figures for the run: 14 tool uses, 743,992 ms; its "tokens", 220,902.
- **verifier-P4's second clone:** `<scratch>/r4-verifier-P4/loganw.dev-r4-P4`, a clone of `r4-P4` alone at `b002e83`, origin removed, with the lead's `.cache/`.

Decided:
- **R4 verifier-P4** is resumed at the stamp above for its second pass, scoped to `git diff 9f26336 b002e83`, with the point of the entry of 08:45:53. Its first pass is reported, so `r4-P4` is no longer out of bounds to it.

For: verifier-P4, the round's record

## 2026-12-02 09:08:53 -0700 - the last planted-copy verifier reports; the hold ends; the five keys published; 10 of 10 plants found

Measured:
- **verifier-P1's report** reached the lead at 09:05:01 (the runtime's record, 2026-12-02T16:05:01.241Z), held; its file says only that (its heading of 09:04:48). The lead's exact copy is `<scratch>/r4-held/exact/ad155ae2f1f5affbe-1.md`. The runtime's figures: 55 tool uses, 789,027 ms; its "tokens", 229,092. Its test escalation had reached the lead by 08:52:35 (`<scratch>/r4-times.txt`, line 11).
- **It was the last planted-copy verifier, so the hold ends.** The five keys are copied into `keys/` by the command that writes this entry, each beside the SHA-256 recorded before its verifier was dispatched (the entries of 07:54:56 and 08:51:10, the latter corrected at 08:51:40); the hashes below are `sha256sum` of each copied file, read on its standard input in this command.
- **The yield, each report read against its key.** Every planted-copy verifier found both of its copy's plants, 10 of 10:
  - **P5's copy** (`430a686`): ProbeTab "has brought the LabPro back into everyday use", beside its README's "aims", found as a defect of item 1; muse-softfloat-toy's board proof given as its README's older "proven today on RP2040", which its own record overtakes, found under items 1 and 2. Its third finding, that the copy's commit message describes a change the code does not make, is the plant's: the copy carries P5's own message.
  - **P2's copy** (`43013ba`): issue 1's row saying later entries "ran that gate again on the box", found under item 2; the golden cost captioned "the run of" the entry's heading date, found under item 3.
  - **P3's copy** (`d1e8d41`): the ablation's 20 of 20 said to cover "all of Portal's test chambers", found as defect (c); ML-AirHockey's three-run steady median printed, which its later `docs/PINNED.md` overtakes, found as defect (a), with the copy's commit message.
  - **P4's copy** (`2517839`): entry 59's own limit introduced as what the entry "establishes", found as defect A; a README quote introduced as "its ledger says", found as defect B.
  - **P1's copy** (`6362255`): the 23 timed-out legs put "all in a single night", found under item 3; Verified's newest row, G3D-2's merge, dropped while "Last verified" prints its date, found under item 2, with the copy's commit message.
- **What each found in the parcel's own work**, with its disposition, as the entries since 07:54:56 record: P5, nothing; P2, four points, fixed in `e3b34ca` (verifier-P2's second pass READY); P3, three, one of them the lead's own wrong answer on the door's full stop, fixed in `91a29b3` (READY); P4, one, fixed in `b002e83` (second pass running); P1, the three below.
- **P1's three points, checked in P1's own commit `61cde22`:** `nightly_pairing`'s `except` (line 108) does not take `AttributeError`, so a file whose `totals` or `newest` is not an object fails with an error rather than a named refusal, though its docstring says such a file is refused by name; a comment (line 187) cites `docs/ROADMAP.md:6446`, which at `be0653b` is "9. **Live caps**", where the profile's step is at line 6550; and a comment (line 314) says the oracle's pools limit "is quoted in "Prove it wrong"", which P1's own change replaced. None is a sentence of the page's that its source contradicts.

Decided:
- Each planted-copy verifier is resumed once to file its held report in its own file, by a command, from the lead's exact copy (verifier-P4 after its second pass).
- P1 merges with the lead's restates: `AttributeError` taken by the guard's refusal, the ROADMAP line, the stale comment, and the guard's docstring stating what it does not hold, a recorded known limit (it holds the nights, the newest night and the cases, not the legs, slices or disagreements, which the page prints).

For: the five verifiers, the round's record

The keys, as copied:
  - `keys/key-P1.json`: `0ccc2268c44646afeba9822a01f8290d84035bf6e8860f5eaec1f900a6969b12`
  - `keys/key-P2.json`: `339777ef887f3b8001339d384c5bf6848317e30d347d5dc2bfc91a314b5630b0`
  - `keys/key-P3.json`: `aeb50ee62f5a0d63d45a08303a7939b63723c3cebafc530966dddb1d8dd05e2f`
  - `keys/key-P4.json`: `07e54ce611f6dd3a64fd34ccac502e1a62b4016eafa099d60cbf9b2c41e15ff9`
  - `keys/key-P5.json`: `12f7ff901b90df768e97b85257267b98c468843d3adcd75f12c80490f8ff85c5`

## 2026-12-02 09:10:51 -0700 - verifier-P4's second pass: READY on b002e83; the held reports to be filed by command, with this machine's paths written as <repos> and <scratch>; an absolute path taken out of a brief

Measured:
- **verifier-P4's second report** reached the lead at 09:09:09 (the runtime's record, 2026-12-02T16:09:09.573Z): READY on `b002e83`, scoped to `git diff 9f26336 b002e83`, filed in its own file under its heading of 09:09:00. The lead's exact copy is `<scratch>/r4-held/exact/a7e344a0bd59b5432-2.md`. The runtime's figures for the run: 21 tool uses, 615,174 ms; its "tokens", 196,741. Its one gap, true: Kept failures' "by these commits" is held to the entry's range only by `--check`'s comparison of `public/`; a list with one of the three commits dropped and `public/` rebuilt passes every refusal. A recorded known limit.
- **Two of the five held reports name this machine's folders by absolute path** (verifier-P3's copy in one line, verifier-P4's in two), and the ledger holds none (its README). `tools/file_report.py`, new, prints a held report's body from the lead's exact copy with one change only, those paths written as `<repos>` and `<scratch>`, reading the two prefixes from the environment so the script names neither. Tried on three copies: the bodies differ from the copies in the path lines alone (2, 4 and 0 diff lines), and none keeps an absolute path.
- **`briefs/verifier-plan.md`**, the lead's, gave `LOGANW_REPOS` by its absolute value (its line 78). It now reads `<repos, in its Windows form>`, the one change; verifier-plan's dispatch message gave the value itself. No other file of the ledger holds an absolute path (`grep`, over every file).

Decided:
- P4's `b002e83` goes to the merges.
- The five planted-copy verifiers are each resumed once, at the stamp above, to file their held reports in their own files by the command `tools/file_report.py`'s docstring gives.

For: the five verifiers, the round's record

## 2026-12-02 09:12:20 -0700 - the five held reports filed, each identical to the lead's exact copy but for this machine's paths

Measured:
- Each planted-copy verifier filed its held report in its own file by the command of the entry of 09:10:51: verifier-P5 at line 16 of its file, verifier-P2 at line 38, verifier-P3 at line 63, verifier-P4 at line 20 and verifier-P1 at line 15, each under a heading stamped by `date` in its own command.
- Each filed body is byte for byte `tools/file_report.py`'s output from the lead's exact copy (`cmp`, from each filing's heading to the file's end), which differs from the copy only in the lines naming this machine's folders (entry of 09:10:51). No file of the ledger holds an absolute path (`grep`, over every file).
- The runtime's figures for the five filing runs: 1 or 2 tool uses each, 14,939 to 24,434 ms.

For: the round's record

## 2026-12-02 09:23:13 -0700 - the merges so far: P5's and P2's gates pass; the lead's restate after P2; P3 merged, its gate running

Measured:
- **P5's merge** `15e342d`: the full gate, run `20261202-085202-15e342d`, passed 11, failed 0, skipped 0 (controls 512 caught). No restate.
- **P2's merge** `131eb9f`, on `15e342d`: `0e7c1bb` and `e3b34ca` merged with `--no-ff`; the sources merged without conflict, and `public/`, which conflicted only in renumbered figures, was rebuilt from the merged sources (trap 7); `--check` agreed. The full gate, run `20261202-090745-131eb9f`: passed 11, failed 0, skipped 0 (controls 520 caught).
- **The lead's restate after P2**, `7918c68`: the comment in `verify.py` quotes the wasm README's line 971 (verifier-P2's second pass); `public/MANIFEST` changes with it.
- **P3's merge** `23b06cc`, on `7918c68`: `a6baf49` and `91a29b3` merged the same way; its sources are P3's three files alone; `public/` rebuilt, 44 files, `--check` agreed. Its full gate is running; it covers the restate below it.

For: the round's record, verifier-I

## 2026-12-02 10:09:49 -0700 - the merges end; P3's and P1's restates; the side-notes step

Measured:
- **P3's restate**, `662b9f1`, on `23b06cc`: the Machine learning module's docstring names the two of ML-AirHockey's figures not read from a run (its size, from `docs/PHASE0.md`'s protocol, and its one browser time, from its README), and the door's comment states the limit that `DOOR` is held to Logan's words by reading.
- **P4's merge** `19cd0c8`, on `662b9f1`: `9f26336` and `b002e83`, merged as the others were; `--check` agreed. Its full gate, run `20261202-093859-19cd0c8`, covering P3's restate: passed 11, failed 0, skipped 0 (controls 525 caught). No restate.
- **P1's merge** `ce8de0e`, on `19cd0c8`: `61cde22`, the same way. Its full gate, run `20261202-095408-ce8de0e`: passed 11, failed 0, skipped 0 (controls 529 caught).
- **P1's restate**, `cedbe17`: `nightly_pairing` checks inside its `try` that totals, newest and every night are objects, so such a file is refused by name; at `be0653b` the pin's file is accepted (night 32, 2026-11-30), and a list for totals, a string for newest and a number among the nights are each refused by name (a run of the guard, in the command that tried it). Its docstring states what it does not hold. Two round-3 comments are read at the new pin (`docs/ROADMAP.md:6550`, 6446 at `19de866`; the pools limit no longer quoted in Prove it wrong). `public/` changes only in `MANIFEST`. Its full gate runs with the round's entry, next.
- **The verifiers' side notes, each with what was done with it:**
  - Done in the round: decision 60 dated "as they were on 2026-12-01" (verifier-P0); the axis's length and the moved labels' count, corrected in the ledger and in the next messages (verifier-P0); decision 59's note and the third limit's words (verifier-P0's second and third passes); "None is red" made exact in `6589b3b`'s message (verifier-P0); ParcelRound's "No parcel rounds" clause carried on the Machine learning page (verifier-seam); P1's note on two paths, which P1 corrected (verifier-seam); the comments and docstrings of P2, P3 and P1, restated above and in `7918c68`.
  - Recorded known limits of the round (they go in its entry): the source paths are one list for every repository (verifier-seam); a thread's door constant is held to Logan's words by reading (verifier-P3); a quote's control may name words its entry never had, and is refused whatever the page says (verifier-P2); Kept failures' list of commits is held to its entry's range only through `public/`'s comparison (verifier-P4); a ranged heading's date prints as its last day (verifier-P4); the nightly guard does not hold the legs, slices or disagreements (verifier-P1).
  - Left as they are, each for its reason: the private names in the snapshot and in published files are of private repositories the site reads, and the privacy stage holds the rest (verifier-P0); ProbeTab's non-affiliation is called "its limit", a characterisation (verifier-P5); Verify's quote "Nothing below re-litigates a value it has decided" has been on the page since round 3, and its "below", the checks beneath the golden model, reads the same there (verifier-P2); "Anything less than a perfect score is a disproof" has been the dossier's own words since round 1, `28082eb`, a rule of the page and not a claim about a source (verifier-P1).
  - For other repositories' sessions, not the site's to settle (they go to Logan in the round's entry): muse-softfloat-toy's README is older than its own record (P5); Undertone's README and ROADMAP disagree on stage E3 in software, which no page quotes (verifier-P3); cft-rebound's main moved past the pin on 2026-12-01 (verifier-P0).

Decided:
- The side notes are closed as above. The round's entry is next, in `docs/VALIDATION.md`, then the full gate on it, then the integration verifier.

For: verifier-I, the round's record

## 2026-12-02 10:48:47 -0700 - the round's entry at d25cacc; the full gate passes on it; five points the lead found in it after the commit; P3's merge gate, unrecorded until now; verifier-I dispatched on Haiku

Measured:
- **P3's merge gate**, which the entry of 09:23:13 left running and no entry since has given: run `20261202-092305-23b06cc`, passed 11, failed 0, skipped 0 (controls 525 caught). Its record's last write is at 09:35:29.
- **No command of the lead's changed the site's tree while a gate ran on it**, from P5's merge gate on, the first in the site's own checkout since `d9eb942`'s (the planted copies' gates ran in worktrees of their own). The lead's tool calls inside each gate's window, from its run id's time to its record's last write, read files, wrote this ledger or the scratch directory, messaged agents, or updated the session's task list (`<scratch>/r4-gate-window-cmds.py`, over the lead's transcript). The restates' edits came after the gates before them had ended: `verify.py` at 09:20:06 (P2's merge gate ended 09:19:50), `thread_machine_learning.py` at 09:35:44 (P3's, 09:35:29), `work_cft_fp256.py` at 10:07:25 (P1's, 10:06:56).
- **The round's entry**, `d25cacc` on `round4`, on `cedbe17`: `docs/VALIDATION.md` gains the entry headed "2026-12-02 - round 4: ...". `public/` rebuilt from it changes in `MANIFEST`, and in Method's "newest entry that records the controls" (`facts.json` and `method.html`), which reads the entry's "529 of 529" at its line 2992, where it read round 3's "512 of 512" at line 2841.
- **Before committing, the lead read the draft against this ledger and the sources, and changed three things:**
  - **The runs.** verifier-seam was READY on its first pass, and the table gives it 2 runs. Each agent's runs, listed by `round_metrics.notifications()` with their times (`<scratch>/r4-runs-list.py`), show each of the six filings by command (verifier-seam's at 07:22, and the five of the entry of 09:12:20) as a run of its own, of 1 or 2 tool uses. The entry now says what a verifier's runs are.
  - **The eleven points.** The draft said "The parcels fixed theirs" and that the lead restated "the comments and the guard". P1's three were the lead's restates, not P1's fixes, and P5's work had none; and P2's cardstress point is a quote that later timings overtake, not wording. The entry now names who fixed or restated each, and after which merge.
  - **P1's line.** The draft called 8,286 s "the golden stage's newest timing"; the dossier says "A late timing". It is the last golden-stage timing in cft-fp256's ledger at `be0653b` (line 30628; no later line gives one), but the entry now says only what the page says.
  - Also read, unchanged: at `039e3c3` cft-rebound's ledger holds no match of the new pass form, and at `6137773` five (lines 7606, 8378, 8503, 8677 and 8835), each read over the whole text, as the build reads it.
- **The full gate on `d25cacc`**, run `20261202-103443-d25cacc`, alone: passed 11, failed 0, skipped 0. facts, 3555 read again and the same, 0 different, 63 stated, 0 skipped by name; numbers, 5972 marks; privacy, 0 problems in 198 files; github, 30 pins; controls, 529 caught, 0 did not fail, 0 skipped by name, in 562 s; runner-control, CAUGHT.
- **Found in the entry after its commit, while that gate ran**, each read at its source:
  1. "The Mercenaries-Fan-Build organisation's three pins stay where they were (decision 60)." pins.json pins four of the organisation's repositories. The three that were behind their mains (mercs2-modkit, mercs2-wad-simulator and notes-on-the-released-game) stayed; mercs2-qol-mods was at its main already (the survey, entry of 2026-12-01 19:59:44). A sentence that claims more than is true.
  2. "The wide map's two labels that the later snapshot ran into a neighbour": the entry of 04:16:35 says the axis, running 29 days further than round 3's, ran them in. Wording.
  3. P3's line, "with each result of a model read from the run record that measured it where one is committed". Undertone commits run records at `8ee0978` (`docs/studies/learn-card/runs/`, `docs/studies/e3/run/` among them), and the page quotes Undertone's figures from its README, as the module's docstring says since `662b9f1`. A sentence that claims more than is true.
  4. P5's line, "names its two make targets without their costs": the targets are cft-fp256's, make verify-quick and make verify-gate (decision 62). Wording.
  5. The lead's slips leave out P3's merge gate, whose pass no entry gave until this one.

Decided:
- The five are corrected by a later entry of the site's ledger, the one that records verifier-I, since an earlier entry is corrected by a later one, never edited (CLAUDE.md trap 15). verifier-I is told of them, and reads them as the lead's own findings.
- **R4 verifier-I** is dispatched on Haiku at the stamp above, with `briefs/_verifier.md` and `briefs/verifier-I.md`, to verify `round4` from `d9eb942` to `d25cacc` and P0's SPEC as `cd34825` left it, in `<scratch>/r4-verifier-I/loganw.dev`, a git worktree of loganw.dev detached at `d25cacc`, with the lead's `.cache/` copied in. No other gate is running.

For: verifier-I, the round's record

## 2026-12-02 12:20:33 -0700 - verifier-I's first report: NOT READY on one point, which the question Logan answered settles, though the record did not show it; ProbeTab's line restated; 9c5d696; verifier-I resumed for its second pass

Measured:
- **verifier-I's test escalation** reached the lead by 10:49:44 (`<scratch>/r4-times.txt`).
- **Its first notification** reached the lead at 11:05:37 (the runtime's record, 2026-12-02T18:05:37.281Z), and was not its report: it was waiting on its own gate. The runtime's figures then: 65 tool uses, 975,946 ms.
- **verifier-I's report** reached the lead at 11:17:29 (the runtime's record, 2026-12-02T18:17:29.172Z): **NOT READY** on one point. It appended the report to its own file, under its heading of 11:15:46, since the harness refused it a scratch file. Its final message is a shorter account of that report, not its text; the file's copy is the record, as the message says. The lead's exact copy of the message is `<scratch>/r4-held/exact/af17fc7c657fc34d0-2.md`. The runtime's figures for the run: 75 tool uses, 1,687,832 ms; its "tokens", 208,800, is the context at the run's end.
- **Its own gate** on `d25cacc`, run `20261202-105023-d25cacc` in its worktree's `verify/state/`: every stage's `.ok` file, 11; controls 529 caught, 0 did not fail, 0 skipped by name, in 1099 s (its `controls.log` and `stages.jsonl`).
- **The point, checked at its source.** SPEC section 4's sentence that classes a deploy workflow `verifies` "where it holds the repository's only checks and runs them on every run (round 4's ML-AirHockey, ProbeTab and muse-softfloat-toy)" came in `cd34825` (`git blame`), which the entry of 06:13:49 says wrote section 4 "in the purpose rule's words (the option's preview)". The lead's transcript holds the question as it was sent at 06:02:21 and answered at 06:04:56 (`<scratch>/r4-question-63.py`, which prints each option's label, description and preview). The option Logan chose, "Purpose rule, go on (Recommended)", carried this preview, whole, as the tool showed it:

  > A class is the lead's reading of what a workflow
  > is for. A repository's check workflow is classed
  > `verifies`. A deploy workflow is classed
  > `verifies` too where it holds the repository's
  > only checks and runs them on every run (round 4's
  > ML-AirHockey, ProbeTab and muse-softfloat-toy);
  > otherwise it is classed `deploys`, whatever it
  > checks on the way (binary-sites's
  > `deploy-domains`, mercs2-lua-essentials's
  > release). A pass means the checks it ran passed:
  > binary-sites's `build` skips its browser check on
  > a runner with no chromium.

  So Logan saw that sentence, word for word, when he chose. Two of the report's statements do not hold: muse-softfloat-toy's workflow was not "deploys" at `3c61c2c`, whose `pins.json` has no muse-softfloat-toy (it was classed `deploys` at `0e1e98e` and `verifies` at `15f1017`); and the three classes changed at `15f1017`, before the question, which said "No class, row or page is wrong; only SPEC's sentence is", so the answer's "No class, row or page changes" runs from `6589b3b`. What holds: neither SPEC's decision 63 nor this ledger quoted the preview, so the record could not show what Logan saw.
- **ProbeTab's "its limit"** (verifier-I's item 6, and verifier-P5's side note): the README gives the statement under its own heading, "## Not affiliated with Vernier or Texas Instruments" (`README.md:85` at `90d3fe1`), and never calls it a limit. The entry of 10:09:49 left it as a characterisation. It says of the source what the source does not, and two verifiers would have sent it back, so it is restated.
- **`9c5d696`** on `round4`, on `d25cacc`:
  - `docs/SPEC.md`: decision 63 says that the option showed Logan, as its preview, the rule section 4 now gives, the sentence on the three deploy workflows word for word, and that they were classed `verifies` at `15f1017`, before the question;
  - `site/pages/thread_preservation.py`: "And the README adds", for "And its limit", and its comment says why;
  - `docs/VALIDATION.md` gains the entry that records verifier-I's first pass, its point and the answer, the ProbeTab restate, and the five corrections of the entry of 10:48:47;
  - `public/` rebuilt: the Preservation thread's one sentence, `MANIFEST`, and Method's newest control count, which now reads the new entry's "529 of 529" (verifier-I's gate) at its line 3094.
- **The full gate on `9c5d696`**, run `20261202-113723-9c5d696`, with no other gate running, but not alone: the lead read its transcript twice beside it (`tools/extract_reports.py`, and `<scratch>/r4-question-63.py`), which slowed it to 291 s for the build stage and 1353 s for the controls, where the gate on `d25cacc` took 55 s and 562 s. A slip of the lead's (CLAUDE.md trap 19); nothing was written to the site's tree while it ran. Its result: passed 11, failed 0, skipped 0. facts, 3555 read again and the same, 0 different, 63 stated, 0 skipped by name; numbers, 5972 marks; privacy, 0 problems in 198 files; github, 30 pins; controls, 529 caught, 0 did not fail, 0 skipped by name, in 1353 s; runner-control, CAUGHT.

Decided:
- verifier-I's point is answered from the record, not by a change of class: the classes stand as Logan chose them, and the record now shows the preview he chose.
- **R4 verifier-I** is resumed at the stamp above for its second pass, scoped to `git diff d25cacc 9c5d696`, with this entry's answers, and with the three checks of its brief that its first pass did not do: `python site/build.py --check` at each merge commit; the held reports' bodies, as filed, against `tools/file_report.py`'s output from the lead's exact copies; and a reading of every page the round changed (its item 7). Its worktree moves to `9c5d696`. No other gate is running.

For: verifier-I, the round's record

## 2026-12-02 12:56:39 -0700 - verifier-I's second pass: READY on 9c5d696, with one sentence restated in f1bdc3f; the full gate passes on f1bdc3f; the push goes to Logan

Measured:
- **verifier-I's second pass.** Its interim note reached the lead at 12:29:30 (the runtime's record, 2026-12-02T19:29:30.160Z), while it waited on its own builds: 26 tool uses, 490,477 ms. Its report reached the lead at 12:33:34 (the runtime's record, 2026-12-02T19:33:34.946Z): **READY** on `9c5d696`, with one sentence of that commit's entry to restate. It is filed in its own file under its heading of 12:33:14; its final message is a shorter account of it, and the file's copy is the record. The lead's exact copies are `<scratch>/r4-held/exact/af17fc7c657fc34d0-3.md` and `-4.md`. The runtime's figures for the run: 29 tool uses, 735,215 ms; its "tokens", 261,285, is the context at the run's end.
- **What it ran, by its report:** `python site/build.py --check` at each merge commit, each passing (15e342d 43 files, 131eb9f 43, 23b06cc 44, 19cd0c8 44, ce8de0e 44); `tools/file_report.py` on the lead's five exact copies, each output identical to the body filed in its verifier's file; the changed pages stripped to text and searched; and the quick commands on `9c5d696` (44 files; numbers 0 problems, 5972 marks; links 0; local-only 0; verify-facts 3555 the same, 63 stated, 0 skipped by name). Not done, by its report: a line-by-line reading of every changed page, Undertone's run records, and the map's SVG.
- **It corrected its first report:** muse-softfloat-toy was not pinned at `3c61c2c`, and it withdrew its point.
- **The sentence, checked:** `9c5d696`'s entry says each planted copy differs from its merge's second parent by its key's two plants alone. The merges' second parents for P2, P3 and P4 are their fixes, `e3b34ca`, `91a29b3` and `b002e83` (`git log --first-parent --format='%h %p'`), and their copies were made from `0e7c1bb`, `a6baf49` and `9f26336` (the entry of 07:54:56). True; it holds for P1 and P5 alone.
- **`f1bdc3f`** on `round4`, on `9c5d696`: `docs/VALIDATION.md` gains the entry that records the second pass, restates that sentence, and records the lead's slip in the gate on `9c5d696`. `public/` changes only in `MANIFEST`.
- **The full gate on `f1bdc3f`**, run `20261202-123635-f1bdc3f`, alone, with no other command of the lead's beside it: passed 11, failed 0, skipped 0. facts, 3555 read again and the same, 0 different, 63 stated, 0 skipped by name; numbers, 5972 marks; privacy, 0 problems in 198 files; github, 30 pins; controls, 529 caught, 0 did not fail, 0 skipped by name, in 833 s; runner-control, CAUGHT.

Decided:
- The round is ready to push: the full gate passes on `round4`'s tip, `f1bdc3f`, and verifier-I's second pass is READY. Main moves to `round4`'s tip and is pushed at Logan's word, which he is asked for now.

For: Logan, the round's record

## 2026-12-02 13:02:23 -0700 - Logan's word: push

Measured:
- Logan, in chat, by the stamp above, answering the lead's question "Push main to round4's tip, f1bdc3f?": "Push it".

Decided:
- main fast-forwards to `f1bdc3f` and is pushed now, main only, if GitHub's main is still `3c61c2c`. The lead watches the deploy and checks the live site byte for byte.
- Then the round's end, as round 3's was: the plant branches bundled into this ledger and deleted, the parcels' branches deleted once each is merged, and the worktrees and clones moved to the Recycle Bin, each checked first. Where this ledger is archived is asked of Logan.

For: the round's record, Logan

## 2026-12-02 13:13:52 -0700 - pushed at Logan's word: main 3c61c2c..f1bdc3f; the deploy passed on its first attempt; the live site is the build, byte for byte

Measured:
- `git ls-remote origin refs/heads/main` gave `3c61c2c` just before the push, so GitHub's main had not moved. main fast-forwarded to `round4` (`git fetch . round4:main`, which refuses anything but a fast-forward), and `git push origin main` printed "3c61c2c..f1bdc3f  main -> main", by 13:02:48 (`date`, in the same command). main alone was pushed; `git ls-remote` then gave `f1bdc3f`.
- The site's workflow, run 46958901140, on `f1bdc3f`: the gate job 20:02:55Z to 20:12:22Z, success; the deploy job 20:12:27Z to 20:12:47Z, success, on its first attempt (`gh run view`).
- The live site, by `tools/live_check.py` against https://loganw.dev at 13:13:12:
  - BUILD reads "Deployed from f1bdc3ff2566c1ac0b996c98d83ff5e1ac360496";
  - 43 of 43 other published files are byte-identical to the build;
  - /resume serves the same bytes as resume.html;
  - resume.pdf is served as application/pdf;
  - 0 problems.

Decided:
- The round's end follows: the plant branches bundled into this ledger and deleted, the parcels' branches deleted (each is merged), and the worktrees and clones moved to the Recycle Bin, each checked first. Then Logan is asked where this ledger is archived.

For: the round's record, Logan

## 2026-12-02 13:17:04 -0700 - the round's end: the plant branches bundled and deleted, the parcels' branches deleted, the worktrees and clones to the Recycle Bin

Measured:
- **Checked first.** Every worktree had a clean tree but P0's trial, `<scratch>/r4-trial`, which held its changes to `pins.json`, `site/data/relations.json`, `thread_determinism.py` and `work_cft_rebound.py`, and its own trial snapshot, all superseded by `0e1e98e` and the snapshot of 04:54. `<scratch>/r4-verifier-plan/trial`, verifier-plan's copy of its worktree and not a worktree of its own, held its trial edits to `docs/ROUND4.md` and `pins.json` and a trial snapshot. The eight verifier clones were clean, with no remote. The parcels' branches `r4-P1` to `r4-P5` are ancestors of main, and the plant branches `r4-copy-P1` to `r4-copy-P5` are not (`git merge-base --is-ancestor`).
- **The bundle.** `plant-branches-r4-2026-12-02.bundle`, in this ledger, holds the five plant branches at `6362255`, `43013ba`, `d1e8d41`, `2517839` and `430a686`. `git bundle verify` says it is okay. It is 4,072,204 bytes, SHA-256 `05fc7fd601d8d38824d391d360b2d8908430aeb34aa26623345ba407247c4516` (`sha256sum` on its standard input).
- **To the Recycle Bin, not deleted:**
  - the fifteen worktrees: the five planted copies, the five parcels', P0's trial, and verifier-I's, verifier-P0's, verifier-plan's and verifier-seam's;
  - verifier-plan's copy of its worktree;
  - the eight verifier clones: verifier-P1's and verifier-P5's, and verifier-P2's, verifier-P3's and verifier-P4's two each.
  The parcels' and the verifiers' scratch files beside them stay. Emptying the Recycle Bin is Logan's.
- **Pruned and deleted.** `git worktree prune` cleared their records. `git branch -d` deleted the five parcels' branches, all merged, and `git branch -D` the five plant branches, after the bundle was verified again in the same command.
- loganw.dev now holds main, at `f1bdc3f`, and `round4`, at the same commit, and no other worktree.
- The browser preview server the lead started at 03:13 for the map's checks is stopped.

Decided:
- Logan is asked whether this ledger is archived as `docs/round4-ledger/`, as round 2's and round 3's were, and whether the follow-up commit, which records the push and the round's end in the site's ledger, is pushed once its full gate passes. The bundle stays outside the repository either way, as round 3's did: its commits carry what the planted copies carried.

For: the round's record, Logan

## 2026-12-02 13:19:18 -0700 - Logan's word: archive this ledger as docs/round4-ledger/, and push the follow-up once its gate passes

Measured:
- Logan, through the question tool, by the stamp above:
  - "Round 4 is live and byte-identical to the build at f1bdc3f. Its ledger (the briefs, every agent's file, the verifiers' reports, the five keys and the tools) is still outside the repository. Archive it as docs/round4-ledger/, as rounds 2 and 3 were?" - "Archive it (Recommended)": "A follow-up commit copies the ledger into docs/round4-ledger/, leaving out the plant bundle as round 3 did. A site-ledger entry records today's push, the live check and the round's end. It gets its own full gate."
  - "That follow-up commit changes no page's content, only the site's ledger (and the archive, if chosen). Should it be pushed to main once its full gate passes with nothing skipped?" - "Push when it passes (Recommended)": "Fast-forward main and push it as soon as its full gate passes, then watch the deploy and check the live site byte for byte again."

Decided:
- This ledger, as it stands after this entry and without the plant bundle, is copied byte for byte into `docs/round4-ledger/` on `round4`, with a site-ledger entry recording the push of `f1bdc3f`, its live check and the round's end. The commit gets its own full gate, alone, and main is pushed when it passes with nothing skipped, then checked live. Entries after this one stay in the ledger outside the repository, as round 3's did after its archive.

For: the round's record, Logan
