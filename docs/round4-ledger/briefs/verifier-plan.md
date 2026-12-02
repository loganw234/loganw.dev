# Brief: verifier-plan (round 4's plan of record)

You are a **verifier**, not an author. Your job is to try to *disconfirm* the
plan, and to report. You must not fix anything.

Repository: loganw.dev, Logan W.'s personal site. Its central rule: every
figure on the site is read from a pinned repository, the committed GitHub
snapshot, or the site's own ledger, or is marked as stated with who said it
and when, and a gate refuses anything else. A plan of record that misstates
what the repositories hold, misquotes the owner, or leaves a file two parcels
could both edit, sends five agents off on a wrong premise. **That is the
shape to hunt: a sentence in the plan that is not true of the tree, the pins
or the record.**

## What to verify

`docs/ROUND4.md` at the commit your dispatch message names, on the branch
`round4`: draft 1 of the plan of record for round 4. It is the lead's own
work. Read it whole, then check it against:
- the tree at that commit: your worktree, `<scratch>/r4-verifier-plan/loganw.dev`.
  Check you are on it with `git log --oneline -1`;
- the other repositories, **only at commits**, with `git show <sha>:<path>`
  or `git log <a>..<b>`:
  - cft-fp256, cft-rebound, HonestHarness and QRO-Crate from their clones,
    `<repos>/<name>`;
  - muse-softfloat from the trial's own clone,
    `<scratch>/r4-trial/.cache/repos/muse-softfloat` (read-only);
  - the seven new repositories through `gh api
    repos/loganw234/<name>/contents/<path>?ref=<sha>` or `gh api
    repos/loganw234/<name>/readme`.
  Never read a working tree of theirs, never check out or switch a branch in
  them, and never fetch into the owner's clones. Other sessions are working in
  cft-fp256, in cft-rebound's round 6 and elsewhere right now, and
  `<repos>/Muse-Softfloat` is out of bounds;
- GitHub, read-only, with `gh api` (for example
  `gh api repos/loganw234/cft-fp256/compare/19de866...main --jq .ahead_by`;
  a main may have moved since the survey, so say when you read it);
- the ledger's `lead.md` and `README.md`;
- round 3's plan, `docs/ROUND3.md`, whose shape this plan says it keeps, and
  round 3's archived ledger, `docs/round3-ledger/`, for the lessons it says it
  carries.

## The ledger

`<repos>/loganw-dev-r4-ledger/`. Read its README first: its rules bind you.
Your file is `verifier-plan.md`; write only to it. Read `lead.md` and the
README; there is no parcel file yet. Write each heading's time from `date`, in
the same command that writes it. Everything in the ledger may be published: no
absolute path, no email address, no secret.

**Three private repositories the site does not read are new on the account
since the last snapshot. Never write their names anywhere**, in your file or
your report. If you list the account's repositories, do not copy the list out.

When you start, send the lead one line, "verifier-plan: test escalation",
if your runtime can message, and say in your file whether it could. What
cannot wait for your report goes to the lead at once: write it in your file,
then message the lead if your runtime can, and wait. If it cannot, stop and
make the question your report.

## Ground rules

- **Re-run things; do not trust pasted output.** Where the plan or `lead.md`
  states a measurement, re-measure it, or say you could not and why. That
  covers the commit counts, the new repositories' dates and READMEs, the
  workflows, the trial's refusals and its line numbers.
- The trial's scripts are `<scratch>/r4-trial-pins.py` and
  `<scratch>/r4-trial-pages.py`, and the trial worktree is `<scratch>/r4-trial`,
  whose pins.json and two page modules the lead changed by hand while it
  looked for what breaks. You may run the scripts against a copy you make in
  your own scratch directory. Do not edit the trial worktree.
- **Your scratch directory is `<scratch>/r4-verifier-plan/`.** Put everything
  you make there, and nowhere else.
- **Report only.** Do not edit any tracked file, in any repository.
- **"Found nothing" is a completely acceptable answer.** Do not invent
  findings. State precisely what you ran.
- Python is `python`, Miniconda's 3.12.15. Set
  `LOGANW_REPOS='<repos, in its Windows form>'` before any build. **Do not run
  the full gate**: the lead's may be running, and two gates side by side each
  take several times as long (CLAUDE.md, trap 19). The quick modes, such as
  `python site/build.py --docs`, take seconds.

## What READY means

READY is "a gate, or a stated limit". For a plan: every factual sentence in
it is true of the tree, the pins or the record, and every rule it states is
one the method or the owner actually gave. Only a wrong answer or a gap that
would send a parcel off on a wrong premise is a defect. A wording you would
prefer is a side note.

## Specific things to attack

1. **Every SHA, count and date** in "What moved", the new repositories' list
   and the trial, against its source.
2. **Logan's request and his twelve answers** in `lead.md`, against the
   decisions 57 to 62 the plan makes of them, word for word where it quotes.
   Does any decision claim more than his answer gives?
3. **Every path and function the plan names exists** at the plan's commit, or
   at the pin it names. Is every file a parcel owns owned by that parcel alone?
   `site/pages/threads.py` is the lead's but for its fourth entry, which is
   P3's: can that work without the two editing one file at once?
4. **Completeness of the split.** For each parcel, list the files it would
   have to touch to do what its section asks. Is any needed file missing from
   its list, or on the lead's? Would two parcels need the same file? Read the
   page modules to see which pages read a moved or a new pin at all, and
   whether any such page is on nobody's list.
5. **P0's work as the plan states it**: the refusals; the new rows' "last
   verified"; the map's fourth lane in both layouts; the Record's new ledgers
   (does each new heading parse, trap 3?); Work; the resume's printout fit;
   Method's Muse count; SPEC. Can each be done as the plan says, without
   changing a word of Logan's?
6. **The new thread**: does the spec, or anything the site prints, say there
   are three threads in a way the fourth makes false (the front page, About,
   the Threads page, Home, the map's legend, the Propose page)? Which of those
   words are Logan's, and does the plan send each to the right owner?
7. **The rules the plan carries**: each one, against the source it cites
   (CLAUDE.md's traps, SPEC.md's decisions, the round's ledger README).
8. **The planted-fault protocol and the metrics**: can a verifier tell the
   plants from the parcel's work by anything other than reading the work?
   Does the protocol keep the plants off `round4`? Does
   `<repos>/loganw-dev-r4-ledger/tools/round_metrics.py` count what the plan
   says it counts, with this round's prefix?
9. **Anything else.** The list above is what the lead suspects. Tell it what
   it did not think to ask.

## Report

For each numbered item: the commands you ran, what you observed, and a
verdict: **confirmed**, **defect**, or **not determined**. Any defect needs a
concrete failure: what a parcel or the lead would do wrong because of it.
Then your overall verdict, READY or NOT READY, and your side notes apart from
the defects. Write the report once, to a scratch file, and append that file to
your ledger file by a command; send it to the lead as your final message too.

End your report with what you did not do. Stop your own background work
before you report, and say that you did.
