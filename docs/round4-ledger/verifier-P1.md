# verifier-P1 (cft-fp256 dossier, P1)

## 2026-12-02 08:52:35 -0700 - verifier-P1 starts; test escalation sent

Measured: sent "verifier-P1: test escalation" to the lead by SendMessage; the runtime can message.
Believed: nothing yet.
For: the lead.

## 2026-12-02 09:04:48 -0700 - verifier-P1 sent its report to the lead; the report is held

Measured: the report went to the lead as my final message, after the checks in it; this file holds no copy of it, by the held-report rule. My scratch probes were deleted.
Believed: nothing further from me is needed until the lead resumes me.
For: the lead.

## 2026-12-02 09:11:31 -0700 - verifier-P1 report on 6362255, held until the last copy's verifier reported; filed from the lead's exact copy, with this machine's paths written as <repos> and <scratch>


verifier-P1 report on cft-fp256's dossier (P1, commit 6362255). Verdict: **NOT READY**. The quoted spans all match their sources at be0653b, but one sentence on the page is false, the newest verification is missing from the list, and the new guard crashes instead of refusing in one case.

## Commands run

- In the clone: `python site/build.py --check`, `--numbers`, `--links`, `--local-only`, `--verify-facts` (all exit 0; `--verify-facts`: 3277 read again, 0 different, 60 stated). I did not run the full gate.
- Source reads at be0653b: `git show` of README.md, CONFORMANCE.md, CLAUDE.md, docs/COMPATIBILITY.md, verify/run.sh, vectors/SHA256SUMS, site/nightly.json, docs/VALIDATION.md; `git grep` and `git cat-file` for cited files and commits.
- Python probes of `nightly_pairing()` and a direct run of `controls()` (scripts deleted afterward).

## Items

1. **Quotes.** Every quoted span in the rendered page was found at its source, and the README/CONFORMANCE/CLAUDE/run.sh/ledger quotes are verbatim at the pin. Verdict: confirmed, with the defect in item 3 (words between quotes). Side note: "Anything less than a perfect score is a disproof" is P1's own rule, not stated in README.md.
2. **Verified.** Rows are generated from the headings, so each row says its heading whole; I read the 13 cited headings at their lines. The list reaches 2026-11-27 (G3D-1 merge). "Last verified" prints 2026-11-30. The newest verifying entry at the pin, the 2026-11-30 G3D-2 merge (VALIDATION line 30852, "verifier VG3D-2's four rounds"), is not in the list, and the comment's rules do not exclude it. The commit message says "six rows (... G3D-2's merges)" and that the list "reaches the date Last verified prints"; the code adds five rows and does not. Verdict: **defect**, omission plus a false commit message. The M3 omission holds: no M3 "closed" heading exists at the pin.
3. **Nightly sweep.** Checked against `git show be0653b:site/nightly.json`: 32 nights; first 2026-10-19; newest night 32 starting 2026-11-30; slices 43,274; cases 99,753,655,317,762; disagreements 0; legs 52,374; pass 52,210; fail 0; timeout 23; skipped 141. Every figure matches. The rules.night and rules.classes quotes are verbatim. **Defect:** "23 timed out, all in a single night" is false. Timeouts are on night 24 (2026-11-18, 1) and night 31 (2026-11-27, 22).
4. **Contract dates.** Each date sits beside what it dates: profile 3.1 (2026-10-13), profile 3 (2026-10-05), profile 2 and 1 dates, the 2026-10-30 entry (26149). Confirmed.
5. **Test it.** run.sh line 667 is `PY -m pytest "$ROOT/python/tests" -q -rs --color=no`, with no `-n`; the Makefile's `golden` target does use workers. The 8,286 s timing, machine (amd-arc-box) and window (2026-11-30 07:55:26 to 10:54:44) match the entry at line 30628. The entry's heading is dated 2026-11-27 but records a 2026-11-30 run. The page's citation is accurate. Other box golden timings exist (8,786 s at line 29987; a failing 6,287 s run at 29143). Confirmed.
6. **Kept failures and Prove it wrong.** The cocotb quote matches CLAUDE.md:116-118. Commits f192bf0, ca43695 and 48e2aa22 exist, and the first is an ancestor of the pin. The 2026-10-30 entry's quotes ("The 8 that change...", "The MPFR oracle never asked.", the "from a clean-room audit..." sentence) match, and the 2026-11-02 quotes ("OPS found a second wrong-pool defect, in main,", "A hard case nobody has written down...") match the headings and bullets. Confirmed. The paraphrase of commit f192bf0 is a stated limit.
7. **Guard and controls.** `controls()` run directly: all 11 report True. `nightly_pairing()` probes:
   - **Defect:** `totals` or `newest` as a non-object (a list or string) raises AttributeError, which the except clause does not catch. The docstring says such a file is "refused by name".
   - **Gap (guard scope):** changed `totals.legs.total`, `totals.slices` or `totals.disagreements` are accepted. The docstring does not claim them. The page prints these figures, so the guard does not catch a bad one. Lead's call whether this is a recorded limit.
8. **Comments and commit message.**
   - **Stale comment:** work_cft_fp256.py lines 311-313 say the oracle-pools limit "is quoted in 'Prove it wrong'". P1 removed that quote.
   - **Wrong citation:** the D2 comment cites docs/ROADMAP.md:6446, which is "9. Live caps". The 3.1 step is at docs/ROADMAP.md:6550.
   - **Commit message:** "six rows" is false (see item 2).
   - Verified: the "169 dated headings after 2026-10-06" and "156 other entries" counts.
9. **Anything else.** I did not check the Connections block, the Provenance list beyond existence of its files, or the shared Prove-it-wrong opening (the lead's). I did not check the "61 hours" and similar figures in the 2026-10-19 heading against their entries.

## Summary

- Defects: item 3 (the "all in a single night" sentence), item 2 (omitted G3D-2 row and the commit message that claims it), item 7 (AttributeError instead of a named refusal), item 8 (stale comment and wrong ROADMAP line).
- Known-limit candidate: item 7 (guard does not check legs, slices or disagreements).

## Side notes

- Write-up of item 2: the list's selection rule is stated in a comment; the G3D-2 omission is not covered by any stated rule.
- My ledger entry says only that the report was sent and is held. No copy of the report is in the ledger.

## Not done

- Did not run the full gate.
- Did not check the Connections block or the shared opening text.
- Did not read P1.md, other parcels' files, or any other repository's working tree; no other branch or worktree of loganw.dev was touched.
- Background work: none of mine was running when I finished; the one background build check completed before I wrote this report.
- Scratch probes and copies are deleted; the clone at `<scratch>/r4-verifier-P1/loganw.dev` is left in place, as the lead made it.
