
## 2026-12-02 07:21:03 -0700 - test escalation sent; the seam d9eb942 checked, report in the final message

Measured: the test escalation "verifier-seam: test escalation" was sent to the lead with SendMessage at the start, before any reading; the runtime could message. The worktree is at d9eb942 and clean at the end. The quick stages passed (check, numbers, links, local-only, verify-facts). Four seeded faults in copies were each refused by the gate that should catch them, and the copies were deleted.
Believed: the report is complete as the final message of this run.
For: the lead, who must file the report: the runtime refused a write of the report to a file, so it is not in this file. Its text is the final message of verifier-seam.

## 2026-12-02 07:22:43 -0700 - verifier-seam report on d9eb942: READY, filed from the lead's exact copy of the final message


### verifier-seam report on d9eb942 (pass 1 of 3)

**Verdict: READY.** I found no defect: every claim I checked matches its source at its pin. Side notes are at the end.

The harness refused my attempt to write this report to a scratch file, so I did not file it. I recorded that in my ledger file, `verifier-seam.md`, under a heading dated 2026-12-02 07:21:03 -0700. The lead should file this text.

**Setup.** The worktree is `<scratch>/r4-verifier-seam/loganw.dev`, detached at d9eb942 (parent cd34825). I ran with `LOGANW_REPOS` set to the repos folder and `LOGANW_FETCH=1`. Python is 3.12.15. I sent "verifier-seam: test escalation" to the lead at the start, and the runtime could message. The worktree is clean at the end, and I started no background work.

**Quick gates, run by me on d9eb942:**
- `build.py --check`: 43 published files match the pins.
- `build.py --numbers`: 0 problems, 5442 marks.
- `build.py --links`: 0 problems.
- `build.py --local-only`: 0 problems.
- `build.py --verify-facts`: 3270 read again and the same, 0 different, 60 stated.

**Item 1: the seven new SOURCE_PATHS.** I ran `git cat-file -e <pin>:<path>` in each cached clone at its pin. HonestHarness has no cached clone, so I read its REPORT.md with `git -C <repos>/HonestHarness cat-file -e e20f7ee:...`. All seven exist: docs/RECORD.md (toy, b74a0aa), Rounds/Muse-Softfloat-Study/REPORT.md (HonestHarness, e20f7ee), docs/PHASE0.md and records/runs.jsonl (ML-AirHockey, 0f78163), and the three Portal-ML records (8b4a029). I read the five designs for path-shaped tokens. P5 names docs/RECORD.md and the REPORT.md; P3 names the PHASE0, runs.jsonl and three Portal-ML files. No listed path is unneeded, and none needed is missing. **Confirmed.**

**Item 2: the cft-rebound pass form.** I read `git -C <repos>/cft-rebound show 6137773:docs/VALIDATION.md` and ran `RESULT(?:\s+lines)?,\s+all\s+PASS` in multiline mode. It matches exactly five lines: 7606 (entry 55), 8378 and 8503 (entry 57 and 58), 8677 (entry 58), and 8835 (entry 59). All five are pass statements. The table row at 8808 does not match. A synthetic line, "the rerun gave 18 leg RESULT lines, all PASS; the leg then FAILED", does match, but no such line is at the pin. Entry 59's first-adding commit is dated 2026-11-21 06:10:09 -0700. The rendered "Last verified" reads 2026-11-21, source `VALIDATION.md:8835`, on both the map and the cft-rebound dossier. The facts diff shows that key changing from 2026-09-14 to 2026-11-21 and nothing else in cft-rebound. **Confirmed.**

**Item 3: the two edges into ML-AirHockey.** `CLAUDE.md:5` at 0f78163 reads "The method is Logan's HonestFramework and ParcelRound, applied **light**, ... No parcel rounds until there are three or more independent pieces." The edge pattern matches that line once. The dossiers print "ParcelRound underlies ML-AirHockey: The method is ... applied light (CLAUDE.md:5)", and the same for HonestFramework. The word "underlies" matches the other built-on edges. The quote is true of the file. The "No parcel rounds" clause is not printed; see side note 1. **Confirmed**, with a side note.

**Item 4: the two Map & Ledger rows.**
- Toy: `git show b74a0aa:docs/RECORD.md` has no heading after line 376, "Hardware day ... (2026-11-06)". Line 380 carries "the 23-cartridge proof reproduced host == RP2350 at every reported step". The row matches. The README's last change is 4f0e595 (2026-11-04). The README still says RP2040 and "Thirteen", but the row no longer quotes them.
- ML-AirHockey: README line 15 reads "Pinning the best champion, measured 2026-12-01, did not help." That is the newest status paragraph. docs/PINNED.md, also 2026-12-01, agrees with it.

Neither row is behind its repository at the pin. **Confirmed.**

**Item 5: SPEC decision 59's note and build.py's comment.** The note's facts match item 4. The build.py comment no longer counts the threads. **Confirmed.**

**Item 6: the map and the dossiers.** I diffed the `<svg>` blocks of public/map-ledger.html between cd34825 and d9eb942. The only changes are the two new edge paths and shifted data-f figure numbers. No label moved. The two new arrowheads into ML-AirHockey end about 0.9 px apart, which matches the existing Undertone pair. In the narrow map the arrow tips sit above and left of the node box, and the label is drawn after the edges, so no arrowhead is hidden. A bounding-box estimate, which is approximate, puts the new curves across Quantum-Film, QRO-Crate and Undertone labels, as the existing edges already do. The ParcelRound and HonestFramework dossiers now show the new edge, and `--links` passes. **Confirmed.** Overlap is judged from geometry only, since I had no browser.

**Item 7: the commit message and lead.md's 06:43:23 entry.**
- The seven paths are counted correctly.
- P1, P2, P3, P4 and P5 each say no design needs a numeral name.
- The key-based facts diff shows exactly three figures removed, four added and one changed (cft-rebound's date). The claim "no figure moved but those named" holds.
- The commit message's "every stage but the two controls passes" is stale against the lead's full gate, where controls caught 512.

**Confirmed**, with a side note on that phrase.

**Item 8: anything else.** I made four fault copies, each with one seeded fault, and ran the gate that should refuse it:
- **f1:** cft-rebound's pass form changed to "all FAILED". `--check` reported DRIFT in the cft-rebound pages, facts.json and MANIFEST.
- **f2:** both ML-AirHockey edge quotes changed to "heavy". `--check` refused: the pattern no longer matches CLAUDE.md.
- **f3:** docs/RECORD.md removed from SOURCE_PATHS. `--numbers` reported 4 problems.
- **f4:** the toy row's "23-cartridge" changed to "24-cartridge". `--check` refused.

I did not fault-test the links stage on the dossiers' Connections. I deleted the fault copies. I also wrote a scratch copy of RECORD.md into the worktree root by mistake, removed it, and confirmed the worktree is clean.

**Side notes (not defects):**
1. The ParcelRound edge rests on a sentence that also says "No parcel rounds until there are three or more independent pieces." The edge's "underlies" is true of "the method is ... applied light", but the page does not print the no-parcel-rounds clause. P3's thread page should carry it if it speaks of ParcelRound. This is a known limit.
2. SOURCE_PATHS is one flat list for every repository, so a label naming records/runs.jsonl would pass for any repository. This is a known limit of the list as written.
3. P1's note says docs/COMPATIBILITY.md and vectors/SHA256SUMS are in SOURCE_PATHS. They are not. They appear only as "path (repo sha)", which facts.exists checks at the pin, so they need no entry. The note is wrong on that point, and P1's list may need correcting before its phase 2.
4. The commit message's "every stage but the two controls passes" is stale (item 7).

**What I did not do:**
- No browser; map overlap was judged from the SVG geometry.
- I did not run the full gate or the controls stage. The quick stages and the four fault copies are my evidence.
- The links stage was not fault-tested on the dossiers' Connections.
- I read no other repository's working tree, no other branch or worktree of loganw.dev, no parcel's file, nothing under Muse-Softfloat, and no other verifier's file.
- I fetched into no owner's clone.
- I stopped no background work, since I had started none.
