# Brief: verifier-I (the integration: the lead's merges, restates and records)

Read `briefs/_verifier.md` first; it holds everything every verifier is
given. This is what is yours.

## What you verify

The lead's own work on the branch `round4` after the seam: from `d9eb942`,
which verifier-seam found READY, to the tip your dispatch names. It is the
lead's, so it goes past you like a parcel's. You work in a git worktree of
loganw.dev at that tip. There are no planted faults in this work: pick your
own. The parcels' own commits and their verifiers' reports are not yours to
redo; the lead's handling of them is. **Export `LOGANW_FETCH=1` beside
`LOGANW_REPOS` for every build command.**

In order on `round4` (`git log --first-parent --oneline d9eb942..<tip>`):
- `15e342d`, the merge of P5's `07c74bb`;
- `131eb9f`, the merge of P2's `0e7c1bb` and `e3b34ca`;
- `7918c68`, the lead's restate after P2's merge, for verifier-P2's second
  pass;
- `23b06cc`, the merge of P3's `a6baf49` and `91a29b3`;
- `662b9f1`, the lead's restate after P3's merge, for verifier-P3's second
  pass;
- `19cd0c8`, the merge of P4's `9f26336` and `b002e83`;
- `ce8de0e`, the merge of P1's `61cde22`;
- `cedbe17`, the lead's restate after P1's merge, for verifier-P1's three
  points;
- `d25cacc`, the round's entry in `docs/VALIDATION.md`, with `public/`
  rebuilt; then any commits your dispatch names after it.

Yours too: P0's SPEC as `cd34825` left it. verifier-P0's third pass read
`6589b3b`; `cd34825` (decision 63, and section 4's "Last verified" in its
words) has been read by no verifier.

`lead.md` records each verifier's report, the lead's check of each finding
at its source, and its decision. Read it before you read the commits. Each
verifier's own file holds its reports, and `keys/` holds the plants, now
that every planted-copy verifier has reported.

## Specific things to attack

1. **Each merge, made again.** For each of the five merges, rebuild what it
   should hold from its parents with `git merge-tree --write-tree <first
   parent> <second parent>`, and compare with the merge's tree for every
   path outside `public/`. Every path changed on one side only must equal
   that side's, and nothing may be lost. `public/` was rebuilt at each
   merge, never merged as text (CLAUDE.md trap 7), so hold it to a build
   instead: `python site/build.py --check` at each merge commit must pass.
   `15e342d`'s first parent is its second parent's own parent: say whether
   its whole tree, `public/` included, is `07c74bb`'s.
2. **Each merge took the parcel's own commits**, by their SHAs, never a
   planted copy (`r4-copy-P1` to `r4-copy-P5`, at `6362255`, `43013ba`,
   `d1e8d41`, `2517839` and `430a686`).
   - Search the tree at the tip for each plant's new text in `keys/`.
   - Each copy must differ from the parcel's own commit by its key's two
     plants and nothing else, with the same parent, message, author and
     dates (`git diff <own> <copy>`, `git cat-file -p` of each), so that
     what the planted-copy verifier read was the parcel's work.
   - Each key's SHA-256, computed from the file on standard input, against
     the hash `lead.md` recorded before that verifier was dispatched (the
     entries of 07:54:56 and 08:51:10, the latter corrected at 08:51:40).
3. **Each restate** (`7918c68`, `662b9f1`, `cedbe17`):
   - Is its new text true at its pin, and does it answer the note `lead.md`
     says it answers (the entries of 08:38:54, 08:49:46 and 09:08:53), and
     only that?
   - Did any restate change a word of Logan's: a `stated()` text, About,
     the front page, a thread's door, Corrections' signature row or rules
     of engagement, a spec choice?
   - `cedbe17`'s `nightly_pairing`: in a copy, give it each kind of file its
     docstring says it refuses, and say whether each is refused by name; the
     pin's own `site/nightly.json` must pass. Then one it says it does not
     hold, and say whether the dossier prints that file's figures unrefused.
4. **SPEC since `0e1e98e`**, `git diff 0e1e98e cd34825 -- docs/SPEC.md`,
   read whole:
   - decisions 57 to 62 against `lead.md`'s record of Logan's twelve answers
     (its entry of 2026-12-01 19:59:44), and decision 63 against the
     question and his answer, given whole in the entry of 2026-12-02
     06:13:49;
   - section 4's "Last verified": is every workflow class in `pins.json`
     what the purpose rule says, and is each stated limit true at the pins
     and in the snapshot `pins.json` names?
   - `briefs/_common.md` names decisions 1 to 63: does each brief that
     cites a decision cite it as SPEC words it?
5. **The records:**
   - `docs/VALIDATION.md`'s new entry, sentence by sentence, against
     `lead.md`, the commits and the sources it names, each at its pin.
   - Every figure in the entry, against the command that gives it: the pins
     and the snapshot's name; 10 of 10 and the plants' kinds, against
     `keys/` and the five reports; the eleven points; the gate's figures,
     against the lead's run record (`verify/state/<run>/` in
     `<repos>/loganw.dev`, read only, its run named in `lead.md`); and the
     cost table against `tools/round_metrics.py`'s own output, on the
     transcript and window your dispatch gives.
   - The messages of every commit in your range, claim by claim.
   - `lead.md`: its corrections, each by a later entry, never an edit; the
     held reports as filed in each verifier's file, against
     `tools/file_report.py`'s output from the lead's exact copies in
     `<scratch>/r4-held/exact/` (its entry of 09:12:20).
   - No file of the ledger holds an absolute path, an email address, a
     secret, or the name of a private repository the site does not read.
6. **The findings the lead did not send back.** `lead.md` records the
   points it restated itself (P1's, in its entry of 09:08:53) and the
   side-notes step (its entry headed 10:09:49): what was done, what became a
   known limit, what was left and why, and what goes to other repositories'
   sessions. Do you agree with each that it left? Name any you would have
   sent back.
7. **The whole site at the tip, as a reader meets it.** Read the published
   text of every page the round changed, and look for a sentence that two
   merges together made false: one page saying what another contradicts.
   Look in particular at:
   - Verify, Corrections, cft-fp256's dossier and the resume, which P0, P1
     and P2 each read at `be0653b`: the box gates, make golden's cost, the
     nightly figures, issue 1;
   - cft-rebound's dossier and its "Last verified" on Map & Ledger (P4 and
     the seam);
   - the four threads, Map & Ledger, the map, Work, and Propose's four
     doors (P0, P3 and P5);
   - Method, About and the front page.

   Logan's pronouns are he and his; anyone else the site names is named,
   unless their pronouns are stated (CLAUDE.md trap 18). No gate reads
   pronouns.
8. **The gate.** Run `bash verify/run.sh --require-all` yourself on the tip,
   from clean, but only after the lead's message says its own gate on the
   tip has ended. Two gates side by side each take several times as long
   (CLAUDE.md trap 19). Read its log.
9. **Anything else.** Tell the lead what it did not think to ask.

## Your ledger file

`verifier-I.md`. Write your report once, to a scratch file, and append
that file to your ledger file by a command, under a stamp from the clock.
The ledger's copy is the record. Your final message to the lead gives the
report too; if it differs from the ledger's copy, say so in it.
