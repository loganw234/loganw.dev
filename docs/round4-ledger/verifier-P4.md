
## 2026-12-02 08:37:55 -0700 - test escalation sent; verifying 2517839

Measured: sent "verifier-P4: test escalation" to main; clone at 2517839 (git log -1), tree clean, .cache/ present, python 3.12.15.
Believed: nothing yet.
For: the lead, verifier-P4 (held report)

## 2026-12-02 08:44:45 -0700 - verifier-P4: the report is sent to the lead and held

Measured: the dossier at 2517839 read against cft-rebound at 6137773 (read at commit from the owner clone); the report went to the lead as my final message. Under the README, this file says only that the report is held.
Believed: nothing further.
For: the lead (the held report, planted-copy rule)

## 2026-12-02 09:09:00 -0700 - verifier-P4, second pass on r4-P4 at b002e83 (scoped to git diff 9f26336 b002e83): READY for the fix; the faults are recorded below

Measured: clone verifier-P4/loganw.dev-r4-P4 at b002e83 (parent 9f26336). Quick checks pass (check 43 files; numbers 5499 marks; links 0; local-only 0; verify-facts 3289, 0 skipped). 68551e2, ac2a152 and 06c4384 are ancestors of the pin 6137773 (git merge-base in the owner clone). Six fault copies, each one change: f1 ac2a152 renamed to unknown ac2a153, REFUSED by name; f2 heading pattern given the old range, REFUSED; f3 06c4384 replaced by a commit of cft-rebound not in the pin history, REFUSED; f4 06c4384 replaced by 68551e2 (a commit dropped from the list), DRIFT of public (only the committed text catches it); f5 quoted entry sentence changed ("three" to "two"), REFUSED; f6 the first look label of ac2a152 changed, DRIFT in facts.json and MANIFEST only. The three commit labels are not printed in the page.
Believed: the fault copies left no trace in the clone (git status clean). No background work of mine is running.
For: the lead, verifier-P4

## 2026-12-02 09:11:25 -0700 - verifier-P4 first report on 2517839, held until the last copy's verifier reported; filed from the lead's exact copy, with this machine's paths written as <repos> and <scratch>


## verifier-P4 report (held)

**Subject:** P4's commit `2517839` on the planted copy (`<scratch>\r4-verifier-P4\loganw.dev`), against cft-rebound at pin `6137773`, read at commit from `<repos>\cft-rebound`. Only `site/pages/work_cft_rebound.py` and the regenerated `public/` were in scope.

**Setup and quick commands (run on the clone, with `LOGANW_REPOS` and `LOGANW_FETCH=1`):**
- `python --version`: 3.12.15.
- `python site/build.py --check`: 43 published files are exactly what the pins render.
- `python site/build.py --numbers`: 0 problems, 5487 marks.
- `python site/build.py --links`: 0 problems in 43 files.
- `python site/build.py --local-only`: 0 problems.
- `python site/build.py --verify-facts`: 3285 read again and the same, 60 stated, 0 skipped.
- I did not run the full gate, as the brief says.

**1. Every quote, the words around it, and what introduces it: defect.**
- Commands: a script checked every “…” fragment in `public/work-cft-rebound.txt` for presence in the pin's README, CLAUDE.md and docs/VALIDATION.md, after normalising whitespace and markup. All quoted fragments are present in their sources. I then read each quote's surrounding lines at the pin.
- Defect A, the verified-entry framing: the page says “What the newest of these establishes, in its own words:” and quotes “New library code on the desktop… so the desktop checks hold the build and its identity.” That bullet is at VALIDATION line 8963, under `### What this does not establish` (line 8961), in entry 59. The source lists it as a limit, not as something established. The page's words say the opposite of the heading they quote from. The commit message describes the same source correctly as “what the desktop checks do not establish.”
- Defect B, a mislabelled source: the page says “On a GPU, its ledger says:” and quotes `HIP=1 builds libcft with cft-fp256's GPU backend, the hip:N device`. That sentence is in README line 829, not in the ledger (docs/VALIDATION.md). The label names the wrong source.
- Other quotes checked and confirmed: the README's refusal table and scope heading, the README's GPU check paragraph (lines 849–855), the checkpoint defects (lines 405–433), entry 52's paragraph (lines 6665–6668), and CLAUDE.md's paragraph under the table (lines 35–40).

**2. Verified, entries 58 and 59: defect (same as item 1A), with a side note.**
- Entry 59's date is shown in the entry at line 114: “beginning RESULT, all PASS, from 06:10:33 to 09:11:40 on 2026-11-21.” The page's “Last verified: 2026-11-21” is grounded in it.
- Side note: entry 58's heading is dated “2026-11-18 to 2026-11-20,” and the page prints only “2026-11-20.” `ledger_date` takes one date from a range. This is not a wrong figure, but a range is shown as a date.

**3. Kept failures, entry 52 and its fix: defect (narrow).**
- The quoted paragraph (“state_to_problem.py wrote the name, G, N and the bodies… No gate ran either tool.”) is verbatim at lines 6665–6668, under heading 6646.
- Defect: the page says “Fixed by commit 68551e2.” Entry 52 itself says the fix is `68551e2` to `06c4384`. It also says 68551e2 alone had a defect and a gap, answered by `ac2a152` and then `06c4384`. `git merge-base --is-ancestor` confirmed all three commits are in the pin's history. The sentence names the first commit as the whole fix.

**4. Test it: confirmed.**
- The three cost cells match CLAUDE.md's table at lines 31–33 exactly: check-quick “42 min cold, 13 s warm, 19 legs, 9e9879f, 2026-11-06”; check-light “63 min cold, 24 legs, e5636a9, 2026-11-12, shared host”; check “2 h 52 min… 3 h 17 min…”.
- The paragraph quoted under the table (lines 35–40) is verbatim.

**5. What it is and what it is not: confirmed, apart from defect B under item 1.**
- The page's “What it is not” heading claim (“The README carries no ‘what it is not’ heading”) holds: a case-insensitive grep finds none.
- The checkpoint defects are quoted correctly. The page's “Two known defects… measured 2026-12-01 and not yet fixed” matches README line 405.

**6. Round 6: confirmed on the page text.** I read the whole public text. No sentence cites a branch, round 6, or CI. The sources quoted are read at `6137773`.

**7. Line citations: confirmed.** Each cited line lands on its heading, by an awk map of the nearest preceding `##`: 124, 3639, 2706, 3071, 6646, 8408 and 8722 each sit on their named entry.

**8. Comments and commit message: no defect in the code; the message is accurate about its source.**
- The module diff adds no comments.
- The commit message's “what the desktop checks do not establish” is accurate; the page's “establishes” is the defect in item 1A.
- The message's build claims re-ran and passed (item 0 above).

**9. Anything else.**
- The commit also regenerates `work-honestframework`, `work-parcelround` and `work-quantum-film`. A diff of their text against `d9eb942` shows only fact-id renumbering. No content change.
- The page's Connections and Provenance blocks are unchanged by P4.

**Overall verdict: NOT READY.** Defects 1A (the “establishes” framing of a limit), 1B (“its ledger says” quotes the README) and 3 (“Fixed by commit 68551e2” names the first of three commits). Each sentence is wrong against its source at the pin; the numbers and gates are not.

**Side notes:**
- The commit's trailer names “Claude Sonnet 5.5”, and I have no view on that.
- I read `lead.md` to line 382 only, then grepped for my own dispatch entry at lines 445–461. I did not read the rest of the file, so I have not seen any description of the plant.
- Out of scope: the rendering of ranged dates, and whether the dossier's “What it is not” framing is the right home for the refusal list. Both are judgements, not defects.

**Did not do:**
- The full gate on `2517839`. The brief says the lead's gate is the check, and I was told not to run it.
- Any read of `<repos>\loganw.dev` or its worktrees, or of cft-rebound's branches, or of cft-rebound's round 6.
- Any fix, or any edit to a tracked file.
- Checks outside the dossier's quoted claims: other dossiers' prose, the map, and the workflow classing.

**Cleanup:** the two scratch copies I wrote are removed. The clone's tree is clean. I started no background processes and none are running. My ledger file `<repos>\loganw-dev-r4-ledger\verifier-P4.md` says only that the report is held and that the test escalation was sent.
