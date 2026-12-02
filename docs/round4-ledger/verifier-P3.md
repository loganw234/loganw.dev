
## 2026-12-02 08:23:42 -0700 - verifier-P3 started; test escalation sent to the lead

Measured: clone at d1e8d41 on r4-copy-P3 (origin removed by the lead), .cache/repos holds 24 clones; python 3.12.15.
Believed: nothing yet.
For: the round's record

## 2026-12-02 08:35:19 -0700 - verifier-P3 sent its report to the lead; the report is held

Measured: the report was sent as my final message, held under the README's rule for a planted copy. Scratch fault scripts deleted; no background work of mine is running (two git reads stopped).
Believed: nothing further.
For: the round's record

## 2026-12-02 08:48:31 -0700 - verifier-P3, second pass on 91a29b3 (a6baf49..91a29b3): the door, the module's statements, the planner sentence

Measured: the five quick commands and verify-facts pass on 91a29b3 in its clone (verify-facts 3466 the same, 0 different, 63 stated, 0 skipped); the door on the page, on Propose and in the constant is decision 58's words with the full stop; check_door refuses four printed faults and passes the exact door; the module's statements and the planner phrase checked at the pins. Stated limit: the constant is not checked against SPEC.
Believed: nothing further.
For: the round's record

## 2026-12-02 08:48:57 -0700 - verifier-P3, second pass: the report on 91a29b3, READY

Second pass of verifier-P3, on 91a29b3 (P3's own commit; scoped to a6baf49..91a29b3).

Setup: clone of r4-P3 at 91a29b3 in r4-verifier-P3/loganw.dev-r4-P3, with the lead's .cache/. LOGANW_REPOS and LOGANW_FETCH=1. No full gate.

Commands run:
- python site/build.py --check: 44 published files exactly what the pins render. Exit 0.
- python site/build.py --numbers: 0 problems, 5767 marks. Exit 0.
- python site/build.py --links: 0 problems in 44 files. Exit 0.
- python site/build.py --local-only: 0 problems in 44 files. Exit 0.
- python site/build.py --verify-facts: 3466 read again and the same, 0 different, 63 stated, 0 skipped by name. Exit 0.
- git diff a6baf49 91a29b3 --stat, and the diff of site/pages/thread_machine_learning.py.
- An in-memory fault script (monkeypatched module values and printed HTML, nothing written to the clone), deleted after use.

1. The door.
- Observed: DOOR now ends "...with every run dated." SPEC decision 58 (docs/SPEC.md, lines 513-515) reads "...and see how small a model learns it, with every run dated." Same words, same em dash, full stop included. The rendered door on public/thread-machine-learning.html and public/propose.html reads "bring a task, a budget and a test that can fail — and see how small a model learns it, with every run dated." followed by "(stated by Logan, 2026-12-01)".
- Check: check_door holds the printed door exact against door(). Faults I built and ran through check_door: the printed door without its full stop, the full stop replaced by ";", one word changed ("small" to "tiny"), and the door text outside its paragraph. All four refused with "prints a door that is not Machine learning's own door()". The exact door passes.
- Verdict: confirmed for the page and for Propose; the check holds what it is meant to hold.
- Stated limit, not a defect: changing the DOOR constant itself (dropping the full stop) passes render_page and the build, since door() is the reference and facts.stated has no file behind it (site/facts.py, stated(): "no file backs it"). Nothing compares door() with SPEC decision 58's text. So the words are held by reading, not by a gate. The comment at the door section does not say that. I suggest saying so in the comment, or adding a check that the constant equals the decision's quoted words.
- The comment's claim that Film's door carries its full stop is true (site/pages/thread_film.py, door(), "...or shown where it doesn't."). The claim that no page adds a full stop to a door is true for the Propose block and the thread pages as rendered.

2. The module's statements and the planner sentence.
- Docstring, "Each of its three projects is said in its own repository's words at its pin": true.
- Docstring, "A figure about Portal-ML's or ML-AirHockey's model is read from the run that measured it and held to the README's own": not true for ML-AirHockey's "(210 weights)" and "16 hidden units", which the page takes from docs/PHASE0.md's protocol ("The model: a network of 10 inputs, 16 hidden units and 2 outputs (210 weights)"), not from a run. Defect, wording in a comment, low severity. Every other model figure on the page (3.5, 6.0, 6.75 minutes; 20 of 20; 14 of 20; 7 of 7; 149 steps; the 2026-11-27 date) is held to a record. The Undertone E2 figures are quoted from its README and labelled as software results, as the docstring says.
- Docstring, "the README's 'steady' median (three runs each) is not printed, since docs/PINNED.md reads steady over six seeds, later": true. The page contains no steady median; its only mention of steady is "held its level less well than steady" in the Pinning sentence. The PINNED.md at 0f78163 does read steady over six seeds, dated later.
- Docstring, "Portal-ML's ms/call, which the page does not print": true. The page prints no ms figure. The ablation record (records/ablation_layer4_lfm25_gguf_2026-11-27.json) holds planner_calls and total_planner_ms; from them, 6287.349 / 22 = 285.8 ms and 5712.745 / 22 = 259.7 ms, the README's figures. So "the ablation record holds planner_calls and total_planner_ms" is true.
- Docstring, "its 5-seed decoupled-versus-unconstrained figures, which no committed record holds": true at 8b4a029. git grep finds no "unconstrained" and no 5-seed result in records/; "decoupled" in records occurs only as the .bt file name. The study is scripts/ablation_study.py, whose output is not committed.
- Docstring, "its milestone-5 'drop repeatability' limitation, which milestone 9 and the CHANGELOG overtake": not printed by the page (true); the CHANGELOG has "3/3 repeatable in 149 steps" (true).
- Docstring, "The planner's size appears only inside the README's own phrase": true. "1.16 GiB" appears only in the quoted phrase.
- Docstring, "Five of the six facts below read a run's record and refuse...; the sixth, ablation_date, reads the record's own date": true. The module has six @fact functions (phase0_runs, layer4_passed, no_planner_passed, ablation_date, live_sweep, valve_steps). ablation_date reads generated_at and has no refusal.
- Planner sentence, now: "...strategic memory as a planner that can be “LoRA-tuned 1.16 GiB LFM2.5-1.2B” (Portal-ML 8b4a029 README.md:7)." The quoted phrase is contiguous in README line 7 once the backticks are removed (source: "our **20/20 LoRA-tuned `1.16 GiB` `LFM2.5-1.2B` (`Q8_0` GGUF, ...)**"). "can be" paraphrases the README's "powered by deterministic rules, Phi-4-mini @ 4k, or our 20/20 ..." and says no more than it does. The 20/20 is left out of the quote and is given later, with its record. True, and not more than the source.
- Verdict for item 2: one comment defect (the 210-weights clause in the docstring) and otherwise confirmed.

3. Anything else the diff touches, or should have touched.
- The diff touches only site/pages/thread_machine_learning.py in source. Its public outputs: thread-machine-learning.html (the door and the planner phrase), propose.html (the door text), and figure ids (data-f) renumbered in other pages (threads, verify, the work pages, thread-preservation). I stripped the data-f attributes from those pages' diffs and the remaining text is identical, so only ids moved; the check passes on 44 files.
- site/pages/propose.py, threads.py, and site/build.py are unchanged in this commit; the door and the fourth thread are counted correctly there (DOORS four threads, door_method "fifth").
- Nothing that the fix should have touched and did not: the docstring's leave-out list, the door comment and the planner sentence are all the points the lead named.

Overall: READY on the points named in lead.md (the door's full stop is exact on the page and on Propose, and the module's statements and the planner sentence hold at the pins), with two comment-level items to fix in the docstring and the door comment: (a) the 210-weights clause claims "read from the run that measured it", which it is not; (b) the door comment should state that the constant's words are held by reading, not checked against SPEC. Neither changes a page value. The comment (a) is a defect in wording; (b) is a stated limit.

Not done: the full gate; the browser; the other parcels' files; the rest of my first report, which stays held. Background work: none of mine is running; one git auto-gc that my git reads started was not found running when I checked.

## 2026-12-02 09:11:22 -0700 - verifier-P3 first report on d1e8d41, held until the last copy's verifier reported; filed from the lead's exact copy, with this machine's paths written as <repos> and <scratch>


verifier-P3 report, on d1e8d41 (P3's copy). Held under the README's rule for a planted copy. Nothing in the clone was edited.

**Verdict: NOT READY.** Two defects are wrong sentences or claims the source contradicts, one is a commit-message claim that the page contradicts, and the rest are wording or comment defects.

## Item-by-item

**Setup and gate commands (re-run by me).** Commands: `python site/build.py --check`, `--numbers`, `--links`, `--local-only`, `--verify-facts` with `LOGANW_REPOS='<repos>'` and `LOGANW_FETCH=1`, from the clone.
- check: 44 published files match the pins. Exit 0.
- numbers: 0 problems, 5769 marks. Exit 0.
- links: 0 problems. Exit 0.
- local-only: 0 problems. Exit 0.
- verify-facts: 3467 read again and the same, 0 different, 63 stated, 0 skipped. Exit 0.
- Python 3.12.15 confirmed. No full gate, per my brief.

**1. Every quote against its source at the pin.** I read ML-AirHockey's README, CLAUDE.md and docs/PHASE0.md, Portal-ML's README and CHANGELOG, and Undertone's README at their pins, with `git show`, and compared the rendered text (`public/thread-machine-learning.html`) against them.
- Verbatim quotes checked out, and the build's pattern matching confirms each one matches once. Nearly all are faithful.
- **Defect (a): the steady figure.** The page prints "Steady reached 70% in a median of 150 s against the baseline's 315 s, over three runs each on the rounded table" (`README.md:13` at `0f78163`). Two problems:
  - The page's own commit message says "The README's steady median ... not printed". It is printed, so the commit message is wrong, or the page should not print it.
  - The median is of three runs, one of which never reached 70% (`records/runs.jsonl`, `docs/STEADY.md` table). "Reached 70% in a median of 150 s" invites a misreading that the source's table does not support.
  - At the same pin, `docs/PINNED.md` (dated 2026-12-01) gives a six-seed steady result: 30, 60, 150, 210 and 450 s, and one never reached 70%. The page quotes only the 11-26 three-run figure and does not mention the later one.
- **Defect (b): the planner sentence.** The page reads "...strategic memory as a planner that can be “LoRA-tuned” “LFM2.5-1.2B”." The source (`README.md:7`) says "our **20/20 LoRA-tuned `1.16 GiB` `LFM2.5-1.2B`**". The `20/20` and the size were dropped, and the two fragments are presented as quoted words in a sentence the source does not contain.
- **Defect (c): "over all of Portal's test chambers."** The ablation record (`records/ablation_layer4_lfm25_gguf_2026-11-27.json`) covers the 7 standard chambers and 3 multi-stage chambers (`README.md:112`), which are Portal-ML's own mock chambers. "All of Portal's test chambers" claims more than the source.
- Verified quotes: ML-AirHockey's three status paragraphs, the Phase 0 sentence, the CLAUDE.md method line, Portal-ML's layers, architecture and status lines, Undertone's round list, the held-to sentences, the E2 figures (47%, 12%, +0.35 against `docs/studies/E2F-software.md`), and the not-yet-shown list.

**2. Model figures, with their run.**
- Phase 0 minutes (3.5, 6.0, 6.75) match the three first-table runs in `records/runs.jsonl`.
- The 210 weights and 16 hidden units hold in every run record (`evo.sizes [10,16,2]`).
- Portal-ML's 20/20, 14/20, 7/7 and step counts (149) match their records and CHANGELOG.
- ms/call (285.8 and 259.7) can be recomputed from the ablation record's `total_planner_ms` and `planner_calls`, so the record does hold it (see side note).
- The steady median and the browser 4:25 figure cite no run record. See defect (a) and side note 4.

**3. The new facts, with faults built and run.** I wrote a scratch script that monkeypatched `facts.pin` in memory only, and ran each fault through the real functions. The clone and its files were not touched; the script and its scratch copies are deleted.
- F1 (Phase 0 result 360.14 changed to 300.0): refused, "holds 3.501, 5.000, 6.750". One first attempt changed the curve's value instead, which passed, but that was my test's fault: the fact reads `result.trainSeconds`.
- F2 (README's 6.75 changed to 6.25): refused.
- F3 (one LLM episode flipped): refused, "holds 19 of 20".
- F4 (CHANGELOG's 14/20 changed to 15/20): refused.
- F5 (chamber 5's last step set to failure): refused, "holds 6 of 7".
- F6 (CHANGELOG's 149 changed to 150): refused.
- F7 (README's 20/20 changed to 19/20): refused.
- F8 (the 12-01 pinned sentence reworded): refused by name.
- F9 (CLAUDE.md's "applied light" changed): refused by name.
- F10 (Undertone's +0.35 changed to +0.36 in the README): refused.
- F11 (Portal-ML's Milestone 11 sentence reworded): refused.
- F12 (the steady median changed in the README): refused, because the quote no longer matches. The steady median is not a fact, only a quote.
- All of these refuse, as their controls do.

**4. The door.** `DOOR` in `thread_machine_learning.py` is "bring a task, a budget and a test that can fail — and see how small a model learns it, with every run dated" (no final full stop). It matches decision 58 in `docs/SPEC.md` and the lead's answer. The rendered door in the page, `threads.html` and `propose.html` matches. The check `check_door` holds the door exact. The `stated` attribution is Logan, 2026-12-01.

**5. `threads.py` and `propose.py`.** Four threads are listed, the description and door check cover four, and `DOORS` has four entries plus `door_method`. `door_method`'s docstring says "fifth standing door", which is consistent with five doors. Propose and Threads both carry the fourth door and thread in the built HTML.

**6. The map slice.** The lane is lane 3 (MACHINE LEARNING) with nodes Undertone, ML-AirHockey and Portal-ML (`site/data/relations.json`). The two edges into ML-AirHockey (HonestFramework and ParcelRound, quoting `CLAUDE.md:5`) are drawn, and the ParcelRound edge carries the "No parcel rounds" clause on the page.

**7. Comments, docstrings and the commit message.**
- The commit message says "The README's steady median ... not printed." False (defect a).
- The module docstring says "no figure about a model appears without the run that measured it." The steady median and the Undertone E2 figures (47%, 12%, +0.35) appear with README citations only, not with the run or study that measured them. The docstring's promise is broader than the page's practice.
- The module docstring says the "ms/call ... which no committed record holds." False: the ablation record holds `total_planner_ms` and `planner_calls`.
- The docstring says "The three facts below read a run's record." There are six `@fact` functions in the module. The count is wrong.
- The door comment says the door is stored without its final full stop "as the other three are." False for Film's door: `thread_film.py:191-193` ends with "doesn't."
- `propose.py`'s "fifth standing door" comment is correct.

**8. Anything else.**
- Undertone's "What it holds itself to" and the not-yet-shown list are quoted accurately.
- The Portal-ML CHANGELOG bullet quoted is one of two "Queued" bullets. The page does not say the list is complete, so this is not a defect, but it is selective.
- The page's lede says each project is "said in its own README's words," while the account also draws on CLAUDE.md, PHASE0.md, the CHANGELOG and records. That is loose, not wrong.

## Side notes
1. The gate passed on d1e8d41 for the parts I ran, and my fault tests show the new facts refuse.
2. The ML-AirHockey README's "Steady reached 70% in a median of 150 s" can be read as more than its three runs support, since one never reached 70%.
3. The Undertone README and ROADMAP disagree on stage E3 in software (the README says one station reached, one fell short, two undecided; ROADMAP says three of four stations reached). The page does not quote the E3 sentence, so this is not a page defect.
4. The steady and browser figures have no run record cited on the page. A reader can check them only through the README.

## Not done
- I did not run the full gate (not in my list).
- I did not read the lead's other parcel files or P3.md, per my brief.
- I did not read other repositories' working trees; every read was `git show` at a pin or the clones under `.cache/repos`.
- I did not verify the map's rendered SVG geometry (the lead's browser checks cover it).
- Git read processes I started (`git grep` on Undertone, which triggered packing) were stopped with TaskStop. No background work of mine is running.
- The scratch fault scripts were deleted.

**Overall: NOT READY**, on defects (a) and (b) and (c), plus the commit-message contradiction in (a).
