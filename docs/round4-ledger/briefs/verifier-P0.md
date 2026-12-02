# Brief: verifier-P0 (round 4's shared core)

Read `briefs/_verifier.md` first; it holds everything every verifier is
given. This is what is yours.

## What you verify

The lead's P0: one commit on `round4`, which your dispatch names, on top of
`83b075c` (the plan of record, draft 3). It holds everything P0 does:
- `pins.json`: five pins moved and seven added with no `dir`, and the new
  snapshot, `sources/github-2026-12-01-2031.json`;
- the requotes the moved pins needed: muse-softfloat's four (the map's edge
  from softfloat-bootstrap, and the Determinism thread's three), and
  cft-rebound's dossier's four line citations and its three CLAUDE.md costs;
- Map & Ledger's seven rows (`site/pages/home.py`), and `CHANGELOG.md` in
  `build.SOURCE_PATHS` for Portal-ML's state;
- the map: a fourth lane, seven nodes, six edges, and both layouts re-laid
  (`site/data/relations.json`, `site/mapgen.py`);
- the dossiers' opening without "Cheapest first;" (`site/pages/_dossier.py`);
- the resume's nightly item, read from `site/nightly.json`'s totals
  (`site/pages/resume.py`);
- SPEC.md's decisions 57 to 62.

Read them against `docs/ROUND4.md`'s P0 section at that commit, and against
the tree. There are no planted faults in P0: pick your own. Your worktree is a
git worktree of loganw.dev at that commit. **Export `LOGANW_FETCH=1` beside
`LOGANW_REPOS` for every build command** (the plan's rule): the seven new pins
are read only from the site's own clones under `.cache/repos/`, and
`--verify-facts` must skip none of them.

## Specific things to attack

1. **The pins.** `pins.json`'s twelve changed or new entries against GitHub
   (`gh api repos/<owner>/<name>/commits/<branch>`), and each workflow class
   against what that workflow runs at the pin (`.github/workflows/` at the
   pin's commit). The snapshot: was it taken with these pins (its `pins`
   block), does pins.json name it exactly, and are the private names in it
   only the ones the site reads?
2. **The requotes.** Each against its source at its pin: muse-softfloat's
   README at `b78af18`, cft-rebound's `docs/VALIDATION.md` and `CLAUDE.md` at
   `6137773`. Is each cited line the heading P0 says? Does any sentence around
   a quote now claim more, or less, than its source?
3. **Map & Ledger's seven rows.** Each cell against its own repository at its
   pin: what it is, its state, when it was last verified, and the check a
   reader runs. Where a row shows a dash, is its reason true? Does Portal-ML's
   row quote what CHANGELOG.md says, and its description what its README
   says? `newest_subject`'s new form (edsdk-bridge's ledger headings).
4. **The map's edges.** Each new edge's words at its pin, and the sentence
   each edge makes read tail to head with its kind's words (the legend's):
   is each true of its source? Is any edge drawn that no file says?
5. **The map's layouts.** `site/mapgen.py`'s phone-map placement is new this
   round, and so are `NARROW_Y1`, the snapshot label's place, the
   `narrow_row` field and two wide-map labels moved to the left. The lead
   checked both maps in a browser (its message and `lead.md` give the
   widths and the counts). Check it in a browser if you can (the preview
   server serves `public/`), or by reading the SVG: does any label cover
   another label or another node's marker, run past the viewBox, or sit
   nearer another node's marker than its own? Does a `narrow_row` out of its
   lane's range refuse the build, by name? Does every comment the lead wrote
   in `mapgen.py` say what the code does?
6. **The dossiers' opening.** Did anything change but "Cheapest first;"
   (decision 62)? Do the lists keep their order?
7. **The resume.** Its nightly item against `site/nightly.json` at
   `be0653b`: are the date and the three totals from the same file, the
   totals the file's `totals` and the date its newest night? Does the
   printout keep two pages?
8. **Method and the Record.** Method's Muse count against muse-softfloat's
   trailers at `b78af18` (`git log`), counted by commit, not by trailer line
   (CLAUDE.md trap 4). The Record's rows from Undertone's and edsdk-bridge's
   `docs/VALIDATION.md`: does each date and title match its heading?
9. **SPEC.md.** Decisions 57 to 62 and the paragraph before them, word for
   word against `lead.md`'s first entry and its approval entry. Does any
   decision say more than Logan chose?
10. **Every claim in a comment, a document or a commit message P0 wrote**,
    the commit's message above all.
11. **Anything else.** The list above is what the lead suspects. Tell it
    what it did not think to ask.

The lead's full gate on P0's commit is recorded in `lead.md`. Run the gate
yourself only if your list needs a stage the quick commands don't cover, and
only when your dispatch says no other gate is running.
