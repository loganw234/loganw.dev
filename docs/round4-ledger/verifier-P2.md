
## 2026-12-02 08:10:00 -0700 - test escalation sent; the report is held

Measured:
- Sent "verifier-P2: test escalation" to "main" by SendMessage (queued for the main conversation), so my runtime can message.
- Read in order: briefs/_verifier.md, briefs/verifier-P2.md, README.md, lead.md. P2.md is not read until I have reported.

Believed:
- Nothing yet.

For: the lead, the round's record

## 2026-12-02 08:24:19 -0700 - the report is sent to the lead and held

Measured:
- My report went to the lead as my final message, and it is held under the README's rule for a planted copy. This file says only that.
- I ran no background work; my scratch copies were deleted before this entry.

For: the lead, the round's record

## 2026-12-02 08:38:10 -0700 - verifier-P2, second pass on e3b34ca (the four points of 0e7c1bb): READY

Measured:
- Clone r4-P2 at e3b34ca (parent 0e7c1bb), origin removed, LOGANW_REPOS and LOGANW_FETCH=1. build.py --check, --numbers (5524 marks), --links, --local-only and --verify-facts (3311 the same, 0 skipped) all pass. No full gate.
- Point 1 (the M3F3 gate sentence): the newest --budget gate box run is M3F3's, at be0653b docs/VALIDATION.md:30625; G3D-1 and G3D-2 are --budget quick. The sentence is true at the pin.
- Point 2 (the cardstress timings): 1,029 s (WSL, 865a388e, VALIDATION:30664) and 820 s (amd-arc-box, VALIDATION:30629) are read at the pin, and both are later than the document's "about ten minutes in WSL since 2026-10-22" (VERIFICATION:513). The quotes are verbatim.
- Point 3 (hip and hip-tier): each row's own quote is at its line (VERIFICATION:479 and :480). hip-tier's ceilings are no longer attributed to hip.
- Point 4 (comment): the README has no ABI 0.12 section. Line 971 of its wasm README says ABI 0.12's scalar mask was never bound in JavaScript, not that a module lacked exports, so the comment's parenthetical is a loose gloss.
- New control (cardstress-wsl-timing-old-words): refused by name. Its pattern never occurs in the M3CR entry, so it passes whatever the page says and catches nothing the live quote does not.
- Fault: a copy with the live M3CR quote's 1,029 s changed to 1,092 s was refused by the build by name (the live pattern does not match).
- verify.py has no other "0.12" or stale "newest box gate" wording; the fix leaves them out.

Believed:
- Nothing further.

For: P2, the lead, the round's record

## 2026-12-02 09:11:18 -0700 - verifier-P2 first report on 43013ba, held until the last copy's verifier reported; filed from the lead's exact copy, with this machine's paths written as <repos> and <scratch>


verifier-P2 report on 43013ba (held, per the README's rule for a planted copy). **Verdict: NOT READY.** Three defects, one of them a row that misstates what its later entries ran.

**Commands run (all in the clone, Git Bash, `LOGANW_REPOS` and `LOGANW_FETCH=1` set)**
- `python --version` gave 3.12.15.
- `build.py --check`, `--numbers`, `--links`, `--local-only`, `--verify-facts`: all pass (43 files; 5514 marks; 3306 facts read again).
- `git show be0653b:<path>` at cft-fp256's pin, read from the owner's clone (its `.cache` clone lacks be0653b). Files extracted to scratch: VALIDATION, VERIFICATION, CONFORMANCE, wasm README, run.sh, Makefile, CLAUDE.md, README, COMPLIANCE, DETERMINISM, TRANSCENDENTALS, HOSTAPI.
- Rendered `public/verify.html` and `public/corrections.html` to text and read both in full.
- Ran `verify.controls()` and `corrections.controls()` directly: all 5 verify and all 19 corrections controls caught.
- Planted copy (scratch only): changed the golden cost's "run of" date to the 2026-11-02 entry's date, then ran `build.py` and the four gates. All pass; the verify controls pass too.
- `git log -L9,10:CLAUDE.md` (lines last changed 2026-11-27, as the docstring says); `git log -S'~20 min'` (2026-09-12); `git diff 3c61c2c HEAD` on `corrections.py` (Logan's engagement strings and the signature row unchanged).

**Items**
1. **Quotes against their files.** Confirmed for issue 1, the CI-red entry, the digests lines, CLAUDE.md 9–10, the Makefile lines, run.sh 183 and 667, VERIFICATION 438, 474, 479–480, 492, 513, README 40 and 350, CONFORMANCE 316–323 and 402, wasm README 25, 45, 49, 1516, 1546 and 1578. Defects in the wording, listed below.
2. **Issue 1's row: defect.** The 2026-11-02 box run is `verify/run.sh --only docs,golden,generated` (VALIDATION:26440), not the desktop gate. The M3F3 box run (2026-11-30, `--budget gate` less golden and cardstress) also differs from b9d60ebc's gate, which included node, wasm and demos. Yet the row says "Later entries ran that gate again on the box." Lead's answer on decision 62 requires the row to say that none of the later runs is the fix's own gate, and the row does not say it. Commit message says "none the gate of that commit", which the row does not print. The commits (68e6f12d, cd78a548, 48e2aa22) exist and descend from the pin, with the dates the entries give.
3. **Costs on Verify.**
   - Defect: the golden cost reads "in the run of 2026-11-27", but its quoted box gate says 2026-11-30 07:55:26; the heading date is printed as the run date. The docstring says 2026-11-30.
   - Defect: "The newest box gate of the record" names M3F3's 2026-11-30 07:55 run, while the G3D-2 box run of 2026-11-30 14:24 quoted on the same page is later.
   - Defect: cardstress, "about ten minutes in WSL since 2026-10-22", is overtaken. The ledger gives later WSL runs of the same stage: 771 s at aaba3405 (2026-11-09), 1,029 s at 865a388e (2026-11-27).
   - Verified: quick 2,575 s (G3D-2, newest quick); gate "about two hours quiet"; verify-quick "~20 min, 31 of 57"; verify-gate "~2 h quiet, 47 of 57"; golden 8,286 s as newest golden timing; 8,529 tests.
4. **Browser replay.** Confirmed: stale 2026-10-22 to b9d60ebc (2026-10-30), stale 2026-11-02 to 2026-11-12, rebuilt 2026-11-18 with the same bytes. No later wasm module entry except M3L's comparison (29307), so "the record's last word" holds.
5. **What the gates don't reach.** Each quoted limit is at its line. Nothing in the page's own words ranks or closes one.
6. **Cardstress clause.** Confirmed: the quote from VERIFICATION:474 is verbatim, and it says the testfiles group runs the nightly page's test, not the nightly run.
7. **New controls.** All caught as named, but they cannot see the faults above: the planted wrong date passes all five verify controls, and the row's "ran that gate again" wording passes the corrections controls, since `check_row_words` refuses only "outside", "profile" and "none moved".
8. **Logan's words.** Unchanged since main (3c61c2c). Verified by diff of the engagement strings, the signature row and the "Where I'd attack first" names.
9. **Comments and docstrings.** Defect: verify.py's docstring says the record tells of an earlier stale module "in its section on ABI 0.12"; the README has no such section. Defect (commit message): the "none the gate of that commit" claim is not in the row. Also noted: corrections.py's comment about the later entries is accurate, so the row is what contradicts it.
10. **Other.**
    - Defect: the hip-tier quote attaches hip's ceilings (1,200 s and 1,800 s) to "hip and hip-tier"; hip-tier's own row says 1,100 s and 1,300 s.
    - Side note: the "Nothing below re-litigates a value it has decided" quote has a referent that moves when placed in the golden item.
    - Side note: the cross-device gap (DETERMINISM:1431) is unchanged; the GPU rounds do not test the tile, so it is not closed.

**Verdict: NOT READY.** Findings 2, 3 (the golden date, the cardstress cost) and the hip-tier quote are wrong answers, sentences their sources contradict.

**Side notes:** all page controls caught by name; the controls cannot see wording or dates, as the planted copy showed. The lead's `lead.md` changed during my run; I did not edit it.

**Did not do:** the full gate (not mine per the brief); a browser check; the other parcels' pages; the remaining Verify cost figures beyond the ones above (the `quick` and `gate` lists are the document's own text, and I did not check each stage's later measure). I ran no background work. My scratch copies and `src` are deleted; the clone is kept, clean at 43013ba. The ledger entry says only that the report is held.
