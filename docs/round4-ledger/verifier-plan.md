
## 2026-12-01 20:52:58 -0700 - verifier-plan: test escalation sent to the lead

Measured: the runtime could message. SendMessage to "main" with "verifier-plan: test escalation" returned queued.
Believed: nothing yet.
For: the lead.

## 2026-12-01 20:53:33 -0700 - verifier-plan: report on docs/ROUND4.md at 9399eb5 (draft 1): NOT READY, six defects

Measured, setup: worktree `<scratch>/r4-verifier-plan/loganw.dev` at 9399eb5, `.cache` copied from the lead's clone, Python 3.12.15. Quick modes, all passing on the plan's tree: `python site/build.py --check` (43 files match the pins), `--docs` (0 problems in 10 documents), `--links` (0 in 43), `--local-only` (0 in 43), `--verify-facts` (2493 read again, 0 different, 60 stated, 0 skipped). Not run: `--numbers`, the full gate.

Measured, trial copy: `<scratch>/r4-verifier-plan/trial`, a copy of the worktree with `r4-trial-pins.py` applied and the trial's snapshot copied in. Two workflow classes were corrected by hand (cft-rebound `ci` to verifies, Library CI renamed), since the script does neither. `r4-trial-pages.py` on it: 9 of 19 pages refused. Output in `<scratch>/r4-verifier-plan/pages-run1.txt`.

1. SHAs, counts, dates. Commands: `gh api repos/<o>/<n>/commits/<default>`; `gh api repos/<o>/<n>/compare/<pin>...<default>` for the 8 surveyed pins and the 15 others; `gh api repos/<o>/<n>` for created_at; `gh api repos/loganw234/muse-softfloat/compare/v1.0.0...b78af18`; `git -C <repos>/cft-fp256 log --format=%cs 19de866..be0653b`.
Observed: all SHAs match GitHub's heads; behind counts 477, 177, 27, 36, 20, 66, 3351, 530 match; the 15 other pins are identical to main today; the seven creation dates match; muse-softfloat is 28 commits past v1.0.0 at b78af18.
Verdict: DEFECT, two wrong statements.
(a) Plan lines 45-46, cft-debris "rounds DEBRIS-A to DEBRIS-H in studies/": at 969b8f4, studies/ holds DEBRIS-A to DEBRIS-M (`gh api repos/loganw234/cft-debris/contents/studies?ref=969b8f4`), and its README names DEBRIS-M's 60-hour run of 2026-11-28.
(b) P1, "477 commits, from 2026-10-30 to 2026-12-01": 2026-10-30 is the pin's own date; the moved commits run from 2026-11-02 to 2026-12-01.

2. Logan's answers against decisions 57-62. Commands: grep of lead.md and of the plan's decisions, word for word.
Observed: decision 58's door equals answer 6; 57 matches answer 1; 59 matches answers 2 and 7; 60 matches answer 3; 61 matches answer 4; 62's four bullets match answers 9 to 12. No decision claims more than its answer.
Side note: "SPEC.md keeps them as decisions 57 to 62" is false at 9399eb5, since SPEC ends at decision 56. P0 adds them.
Verdict: confirmed.

3. Paths and functions. Commands: `ls` and `grep -n` for every named path and function: work_cft_fp256.py, verify.py, corrections.py, _dossier.py (prove_it_wrong_opening at line 82), threads.py, home.py, mapgen.py, data/relations.json, numeral_names.json, printout.py, snapshot_github.py, SOURCE_PATHS (build.py line 83), and the rest.
Observed: all exist. "Cheapest first" is at _dossier.py lines 84 and 86. Parcel ownership is disjoint. Side note: P0 requotes thread_determinism.py (P5's) and work_cft_rebound.py (P4's); the plan says so for P4 only.
Verdict: confirmed.

4. Completeness of the split. Commands: `grep -rlF` for each moved and new repository name under site/; grep of propose.py and threads.py.
Observed: every page that reads a moved pin is on some list. The gap: site/pages/propose.py DOORS (lines 96-97) lists three thread doors, printed under "The doors" (IV), and its control (about lines 124-142) checks a retyped door against thread_determinism.door(). The plan gives P3 the door "printed as Logan's statement", names no page, and P0 does not list propose.py. Failure: Machine learning ships with no door on Propose, which the spec says each thread page points to, and P3's own control cannot run.
Verdict: DEFECT.

5. P0 as written. Commands: the quick modes above; the trial copy and `r4-trial-pages.py`; `git -C <scratch>/r4-trial/.cache/repos/muse-softfloat show b78af18:README.md`; `git -C <repos>/cft-rebound show <sha>:docs/VALIDATION.md` at 039e3c3 and 6137773 with `sed -n`; `grep '^## '` on each new ledger; `gh api repos/<o>/<n>/actions/workflows`; `gh api repos/loganw234/cft-rebound/contents/.github?ref=6137773` (404).
Observed: the refusals reproduce. muse-softfloat's README at b78af18 carries Markdown links inside the quoted sentences; seven pages refuse on its patterns, and work_cft_rebound refuses on "no ledger entry heading at line 123". Lines 123, 2705, 3070 and 3638 are blank or the wrong heading at 6137773; 124, 2706, 3071 and 3639 hold the same headings. The check-quick CLAUDE row now reads "42 min cold, 13 s warm, 19 legs, 9e9879f, 2026-11-06". All 48 headings in Undertone's ledger and all 10 in edsdk-bridge's start with a date, none in code fences, and the trial's record page renders with both. cft-rebound's main has no .github at 6137773; its `ci` is on round6 branches.
Not determined: the resume's printout fit; whether a requote leaves further refusals after the first on each page; whether edsdk-bridge's and Portal-ML's CI are verifies.
Side note: the trial's pins script writes pins.json with indent=1, breaking the one-repository-to-a-line layout the plan asks P0 to keep.
Verdict: confirmed for the refusals, line numbers and ledgers. P0 can be done as written once item 6 is handled.

6. Setup for the parcels. Commands: `grep -n` of site/facts.py (CACHE at line 61; Unavailable at lines 311-312) and of .gitignore.
Observed: .cache/ is gitignored, and CACHE is ROOT/.cache/repos, where ROOT is the worktree. A parcel's worktree cut from round4 has no .cache, so no-dir pins (muse-softfloat, and the seven once P0 adds them) raise Unavailable unless LOGANW_FETCH=1 is set. The plan's parcel checks say only "with LOGANW_REPOS set", and it never mentions the cache for parcels. Failure: P5's Determinism page and P3's page skip or refuse their muse and new-pin figures, and a parcel can report its checks passing while pages are skipped by name.
Verdict: DEFECT.

7. Thread wording. Commands: grep -rniE "three|thread" over site/pages, build.py and mapgen.py; grep of SPEC.md.
Observed: threads.py's PAGE description (lines 10-11) reads "Determinism, Film & photography, Preservation", a printed meta description the lead owns. P0 must change it, and the plan does not say so. threads.py's door check (lines 66-80) names three modules; P3's module must be added there. Front, About, Home, the map legend and Propose's lede do not say "three". SPEC section 1 is Logan's and the plan keeps it.
Verdict: DEFECT (the same ownership gap as item 4).

8. Planted faults and metrics. Commands: `sed -n` of tools/make_plant.py; the docstring and the prefix check of tools/round_metrics.py.
Observed: make_plant refuses round4, main, existing branches and any name containing "plant", applies each plant only where its old text matches once, and makes the planted commit with the parcel's own parent, author, committer and message. round_metrics counts desc.startswith("R4 "). Plants stay off round4.
Defect (minor): round_metrics takes the round start as ISO UTC. The plan says "from the request at 19:41:32" with no zone; the request was at 19:41:32 -0700, which is 2026-12-02T02:41:32Z. Passed as UTC, the window starts seven hours late and drops the start of the lead's session.
Verdict: confirmed, with that defect.

9. Anything else. (a) Item 6 is the one that matters most. (b) Decision 36 is quoted in its first half only; its second half (new words, or dropping a choice, comes to Logan) is not carried. (c) "a deterministic desk toy on the RP2040": the README says "RP2350 target; proven today on RP2040". (d) SPEC decision 12 says "Only three repositories keep a ledger"; the Record page counts them. (e) Round 3's ledger does not hold the lesson "a worktree outside <repos> sets LOGANW_REPOS"; it is this round's trial slip (lead.md, the 20:21 entry), so the plan misattributes it to round 3.

Overall: NOT READY. Defects: 1a (DEBRIS count), 1b (start date), 4 (propose.py's door and its control have no owner), 6 (parcel setup: no .cache, no LOGANW_FETCH), 7 (threads.py's description and door check), 8 (round start without a zone).

Did not do: no full gate; no `--numbers`; no edit to any tracked file or repository; no read of any working tree of another repository; no read of `<repos>/Muse-Softfloat`; no listing of the account's repositories; no private repository named. No background process was started, so none to stop. The findings are held here, not in a separate report file, because the runtime refused a separate report file.

## 2026-12-01 20:59:41 -0700 - verifier-plan, pass 2 on draft 2 at 38e34fe: READY, two minor wording defects to restate at merge

Scope: `git diff 9399eb5 38e34fe -- docs/ROUND4.md` at 38e34fe (worktree confirmed at 38e34fe). `python site/build.py --docs`: 0 problems in 10 documents.

Answers, each checked at its source:

(1a) cft-debris: the README at 969b8f4 names DEBRIS-A to DEBRIS-M (`gh api repos/loganw234/cft-debris/readme`, grep -o); `studies/` holds A to M. Holds.

(1b) 477 commits in 19de866..be0653b run 2026-11-02 to 2026-12-01, by author date (`git log --format=%ad --date=short`) and by committer date (`%cs`), both: 477 by `rev-list --count`. Holds.

(4) and (7) threads.py and propose.py: the draft gives P3 threads.py whole (list, description, door check) and the fourth DOORS entry in propose.py, landing together. Both files as I read them at 9399eb5 have what the draft names: threads.py's description (lines 10-11) and door check (lines 66-80, three modules), propose.py's DOORS (lines 96-97). Holds.

(6) cache and fetch: `.cache/` is gitignored (.gitignore line 2) and facts.py reads CACHE = ROOT/.cache/repos (line 61), so the copy-in step is what the fix needs. `--verify-facts` at 9399eb5 with the cache present gave 0 skipped by name. Holds as a procedure. Not re-run in a fresh worktree without the copy.

(8) start: 19:41:32 -0700 is 2026-12-02T02:41:32Z (computed). Holds.

Side notes, each checked:
- muse-softfloat-toy: the README says "a deterministic desk toy for a round-touch board (RP2350 target; proven today on RP2040)". The draft's words match. Holds.
- Decision 36, given whole: the draft's paraphrase carries the substance but not the decision's words. Decision 36 reads "anything that needs new words of yours, or drops one of your spec's choices (such as a Corrections gap), comes to you." The draft drops "(such as a Corrections gap)" and says "goes to him". Minor: the claim "whole" is not literally true. Restated words would fix it.
- Decision 12: the draft says it "records what was true on 2026-09-29". Decision 12 has no date of its own. Section 2 of docs/SPEC.md is headed "Decisions (Logan, 2026-09-29 to 2026-10-31)", so the batch's dates are a range. Minor defect: the draft states a date the source does not give for this decision.
- LOGANW_REPOS lesson: now attributed to this round's trial, and removed from round 3's list. Holds.
- P0's requotes on P5's and P4's pages are named ("thread_determinism.py (P5's) and work_cft_rebound.py (P4's), only by those requotes"). Holds.

Resume paragraph, against cft-fp256 at be0653b:
- site/nightly.json: newest is night 32, date 2026-11-30; totals: nights 32, cases 99,753,655,317,762, disagreements 0. Holds.
- The last "Totals:" line in docs/VALIDATION.md (line 26085, the entry for Night 1029) reads "10 nights, 20,759,013,456,650 cases". The grep for "Totals:" finds no line after it; a "**Totals (COMPUTED...)**" block at line 29428 is a different table, not the nightly line. Holds.
- Night 10's data-file cases sum to 20,759,013,456,650 (nights 1 to 10 summed from nightly.json: 10 nights, 0 disagreements). So "night 10's totals" is right. Holds.
- The draft's date-and-totals mismatch is real: the date is night 32's, the totals night 10's. Holds.
- The draft's fix, reading the totals from the data file's `totals`, has the keys it needs (nights, cases, disagreements). Holds as a source. The printout fit is not checked here (P0's work, uncommitted).

New observations (not defects of draft 2 as such):
- propose.py line 79 calls the method "the spec's fourth standing door", and SPEC line 63 says "Three standing doors". Once P3 adds a thread door, Propose shows four thread doors plus the method door, and those counts stop agreeing. Side note; the draft does not mention it.
- The draft does not say where P3's door-retyped control lives. It sits in propose.py's controls (about lines 124-142) and checks thread_determinism.door(). The draft should say P3 extends it, or that it is P3's control. Side note.

Verdict: READY on every answer the draft claims, with two minor defects: the decision 36 "whole" claim and the decision 12 date. Neither makes a pass-1 confirmed item false.

Did not do: no full gate; no edit to any tracked file or repository; no read of working trees of other repositories; no `--numbers`; no check of P0's uncommitted work (verifier-P0's); no printout fit. Background processes: none started, none running.
