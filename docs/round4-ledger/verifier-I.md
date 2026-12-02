
## 2026-12-02 10:50:10 -0700 - verifier-I: started; test escalation sent to the lead; the gate on d25cacc starting

Measured: the worktree at d25cacc on branch-detached HEAD; the lead's message "verifier-I: test escalation" sent to main by SendMessage (it could message).
Believed: nothing yet.
For: the lead and anyone reading the round's record.

## 2026-12-02 11:15:46 -0700 - verifier-I: report (NOT READY on one point: SPEC section 4 carries a class rule Logan did not give)

Recorded by verifier-I, who ran every command below in its own worktree at d25cacc and changed no tracked file.

**Item 1, each merge made again.** `git merge-tree --write-tree` of each merge's parents, compared with `git diff --name-only` against the merge's tree:
- 15e342d (P5): its tree is identical to 07c74bb's, public/ included. Confirmed.
- 131eb9f, 23b06cc, 19cd0c8, ce8de0e: the recomputed tree differs from the commit only under public/ (the rebuild, trap 7). Outside public/, nothing differs from either side's change. Confirmed.
- `python site/build.py --check` at each merge commit: not run by me; I ran the full gate on the tip only. The lead's gate records for 15e342d, 131eb9f, 23b06cc, 19cd0c8 and ce8de0e each passed. Not determined by me.

**Item 2, each merge took the parcel's own commits.** SHA-256 of keys/key-P1..P5.json equal the hashes in the entry of 09:08:53, all five. Each copy's parent, author and dates equal its parcel's commit (61cde22, 0e7c1bb, a6baf49, 9f26336, 07c74bb). Each copy's commit message differs from its parcel's only by one trailing blank line. Each copy's site/ diff against its parcel's base is its key's plants and nothing else (P1 vs 61cde22; P2 vs 0e7c1bb; P3 vs a6baf49; P4 vs 9f26336; P5 vs 07c74bb). public/ differences are the rebuild (fact numbers shift after P1's row removal). The plant texts are absent at the tip: 10 phrases, 0 hits. One phrase, "Later entries ran other gates", hits once, in the parcel's own pre-fix text, not a plant. Confirmed.

**Item 3, restates.**
- 7918c68: README line 971 at be0653b reads "ABI 0.12's scalar mask was never bound either", as the comment now quotes. Confirmed; comment only.
- 662b9f1: ML-AirHockey's 210 weights and 16 hidden units at docs/PHASE0.md:13; the 4:25 browser time in its README. The door comment states the limit; DOOR's text equals decision 58 (full stop in Propose). Confirmed; no Logan word changed.
- cedbe17, nightly_pairing: run in a copy with python -I. The pin's file is accepted (night 32, 2026-11-30). Refused by name: totals a list; newest a string; a number among nights; nights a string; nights empty; nights a dict; newest a list; a null night; the last night's n differing; totals.cases off by one; non-JSON. Not held, as its docstring says: totals.legs as a string and totals.disagreements as a wrong value are accepted, and the dossier prints legs and disagreements from that file. Whether N() then prints an unrefused figure: not determined. Confirmed for the refusals.

**Item 4, SPEC since 0e1e98e.**
- Decisions 57 to 62 against the twelve answers (entry of 19:59:44): the wording matches. Decision 59's "What the site does" note is the lead's, beside his quoted words. Confirmed.
- Decision 63 against the entries of 06:02:00 and 06:13:49: the recorded option words match. Confirmed for the decision itself.
- **Defect, SPEC section 4's workflow class rule.** It now reads: "A deploy workflow is classed `verifies` too where it holds the repository's only checks and runs them on every run (round 4's ML-AirHockey, ProbeTab and muse-softfloat-toy)". Logan's answer, as decision 63 records it, said only: "SPEC classes by a workflow's purpose, as rounds 1 to 3 did". The carve-out is the lead's, from P0's commit 15f1017, and it moved three classes in pins.json from deploys to verifies: ProbeTab's Pages, ML-AirHockey's pages, and muse-softfloat-toy's "Deploy live emulator to GitHub Pages" (at 3c61c2c it was deploys). Decision 63 reads "No class, row or page changes", yet muse-softfloat-toy's class and row changed this round. The carve-out was not put to Logan. Lead: put it to Logan, or restate it as the lead's reading.
- Workflow classes: by names, each deploys-class workflow is a deploy workflow and each verifies-class one a check workflow. I read the three carve-out workflows at their pins: ML-AirHockey pages.yml at 0f78163, ProbeTab pages.yml and muse-softfloat-toy pages.yml (from .cache/repos). Each runs checks before it deploys. I did not read the other workflows' files. Partly confirmed.
- Stated limits: cft-rebound's ci is absent at 6137773 (cat-file -e fails), and the file's history starts on 2026-12-01 (git log --all). Confirmed. The snapshot's runs cover only verifies-classed workflows, and every class name is in the snapshot's workflow list (a script over all 30 repos: 0 problems). Confirmed.
- briefs/_common.md names decisions 1 to 63 (line 42). Confirmed. The briefs cite decisions 1, 36, 54, 57 to 59, 62 and 63; I did not check each citation's words against SPEC. Not determined.

**Item 5, the records.**
- Pins: the five moved and the seven new, as the entry lists; snapshot sources/github-2026-12-02-0454.json. Confirmed against main's pins.json. Mercenaries-Fan-Build's pins unchanged.
- Cost table: tools/round_metrics.py, the venv's Python, on the lead's transcript, window 2026-12-02T02:41:32Z to 17:10:00Z. Every row, the all row, and the 38.4 / 21.2 / 40.4 % shares equal the entry's table. Confirmed.
- Gate figures: the lead's runs 20261202-101043-cedbe17 and 20261202-103443-d25cacc (529 caught, 11 passed) and my own run agree. Confirmed.
- The eleven points, the 10 of 10, and the plant kinds: 5 sentences that claim more, 3 overtaken quotes, 2 captions, matching the five keys. Confirmed.
- Entry sentences checked against lead.md: P2, P3 and P4 fixed theirs with READY second passes; none in P5's; the door's full stop; verifier-seam READY on its first pass; verifier-P0's three passes. Confirmed.
- The lead's five points (entry of 10:48:47): (1) the organisation's three pins: correct; the sentence should say three of its four pins. (2) the wide map's labels: wording; the correction as described is right; I did not re-read the map. (3) P3's run-record line: correct as described, but I did not check Undertone's runs at 8ee0978. (4) P5's make targets are cft-fp256's: correct. (5) P3's merge gate, unrecorded until now: correct. Not determined for (2) and (3) beyond the lead's own reading.
- Held reports: not read by me; my item was the entry and lead.md. Not determined.
- Ledger check: no absolute path, no email other than the contact (and the rule text in the README and in _common.md), no secret pattern. Private repository names were not checked against any list. Partly confirmed.

**Item 6, findings the lead did not send back.** I agree with the items it left, with one exception: "ProbeTab's non-affiliation is called 'its limit', a characterisation" is a wording point I would have sent back to P5.

**Item 7, the site at the tip.** Checked: muse-softfloat-toy's row and the Determinism thread carry the 23-cartridge RP2350 proof, and no RP2040 "proven today" line remains in published text. cft-fp256's "Last verified" 2026-11-30 agrees with its newest Verified row (G3D-2, 2026-11-30). Its nightly sentence reads "23 timed out", with no "all in a single night". cft-rebound's "Last verified" 2026-11-21 agrees with its RESULT line at 6137773 (the two single-line matches confirmed; the build's whole-text matches not re-read). Pronoun grep: no violation found. Not done: a page-by-page reading of the four threads, Method, About and the front page.

**Item 8, the gate.** Run by me alone on d25cacc, from clean, after the lead's gate had ended: run 20261202-105023-d25cacc, in my worktree's verify/state. VERDICT: PASS, nothing skipped. Passed 11, failed 0, skipped 0. Controls: 529 caught, 0 did not fail, in 1099 s. Runner-control CAUGHT. Matches the lead's run.

**Item 9, what the lead did not think to ask.** The three reclassed workflows under item 4 are the main point. Decision 63 also says "No class ... changes" in the same breath.

**Overall: NOT READY**, on one point: SPEC section 4's class carve-out and the three reclasses are a rule Logan did not give (item 4, the defect). Everything else checked is confirmed, or marked not determined. This is a restate or a question for Logan, not a regression in a page.

**Side notes.** The planted copies' messages differ from their parcels' by a trailing blank line. The copies' public/ differs as the rebuild does. The guard accepts a malformed legs or disagreements figure, as its docstring states.

**Not done.** Per-merge `--check` builds (I relied on the lead's records). A full read of the site's pages. Each brief's decision citation, word by word. The held reports' bodies. The Undertone run records. The map's SVG. The private repository names. Background work: the gate and the monitors have ended; none of mine is running. My scratch test files remain in my scratch folder, and the worktree stays for the lead.


## 2026-12-02 12:33:14 -0700 - verifier-I, second pass on 9c5d696 (scoped to d25cacc..9c5d696, and the three checks the first pass did not do): READY, with one sentence of the new entry to restate at the merge

Recorded by verifier-I. Scope: `git diff d25cacc 9c5d696`, the three checks of its brief that the first pass did not do, and the quick commands on 9c5d696. Changed no tracked file. Worktree back at 9c5d696, clean.

**Correction to my first report.** I wrote that muse-softfloat-toy was "deploys" at `3c61c2c`. It was not: `3c61c2c`'s pins.json has no muse-softfloat-toy, and the repository was added this round (at `0e1e98e`, classed deploys; reclassed verifies at `15f1017`). I withdraw the point that the decision-63 record contradicted Logan's answer. The lead's preview quote holds; see item 1.

**1. The diff, `d25cacc..9c5d696`.**
- *SPEC decision 63 note.* Commands: `git diff d25cacc 9c5d696 -- docs/SPEC.md`; `python -I r4-question-63.py <lead transcript>` with the venv's Python. The transcript's option "Purpose rule, go on (Recommended)" carries the preview "A class is the lead's reading ... A deploy workflow is classed `verifies` too where it holds the repository's only checks and runs them on every run (round 4's ML-AirHockey, ProbeTab and muse-softfloat-toy); otherwise it is classed `deploys` ..." The sentence in SPEC section 4 matches it word for word, and SPEC adds only the red-run sentence and the examples' details, as the note says. The answer at 06:04:56 is the one recorded. The note's claim that the three were classed `verifies` at `15f1017`, before the question, holds (`git log` order, and the entry of 05:00:58). Confirmed.
- *ProbeTab sentence.* `thread_preservation.py` now says "And the README adds". The README at 90d3fe1 gives the statement under "## Not affiliated with Vernier or Texas Instruments" (README.md, line 85 region), and calls nothing a limit. The published page (`thread-preservation.html`) carries the sentence in that form. Confirmed.
- *The new VALIDATION entry, sentence by sentence.* Each sentence checked against my report, lead.md and the sources. Confirmed except one sentence:
  - **Defect (a sentence claiming more than its source).** The entry says: "each merge's second parent, the parcel's own commit. Each planted copy differs from it by its key's two plants alone." That holds for P1 (second parent 61cde22, copy base 61cde22) and P5 (07c74bb). It fails for P2, P3 and P4. Their merges' second parents are the fixed commits e3b34ca, 91a29b3 and b002e83, and each copy's base is the commit it was made from: 0e7c1bb, a6baf49 and 9f26336. The copies differ from the fixed commits by far more than the plants (17, 19 and 11 files). My first report's item 2 compared against the bases, and says so. Restate at the merge: "the commit each planted copy was made from".
  - The lead's five corrections: confirmed, as my first report said (the second and third without a reading of their sources, as the entry says).
  - "--control caught 529 of 529" is at line 3094 of the new file, which is the Method change's new target.
- *public/.* `MANIFEST` source hashes change for VALIDATION.md, thread_preservation.py, and the rebuilt outputs; `method.html` changes its control-count link and text (VALIDATION.md line 2992 to 3094, the new entry's line); `facts.json` changes the same two fields; `thread-preservation.html` changes the one ProbeTab sentence. Nothing else in public/ changes. Confirmed by `git diff` on each file, and by the quick check below.

**2. The three checks the first pass did not do.**
- *`python site/build.py --check` at each merge.* Run in my worktree, by `git checkout --detach <merge>`, then back to 9c5d696. Results: 15e342d, "43 published files are exactly what the pins render"; 131eb9f, 43; 23b06cc, 44; 19cd0c8, 44; ce8de0e, 44. Every one passes. Confirmed.
- *Held reports as filed.* For each of verifier-P1 to verifier-P5, `python -I tools/file_report.py <the lead's exact copy>` with LOGANW_REPOS and LOGANW_SCRATCH set; each output compared, line by line, with the body filed under its heading (P1 at line 15, 09:11:31; P2 at 38, 09:11:18; P3 at 63, 09:11:22; P4 at 20, 09:11:25; P5 at 16, 09:11:11). The copies: P1 ad155ae2f1f5affbe-1, P2 a3c8edd604c3a057b-1, P3 ab26c23785c122b0c-1, P4 a7e344a0bd59b5432-1, P5 affc20d6e541fa0f2-1. All five bodies are identical: 44, 36, 81, 63 and 82 lines. Confirmed. Their output holds no absolute path.
- *The reading of the changed pages.* I stripped the changed HTML pages to text at 9c5d696 and grepped them. Checked: the thread counts (no "three/four threads" statement on the front page, About, Method, Propose or the map; none contradicts another); "Cheapest first" and "eight verified" are gone from the published text; "Last verified" for cft-fp256 (2026-11-30), cft-rebound (2026-11-21) and Map & Ledger agree with the dossiers and the pins; cft-fp256's golden cost is one timing, 8,286 s, which Verify and the dossier both read from the 2026-11-27 entry's lines (30569 to 30628); the Machine learning door on Propose carries Logan's words with the full stop. Not done: a line-by-line reading of every changed page, and Record's 150 kB of text.

**3. Quick commands on 9c5d696.** `python site/build.py --check`: 44 published files exact. `--numbers`: 0 problems, 5972 marks. `--links`: 0 problems in 44 files. `--local-only`: 0 problems in 44 files. `--verify-facts`: 3555 read again and the same, 0 different, 63 stated, 0 skipped by name. The full gate was not needed for my list, so I did not run it. The lead's gate on 9c5d696 (`20261202-113723-9c5d696`) is in lead.md.

**Verdict: READY**, with one sentence of the new entry to restate at the merge: "each merge's second parent ... differs from it by its key's two plants alone" should name the commit each planted copy was made from. A sentence that claims more than its source is restated at the merge, per the brief.

**Background work.** None of mine is running; the build-check task and monitors have ended. The worktree is at 9c5d696, clean.

**Not done.** A line-by-line reading of every changed page, Record included; the entries' citations in the held reports beyond their bodies; the Undertone run records; the map's SVG.
