# verifier-P5 - round 4


## 2026-12-02 07:56:14 -0700 - test escalation sent to the lead; clone checked

Measured: sent "verifier-P5: test escalation" to main by SendMessage (the runtime accepted it: queued). Clone at <scratch>/r4-verifier-P5/loganw.dev is branch r4-copy-P5 at 430a686, clean, no remote, .cache/repos present.
Believed: nothing yet.
For: verifier-P5, the lead

## 2026-12-02 08:04:59 -0700 - report sent to the lead as my final message; held

Measured: the report for verifier-P5 is sent to the lead as my final message, and is held under the README's rule for a planted copy. No other entry in this file.
Believed: nothing.
For: the lead

## 2026-12-02 09:11:11 -0700 - verifier-P5 report on 430a686, held until the last copy's verifier reported; filed from the lead's exact copy, with this machine's paths written as <repos> and <scratch>


**verifier-P5 report, on 430a686 (branch r4-copy-P5, clone at `<scratch>/r4-verifier-P5/loganw.dev`). Held under the README's rule for a planted copy.**

**Verdict: NOT READY.** Two defects on the pages, and one false statement in the commit message.

## Setup and quick commands (run by me, LOGANW_REPOS set to the repos folder, LOGANW_FETCH=1)

- `git rev-parse HEAD` gives 430a686. The tree was clean. No remote. `.cache/repos` present.
- `python --version` gives 3.12.15.
- `python site/build.py --check`: 43 published files are exactly what the pins render.
- `--numbers`: 0 problems, 5482 marks tied to their own facts.
- `--links`: 0 problems. `--local-only`: 0 problems.
- `--docs`: 0 problems in 10 documents.
- `--verify-facts` (background, completed, exit 0): 3290 read again and the same, 0 different, 60 stated, 0 skipped by name.
- I did not run the full gate, as the lead instructed.

## Item 1: every new sentence against its source at the pin

- **Determinism, cft-fp256 cost removal.** Pass. `make verify-quick` and `make verify-gate` exist at be0653b (`git -C <repos>/cft-fp256 show be0653b:Makefile`). No cost text remains on the page.
- **Determinism, muse-softfloat-toy.** The quotes "muse-softfloat-toy is ... for a round-touch board", "every state re-derivable bit-for-bit on a desktop" and "Built on muse-softfloat ... simulation engine for every cartridge" match b74a0aa README.md lines 3–9.
- **Determinism, the board proof: DEFECT.** The page says "Its board proof stands as its README gives it: 'proven today on RP2040'". The README at b74a0aa says that, but the toy's own later record says otherwise. `docs/RECORD.md` at b74a0aa, the section "Hardware day: the toy is a product on its own glass (2026-11-06)", says "the 23-cartridge proof reproduced host == RP2350 at every reported step". Its last commit to RECORD is d307057, dated 2026-11-07, and no later RP2040 statement follows. The sentence says the board proof stands at RP2040, which the repository's later words overtake. The page's sentence is the wrong answer.
- **Determinism, cft-debris.** Pass. The quotes match README.md at 969b8f4: "The aim is a simulation...", "Round DEBRIS-I wrote M1's force model as a cft program...", the DEBRIS-A row ending "Received from cft-rebound's lead.", and the DEBRIS-M row ("run for 60 hours, from 2026-11-28 01:00:00 TDB, and checked by verifier-M twice with no wrong answer" and "Its pacing fails by its letter"). DEBRIS-M is the newest round in the README table and in `studies/` (studies/debris-m exists, no later round). The DEBRIS-M report (`studies/DEBRIS-M-report.md`) agrees with the pacing finding.
- **Determinism, HonestHarness study.** Pass. At e20f7ee, `Rounds/Muse-Softfloat-Study/REPORT.md` line 34 says "The methods ran mostly as written". Lines 35–38 say "Of 171 obligations in the kit's 15 method texts:" and "for 49 the record cannot show either way." The counts add up (75+35+6+6+49=171), and the report's Q1 text supports the page's paraphrase. No later correction to these counts is in the study folder.
- **Film, edsdk-bridge.** Pass. README.md at e530c71 line 3 gives the description. Line 75 gives the matrix row for Canon EOS R10: Windows "Verified (probe, capture, Live View MJPEG, focus stack, reconnect, AF pulse)", Linux "Pending hardware run". The page reproduces these and adds nothing about other platforms. The comment that "neither README says one came from the other" holds: edsdk-bridge's README never mentions CanonBracketTool. `born 2026-12-01` matches the first commit c3058fb.
- **Preservation, ProbeTab: DEFECT.** The page says "It has brought the LabPro back into everyday use; its README says: 'ProbeTab aims to bring Vernier's LabPro sensor interface back into everyday use.'" The README at 90d3fe1 says "aims". Its status line (2026-12-01) says "Phase 0, the first contact with a LabPro, is under way", and the lead's trial measured the bench runs as Phase 0 only. The page's own first clause claims the achievement as done, which the source contradicts.
- **Preservation, ProbeTab status and non-affiliation.** The quotes match README.md at 90d3fe1: "Status, 2026-12-01: Phase 0, the first contact with a LabPro, is under way." (line 8) and "ProbeTab is an independent project. It is not affiliated with, or endorsed by, Vernier or Texas Instruments." (line 87). The README has no "dead" or "retired" wording, so the code comment "Its README says nothing of a dead or retired thing" holds.

## Item 2: each project's newest state

- **muse-softfloat-toy: defect** (see item 1). Newest record is RECORD 2026-11-06, last changed 2026-11-07. The README's RP2040 claim is older.
- **cft-debris:** newest is DEBRIS-M (969b8f4, 2026-11-30). No later round, and the quoted lines are current.
- **edsdk-bridge:** matrix is at e530c71, the newest commit. VALIDATION.md's Linux and macOS entries remain UNVERIFIED, consistent with "Pending hardware run".
- **ProbeTab:** README status is the newest (2026-12-01 at 90d3fe1). `docs/phase0.md` says the same.
- **HonestHarness:** the study report is at draft 7 and was last changed 2026-11-08 (40d4f47 and 177e5e9). Nothing later overtakes the quoted counts.

## Item 3: HonestHarness study sentence

Pass (see item 1). The page's splice ("Of the obligations that answer counts, ... the report says ...") paraphrases the report's bullets but keeps their words and counts.

## Item 4: Determinism, decision 62

Pass. `grep` for "min", "h quiet", "~" and "minutes/hours" on `thread-determinism.html` finds no cost. The two budget quotes are gone from `site/pages/thread_determinism.py`. The commands remain.

## Item 5: Preservation credits and Wally

- **Credits.** `REPOS` in `site/pages/thread_preservation.py` is unchanged from the parent (`git show 430a686^`). The closing sentence "no other repository is covered, ProbeTab among them" is accurate, because ProbeTab is not in REPOS.
- **ProbeTab in the closing sentence.** Pass as a statement.
- **Wally (trap 16).** "@Wally is my discord username" is on the Preservation page only. Pass.

## Item 6: Film hardware matrix

Pass (see item 1). The page does not say anything beyond the matrix for any platform.

## Item 7: commit message and comments

- **Commit message of 430a686: DEFECT (false statement).** It says the Determinism thread uses "the toy with its own record's 2026-11-06 hardware entry instead of its README's older 'proven on RP2040' and cartridge count." The code quotes the README's "proven today on RP2040" (see item 1), so the message describes a change that was not made.
- **Comments.** The comment above the toy paragraph says the README "says where the board proof stands", which matches the code but not the record. The cft-debris comment ("the lead's 'eight verified rounds' was wrong at the pin") is accurate: the README gives no count of verified rounds.

## Item 8: other things

- The lead's suspicion of decision 62, the HonestHarness counts and the edsdk matrix all held.
- I did not check `site/data/relations.json`'s edge texts for the toy, which the map draws from the toy's README too ("Built on muse-softfloat"). Those are not in P5's diff, so I did not examine them.

## Side notes (not defects)

- The Preservation sentence labels a non-affiliation disclaimer as "its limit". That is a characterisation, not a claim the source contradicts.
- `site/pages/thread_determinism.py` still says "on main, checked by make verify-quick and make verify-gate", which is accurate.

## What I did not do

- I did not run the full gate, and no other gate was running in my check.
- I did not read P5.md, the parcel's ledger file, or any other parcel's or verifier's file.
- I did not read the other repositories' working trees. Every read was `git show` or `git log` at a pin.
- I did not check the map's edges or the SPEC decision 59 note.
- I did not browse the pages; I read `public/` as text.
- I did not look for the lead's planted faults beyond the items above, and I did not describe the key.

## Background and cleanup

- The one background job (`--verify-facts`) finished before this report. No background work of mine is running.
- I removed my own scratch text files. The clone at 430a686 is clean.
- The ledger file `verifier-P5.md` says only that the report was sent and is held.
