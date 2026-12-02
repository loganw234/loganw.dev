# Brief: verifier-seam (round 4's seam commit)

Read `briefs/_verifier.md` first; it holds everything every verifier is
given. This is what is yours.

## What you verify

The lead's seam commit, one commit on `round4` that your dispatch names, on
`cd34825` (P0's tip). Wave 1's five parcels designed against `cd34825`, and
the seam gives them what their designs need, and fixes what their designs
found in the lead's own files. Read it against `lead.md`'s entry of
06:43:23 (the designs' findings, each checked by the lead, and the lead's
answers) and against the tree. The plan named verifier-P0 for the seam;
verifier-P0's three passes are used, so you read it instead. There are no
planted faults in it: pick your own. Your worktree is a git worktree of
loganw.dev at that commit. **Export `LOGANW_FETCH=1` beside `LOGANW_REPOS`
for every build command.**

## Specific things to attack

1. **`build.SOURCE_PATHS`'s seven new paths.** Does each name a file at its
   repository's pin? The five designs (P1.md to P5.md in the ledger; read
   them for this) say which labels need which path: is one missing, or one
   listed that no design needs?
2. **cft-rebound's new pass form** in pins.json, "RESULT lines, all PASS".
   Does it match only pass statements in `docs/VALIDATION.md` at `6137773`?
   Does "Last verified" now read the newest of them, dated as its entry
   (Map & Ledger and the dossier)? Build a ledger line it would wrongly read
   as a pass, and say whether any such line is at the pin.
3. **The two edges into ML-AirHockey**, from HonestFramework and
   ParcelRound. The quote at `0f78163`'s `CLAUDE.md`, and the sentence each
   edge makes read tail to head with its kind's words. Is each true of what
   the file says, "applied light", and "No parcel rounds until there are
   three or more independent pieces"?
4. **Two Map & Ledger rows.** muse-softfloat-toy's, now read from its
   record's newest entry at `b74a0aa`: the date and the quote. ML-AirHockey's,
   now its README's newest status paragraph. Is either still behind its own
   repository at the pin?
5. **SPEC decision 59's note** on muse-softfloat-toy, and `build.py`'s
   comment on the threads.
6. **The map with two more edges.** Did any label move, or cover an edge's
   arrowhead in a way that hides it? HonestFramework's and ParcelRound's
   dossiers read their Connections from the map: do they gain ML-AirHockey,
   and does the links stage hold it?
7. **Every claim in the commit message**, and in `lead.md`'s entry of
   06:43:23 that the seam rests on.
8. **Anything else.** The list above is what the lead suspects. Tell it
   what it did not think to ask.

The lead's full gate on the seam is recorded in `lead.md`. Run the gate
yourself only if your list needs a stage the quick commands don't cover, and
only when your dispatch says no other gate is running.
