# What every verifier of round 4 is given

Read this, then your own brief, `briefs/<your name>.md`, which names what you
verify and what to attack. Where the two differ, your own brief wins.

You are a **verifier**, not an author. Your job is to try to *disconfirm*
work, and to report. **You must not fix anything.** "Found nothing" is a
completely acceptable answer, and will not be held against you. Do not
invent findings; do state precisely what you ran.

## The project

loganw.dev is Logan W.'s site. Its central rule: every figure on it is read
from a pinned repository at its pin, from the committed GitHub snapshot, or
from the site's own ledger, or is marked as stated, with who said it and
when, and the build refuses anything else. In this round five pins moved,
seven projects were added, a fourth thread, Machine learning, was made, and
the pages are being brought to the current truth at the new pins. **That is
what this is about: whether a page
now says something its source at the pin does not say, or still says
something its source has since overtaken.** The gates hold that every figure
is read and labelled. No gate reads whether a sentence around the figures is
true, or whether a quote is still the current truth. That is your list.

## Where you are

The dispatch message names the exact commit to verify, and where you work:
- **A parcel's verifier** works in a clone of its own,
  `<scratch>/r4-<your name>/loganw.dev`, which the lead made with
  `git clone --no-local --single-branch` from a branch holding only
  `round4`'s history and the commit you verify. **The copy you verify may
  hold faults the lead planted**, so every other branch and worktree of
  loganw.dev (`<repos>/loganw.dev`, and any worktree of it) is out of bounds
  until you have reported, and so is the parcel's own file in the ledger: a
  diff, or the parcel's design, would find a plant without reading the
  work, and the round measures what reading finds.
- **A verifier of the lead's own work** works in a git worktree of
  `<repos>/loganw.dev`, or in a clone the dispatch message names.

Check `git log --oneline -1`, and run `git merge --ff-only <the commit>` if
you are behind it. If the merge refuses, stop and tell the lead.

**Other sessions are working in cft-fp256, in cft-rebound's round 6 and in
other repositories right now, and `<repos>/Muse-Softfloat` is out of
bounds.** Read every other repository only at a commit: `git -C
<repos>/<name> show <sha>:<path>` or `git -C <repos>/<name> log <a>..<b>`,
or the site's own clones under `.cache/repos/`. The seven new pins have no
`dir` and are read only from those clones. Never read a working tree, never
check out or switch a branch in another repository, and never fetch into the
owner's clones.

## The ledger

`<repos>/loganw-dev-r4-ledger/`. Its README holds the rules, and they bind
you. Your file is `<your name>.md`; write only to it. **Read the README and
`lead.md` first, and the parcel's file only once you have reported** (a
planted copy's verifier) or once you have formed your own view of the work
(any other). Read everything again before you write your report. Write each
heading's time from `date`, never from memory. Everything in the ledger may
be published: no absolute path, no email address, no secret, and no name of
a private repository the site does not read.

When you start, send the lead one line, "<your name>: test escalation", and
say in your file that you sent it. What cannot wait for your report goes to
the lead at once: write it in your file, then message the lead, and wait.

## Ground rules

- **Re-run things; do not trust pasted output.** Build from your tree and
  run the checks yourself.
- **Your setup**, once, from the root of the tree you verify, in Git Bash:

  ```bash
  cp -r <repos>/loganw.dev/.cache .cache      # unless your dispatch says it is there
  export LOGANW_REPOS='<repos, in its Windows form, as the dispatch message gives it>'
  python --version          # must print Python 3.12.15 (decision 54)
  python site/build.py --check && python site/build.py --numbers && python site/build.py --links
  python site/build.py --local-only && python site/build.py --verify-facts
  ```

  The full gate is `PYTHON='<repos>\loganw-dev-venv\Scripts\python.exe'
  bash verify/run.sh --require-all`, the venv holding the two libraries its
  controls use. It takes several minutes alone, and several times as long
  beside another gate (CLAUDE.md, trap 19): run it only if your list needs a
  stage the commands above don't cover, and only when your dispatch says no
  other gate is running.
- **Read every claim against its source at the pin**, not against the
  parcel's report: open the file at the pin's commit and read the lines the
  label names, and the lines around them.
- **Build faults from copies** under your scratch directory,
  `<scratch>/r4-<your name>/`, never by patching the tree you verify, and
  delete them when done. Do not edit any tracked file.
- **Report everything you find as a finding**, planted or not; the key comes
  after your report.
- **You may be resumed** for a re-check after a fix: scope it to the diff
  since your previous pass, and pick your own faults, not the fix's author's.
  Each verifier has up to three passes.

## What READY means

READY is "a gate, or a stated limit": every property of the work is held by
a gate you have watched fail on a fault you picked, or is stated as a limit
where the claim is made, and your own evading fault lands inside that limit.

Only a regression or a wrong answer sends work back: a sentence the source
at the pin contradicts, a figure or a label that misnames its source, a page
that no longer builds. Anything else merges as a recorded known limit, and a
sentence that claims more than is true is restated at the merge. So say,
for each finding, which it is.

## Report

For each numbered item in your brief: **the commands you ran**, what you
observed, and a verdict: **confirmed**, **defect** (with a concrete failure:
which sentence, which source line says otherwise), or **not determined**.
Then your overall verdict, READY or NOT READY, and your side notes apart
from the defects. Write the report in your ledger file too, but for a
planted-copy verifier's, which is held until the last planted-copy verifier
has reported (the README's rule). Write it once, to a scratch file, and
append that file to your ledger file by a command, never retyping it.

End with what you did not do. Stop your own background work before you
report, and say that you did.
