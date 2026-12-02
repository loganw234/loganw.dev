# Round 4: a Machine learning thread, seven new projects, and five pins moved

This is the plan of record for the round that adds a fourth thread,
Machine learning, puts seven new projects on Map & Ledger and the map, and
brings the pages that read cft-fp256, cft-rebound, HonestHarness,
muse-softfloat and QRO-Crate to their new pins. It follows round 3's shape
([ROUND3.md](ROUND3.md)), carries round 3's lessons as rules, and settles
the four choices round 3 left with Logan.

Logan asked, on 2026-12-01 at 19:41:32:

> Its time again to update the site, including potentially adding an AI/ML
> track along with the other three

The round's ledger is `<repos>/loganw-dev-r4-ledger/`. Its `lead.md` holds
the survey, the trial and Logan's twelve answers, each question whole.

## What moved

**The pins**, by `gh api repos/<owner>/<name>/compare/<pin>...<default
branch>` for every pin in pins.json, on 2026-12-01:
- cft-fp256: `19de866`, 477 commits behind its main at `be0653b`;
- cft-rebound: `039e3c3`, 177 behind at `6137773`. A round 6 is running
  there, on branches of its own;
- HonestHarness: `b69ed76`, 27 behind at `e20f7ee`;
- muse-softfloat: `a2241fc`, 36 behind at `b78af18`, past its sealed
  `v1.0.0`;
- QRO-Crate: `8858978`, 20 behind at `4ddb35a`;
- the Mercenaries-Fan-Build organisation's mercs2-modkit, mercs2-wad-simulator
  and notes-on-the-released-game: 66, 3351 and 530 behind. They stay at their
  pins this round (decision 60);
- the other 15 pins: identical.

**New on the account**, public, by `gh repo list` against the 2026-10-31
snapshot's list. Each README was read at GitHub's main:
- **ML-AirHockey** (created 2026-11-26): "A small neural network that learns
  to play air hockey by neuroevolution", played in the browser, with a front
  door, `node tools/check.ts`, and a dated record of its training runs.
- **Portal-ML** (2026-11-26): "A 4-layer decoupled neuroevolutionary
  reasoning agent for Portal 1", with `python tools/check.py --control` and a
  CI workflow.
- **Undertone** (2026-11-21): "a small machine-learning model in FPGA fabric
  whose weights stay adaptable while it runs, on one AMD Alveo U50". Seven
  rounds, and its own docs/VALIDATION.md.
- **cft-debris** (2026-11-13): space-debris propagation held to HonestFramework
  and ParcelRound, its README naming rounds DEBRIS-A to DEBRIS-M, with their
  studies in `studies/`.
- **muse-softfloat-toy** (2026-11-04): a deterministic desk toy for a
  round-touch board, the RP2350 its target and proven so far on the RP2040,
  built on muse-softfloat's sealed `v1.0.0`, with docs/RECORD.md.
- **edsdk-bridge** (2026-12-02 UTC): Python bindings and a browser studio for
  Canon's EOS Digital SDK, with docs/VALIDATION.md and CI.
- **ProbeTab** (2026-11-15): Vernier's LabPro sensor interface in a browser
  tab, in its Phase 0.
- Leasehold (2026-11-09), Lemonade endpoints on rented AMD GPUs, was offered
  for the new thread and not chosen, so the site does not carry it this round.
- In the organisation: mercs2-debugger, blow-it-up-again-shipment and
  notes-on-reversing-just-cuase. They wait with the organisation's pins.

**The trial.** In a scratch worktree of main at `3c61c2c`, the lead moved the
five pins, added the seven, took a snapshot and rendered every page. The
ledger records it:
- pins.json must class three workflows anew: cft-rebound's `ci`, which is on
  its round-6 branches and not on main; muse-softfloat's "Library CI", renamed
  from "Library CI (Linux gate)"; and each new pin's;
- muse-softfloat's README now carries Markdown links inside the sentences the
  site quotes. That breaks the map's edge from softfloat-bootstrap to
  muse-softfloat, which refused every page that draws the map, and the
  Determinism thread's three quotes of it;
- cft-rebound's ledger gained one line above the dossier's cited headings, and
  its CLAUDE.md no longer reads "5 s warm" for `make check-quick`;
- every other page's quotes still match at the new pins. Whether each page is
  still the current truth there is a reading, and the round's subject.

## Logan's decisions (2026-12-01)

His twelve answers, by 19:57:31, each the option he chose in the words the
lead wrote for it. P0 writes them into SPEC.md as decisions 57 to 62:

57. **A fourth thread, Machine learning:** ML-AirHockey, Portal-ML and
    Undertone. Its own account page, its own lane on the map, and its own
    door. The spec's "three, not a project list" stands as the spec was given;
    this decision adds the fourth.
58. **Its door**, in his words: "bring a task, a budget and a test that can
    fail — and see how small a model learns it, with every run dated."
59. **The other new projects**, each a Map & Ledger row and a map node:
    cft-debris and muse-softfloat-toy in the Determinism lane, edsdk-bridge in
    the Film & photography lane, and ProbeTab in the Preservation lane, beside
    the Mercenaries2 work.
60. **The pins:** "All but the organisation's". cft-fp256, cft-rebound,
    HonestHarness, muse-softfloat and QRO-Crate move to their mains; the
    organisation's three wait for a later round.
61. **Dossiers:** none this round. muse-softfloat, whose dossier decision 48
    held until the hackathon closed, stays a row.
62. **Round 3's four choices**, settled now:
    - the dossiers' "Prove it wrong" lists keep their order, and their opening
      no longer says "Cheapest first", as decision 56 did for Verify;
    - Corrections' issue-1 row quotes the entry's first known limit, "the gate
      ran on the desktop, not on the box", read at cft-fp256's new pin, or says
      what a later entry ran instead;
    - the Determinism thread names `make verify-quick` and `make verify-gate`
      and leaves their costs to Verify;
    - Verify's cardstress item quotes cft-fp256's own line on what that stage
      runs, so it cannot be read as the card's nightly run.

What the round needs Logan's word on, besides this plan:
- **The shape below**, round 3's (decision 52): the lead's P0, Sonnet parcels,
  Haiku verifiers on planted copies, and the lead's own work on Haiku.
- **The push**, at his word, as in round 3.
- **The ledger's archive**, at the round's end.

## Rules carried into this round

Each is a standing rule, with where it was given.

- The full gate, `bash verify/run.sh --require-all` under the Python
  `.python-version` names, before every push, and run alone (CLAUDE.md:
  "Start here", and trap 19). A push to main deploys.
- Only main is ever pushed, never `git push --all` (trap 17).
- The shared core first, then a verifier on it, then the round (decision 18).
  The lead's seam commits, merges and records go past a verifier before main
  moves.
- Agents test what they can quickly, and hand large runs back to the lead.
  The large run is the full gate, which is the lead's.
- Only a regression or a wrong answer sends work back. Anything else merges as
  a recorded known limit, and a sentence that claims more than is true is
  restated at the merge.
- **Logan's words.** About and the front page are his approved words, every
  `stated()` figure is his statement or is labelled as drafted from his words,
  and the spec's choices are his. They change only at his word, except that a
  stated line a pin has overtaken may be replaced by a figure read from its
  source, recorded in the ledger. Decision 36, in his words: "Where a stated
  line of yours is overtaken, it may be replaced by a figure read from the
  source, recorded in the ledger; anything that needs new words of yours, or
  drops one of your spec's choices (such as a Corrections gap), comes to
  you."
- Logan's pronouns are he and his (trap 18). Anyone else is written by name
  unless their pronouns are stated.
- No published file holds an email address but `logan@loganw.dev` (trap 14),
  or the name Wally outside the Preservation thread's page (trap 16). No
  tracked file names a private repository the site does not read.
- Other repositories are read only at commits, through `git show`, never from
  their working trees, and no agent switches a branch in them (trap 1).
  Sessions are working in cft-fp256, in cft-rebound's round 6 and in other
  repositories. The seven new pins have no `dir`: the site reads them only
  from its own clones under `.cache/`, fetched with `LOGANW_FETCH=1`, never
  from the owner's clones (trap 9).
- **Round 3's lessons**, now rules of the round's ledger (its README):
  - a stamp is read from the clock in the command that writes it;
  - a line's last change is read with `git log -L` or `git blame`, not
    `git log -S`;
  - a planted-copy verifier's report is held out of the ledger until the last
    one has reported;
  - a report filed after it was sent is copied by command from the lead's
    exact copy, never retyped;
  - a verifier's later pass is scoped from the restate commit's own parent.
- **This round's own lesson, from its trial:** a worktree outside `<repos>`
  sets `LOGANW_REPOS`, or it reads the site's cache in place of the owner's
  clones. `.cache/` is not tracked, so a fresh worktree has none: the lead
  copies its own into each worktree it cuts, and every build there runs with
  `LOGANW_FETCH=1` too, so that no pin with no `dir` is skipped by name.

## The shape

1. **This plan goes past a verifier**, and the lead answers its findings in a
   new draft, which the verifier re-checks, before Logan approves it.
2. **P0, the lead's,** on the branch `round4`, then verifier-P0 on it.
3. **Wave 1: P1 to P5 in parallel, each designing first.** Each parcel reads
   its pages against the new pins, writes a design, and stops. The lead
   reviews the five designs, then makes one seam commit adding every new
   source path and numeral name the designs need. That commit goes past
   verifier-P0, scoped to it, and then each parcel gets "go" with its SHA.
4. **Each parcel's verifier** works on a copy of the parcel's work that may
   hold planted faults (below).
5. **Merges onto `round4`**, one at a time. Before each, the lead reads every
   author's file in the ledger; after each, the full gate, whose numbers and
   links stages read every page together and are the round's seam test; then
   the lead's restates.
6. **The verifiers' side notes** get a step of their own after the last
   merge. The lead then appends the round's entry to `docs/VALIDATION.md`.
7. **The integration verifier** on the lead's own work: its merges, made again
   from their parents with `git merge-tree`, its restates, its records.
8. **Main moves to `round4`'s tip** after the full gate and the integration
   verifier's READY, and is pushed at Logan's word. The lead checks the live
   deploy byte for byte.

## P0: the lead's

On `round4`, from `3c61c2c`. What P0 does:

- **pins.json:** the five pins moved (decision 60) and the seven added with no
  `dir` (decisions 57 and 59), each at its main. Every workflow the snapshot
  lists is classed: cft-rebound's `ci`, muse-softfloat's "Library CI", and
  each new pin's. The file keeps its own layout, one repository to a line.
- **The snapshot:** a new one taken with the new pins, and pins.json pointed at
  it by its exact name (trap 10).
- **The refusals**, fixed only as far as the build needs, each requoted to
  what its source says at the new pin:
  - muse-softfloat's four quotes (the map's edge and the Determinism
    thread's three), now that its README links inside them;
  - cft-rebound's dossier's line citations (123, 3638, 2705 and 3070 are 124,
    3639, 2706 and 3071), its CLAUDE.md cost for `make check-quick`, and
    whatever the build refuses after those.
  The parcels make the pages current; P0 makes them build. So P0 edits two
  pages that are parcels' afterwards, `thread_determinism.py` (P5's) and
  `work_cft_rebound.py` (P4's), only by those requotes, before either parcel
  starts.
- **Map & Ledger** (`site/pages/home.py`): a row for each of the seven, in its
  thread (decisions 57 and 59), each read from its own README at its pin: what
  it is, its state, when it was last verified, and the check a reader runs.
  A repository with no verifying workflow and no declared ledger form shows a
  dash, and says so.
- **The map** (`site/data/relations.json` and `site/mapgen.py`):
  - a fourth lane, MACHINE LEARNING, holding ML-AirHockey, Portal-ML and
    Undertone;
  - cft-debris and muse-softfloat-toy in DETERMINISM, edsdk-bridge in FILM &
    PHOTOGRAPHY, and ProbeTab in PRESERVATION;
  - each edge quoting a file of its own source repository at its pin, as every
    edge does. An edge is drawn only where a file says it.
  - Both layouts, wide and narrow, are re-laid for four lanes. The lead
    checks every label against every other and every marker in the browser,
    at desktop and phone width, as in round 3.
- **The dossiers' opening** (`site/pages/_dossier.py`,
  `prove_it_wrong_opening`): "Cheapest first;" goes, and the order stays
  (decision 62).
- **Work** lists the seven among the projects with no dossier. It reads
  Map & Ledger's rows, grouped by thread, so its code does not change.
- **The Record** reads every pinned repository's docs/VALIDATION.md: Undertone's
  and edsdk-bridge's join it. Each new heading must parse (trap 3), and the
  lead reads the rows they add.
- **The resume**, which is the lead's, is re-read at cft-fp256's new pin. Its
  nightly item dated the sweep by the data file's newest night, and took its
  totals from the ledger's last "Totals:" line. At the new pin those are two
  different nights: the date is night 32's, 2026-11-30, and the last
  "Totals:" line is night 10's, since the ledger stopped writing that line.
  Every quote still matched, and no gate saw it. P0 reads the totals from the
  data file's `totals`, beside its date. The printout keeps its two pages by
  one point (decision 55), so the lead measures the fit.
- **Method's** Muse count reads muse-softfloat's trailers at its new pin.
  Logan's statement there is unchanged.
- SPEC's decision 12, "Only three repositories keep a ledger", records what
  was true when it was decided. More keep one now, and the Record merges
  every pinned one; the decision's record is not rewritten.
- **SPEC.md:** decisions 57 to 62. Section 1, the spec as given, keeps its
  "three, not a project list"; decision 57 adds the fourth.

**verifier-P0** reads P0 against this plan and the tree, and picks its own
faults.

## Wave 1

Every parcel works in a worktree cut from `round4` at P0's tip. Its first
phase is a design, written in its ledger file, and then it stops. Each design
lists, page by page:
- every sentence or figure that the new pin makes stale or wrong, with the
  source line at the new pin that shows it;
- every new thing at the new pin that the page should say, with its source;
- every repository path its new labels would name that `build.SOURCE_PATHS`
  does not list, and every name with a numeral that
  `site/data/numeral_names.json` would need;
- any line of Logan's it finds overtaken, for the lead to take under
  decision 36 or to Logan.

On "go", it builds, rebuilds `public/` on its branch, runs the checks and its
controls (below), commits, and reports.

**The checks every parcel runs,** each in seconds: `python site/build.py`,
then its `--numbers`, `--links`, `--local-only`, `--check` and
`--verify-facts` modes, with `LOGANW_REPOS` and `LOGANW_FETCH=1` set, in a
worktree the lead cut with its `.cache/` copied in. `--verify-facts` must
skip no fact by name. The full gate is the lead's.

**The controls every parcel runs**, each built in a copy under its scratch
directory, never in its worktree, with its output reported:
- a figure on one of its pages typed by hand where a fact was: the numbers
  stage refuses it by name;
- a label on one of its pages naming a path `build.SOURCE_PATHS` does not
  list: the numbers stage refuses it;
- one of its new `prose()` patterns given its source's old words: the build
  refuses it by name.

**What no gate holds, stated as a limit:** whether a sentence is the current
truth at the pin, rather than only true at it, and whether the words around a
quote say only what the quote says. Every plant of round 3 was of the second
kind, and one passed. Each parcel's verifier reads every sentence on its pages
against the newest entries at the pin, and that reading is how the property is
held.

### P1: cft-fp256's dossier

- **Owns:** `site/pages/work_cft_fp256.py`.
- **What moved:** 477 commits, dated 2026-11-02 to 2026-12-01. Among them the
  nightly campaign's later nights, issue 1's follow-ups, and what the record
  says of sin, cos and tan, the profile, and the budgets that round 3 left
  with Logan.
- **The sections:** Verified's rows and "Last verified"; the nightly sweep
  through the data file's newest night; Kept failures; Test it; and Prove it
  wrong, whose opening P0 changes.
- **Logan's, and staying:** every `stated()` line the dossier prints.
- **The trap:** a section still true at the new pin but no longer the current
  truth, a Verified list that stops short of the newest verification, and a
  nightly figure given as today's.
- **Its own control, besides the three:** a nightly figure read at the old
  pin's newest night is refused, or shown to differ, by name.

### P2: Verify and Corrections

- **Owns:** `site/pages/verify.py` and `site/pages/corrections.py`.
- **Verify:** each check's cost, where and when its source says, at the new
  pin; the browser replay's module and its stale period; what the gates do not
  reach; and the cardstress item's clause (decision 62).
- **Corrections:** issue 1's row with the entry's first known limit, or what a
  later entry ran instead (decision 62); the row's other cells read again at
  the new pin; and "Where I'd attack first" read again for a gap the record now
  closes or names.
- **Logan's, and staying:** the rules of engagement, the gaps' names, the
  signature row and its "pending".
- **The trap:** a limit quoted as standing that a later entry closed, and a
  cost given with no where or when.
- **Its own control, besides the three:** issue 1's limit, read from an entry
  other than issue 1's, is refused by name.

### P3: the Machine learning thread

- **Owns:** a new page module, `site/pages/thread_machine_learning.py`
  (`thread-machine-learning.html`); `site/pages/threads.py`, whose list,
  description and door check name three threads now; and the fourth entry in
  `site/pages/propose.py`'s `DOORS`, which prints each thread's door. All three
  must land together, since the page's door is printed in two places.
- **The account:** where the three projects came from, in their own READMEs'
  and records' words at their pins: ML-AirHockey's neuroevolution, Portal-ML's
  layered agent, and Undertone's learner in fabric. It is drawn from the
  repositories, as the other three threads' accounts are, and says no more
  than they do.
- **The map slice:** the MACHINE LEARNING lane, as the other thread pages draw
  theirs.
- **The door:** decision 58, printed as Logan's statement of 2026-12-01.
- **The trap:** a claim about a model that its record does not hold, such as a
  win rate, a size or an accuracy given without the run that measured it, or
  given as current when the record dates it.
- **Its own control, besides the three:** the door, retyped by a word, is
  refused by name. It lives in the new module's own `controls()`, beside
  `propose.py`'s check of the Determinism door. P3 also restates any comment
  in `propose.py` that counts the doors, such as `door_method`'s "fourth".

### P4: cft-rebound's dossier

- **Owns:** `site/pages/work_cft_rebound.py`.
- **What moved:** 177 commits to `6137773`, on its main. A round 6 runs on its
  own branches, which the dossier does not read.
- **The sections:** every section against the record at the new pin, after
  P0's requotes.
- **Logan's, and staying:** every `stated()` line the dossier prints.
- **The trap:** a section that describes the round-6 work from its branches
  rather than from main, and a line citation that lands on another heading.
- **Its own control, besides the three:** a citation one line off is refused
  by name.

### P5: the three threads' new projects

- **Owns:** `site/pages/thread_determinism.py`, `site/pages/thread_film.py`
  and `site/pages/thread_preservation.py`.
- **Determinism:** cft-debris and muse-softfloat-toy, in their own words at
  their pins; HonestHarness, QRO-Crate and muse-softfloat read again at their
  new pins; and `make verify-quick` and `make verify-gate` named without their
  costs (decision 62).
- **Film & photography:** edsdk-bridge, beside CanonBracketTool's line.
- **Preservation:** ProbeTab, beside the Mercenaries2 work, under the thread's
  "dead things".
- **Logan's, and staying:** each thread's door, and the Preservation thread's
  credits as Logan stated them.
- **The trap:** a new project's sentence that claims a link to the thread its
  sources do not make. The lane is Logan's choice; the words are the
  repositories'.
- **Its own control, besides the three:** a new project's quote given its
  README's old words is refused by name.

### What no parcel touches

The seams and the shared pages are the lead's: `site/facts.py`,
`site/render.py`, `site/build.py`, `site/mapgen.py`, `site/printout.py`,
`site/snapshot_github.py`, `site/style.css`, `site/data/`, `pins.json`,
`sources/`, `verify/`, `site/pages/home.py`, `site/pages/work.py`,
`site/pages/record.py`, `site/pages/resume.py`, `site/pages/_dossier.py`,
`site/pages/_settled.py`, `site/pages/_p5.py`, `site/pages/front.py`,
`site/pages/about.py`, `site/pages/method.py`, `site/pages/propose.py`, the
other dossiers, and every document (README, CLAUDE.md, `docs/`), but for
`site/pages/threads.py` and `propose.py`'s fourth door, which are P3's. A
stylesheet a parcel
needs is a new file of its own under `site/styles/`. `public/` is generated:
parcels rebuild it on their branches, and at each merge the lead rebuilds it
rather than merging its text.

## Planted faults

Planted faults stay light (decision 20), and are kept from being found by
anything but reading, as in round 3:

- **The copy.** One commit, whose parent is the parcel's own commit's parent
  and whose tree is the parcel's plus two plants, with `public/` rebuilt from
  it. It carries the parcel's own message, author and dates, and sits on a
  branch of its own, never on `round4` (`tools/make_plant.py` in the ledger,
  which refuses `round4`, `main` and any branch that already exists). The
  lead runs the full gate on it before dispatch, and every stage must pass.
- **The plants** are faults of the kind the gates cannot read: a sentence that
  claims more than its source at the pin, a quote that is true at the pin but
  overtaken by a newer entry, a caption that names the wrong source.
- **The clone.** The verifier works in a clone of its own, under its scratch
  directory, which holds only `round4`'s history and the planted commit, with
  its origin removed. Every other branch and worktree of loganw.dev is out of
  bounds until it has reported.
- **The design.** A planted-copy verifier reads the parcel's ledger file only
  after it reports.
- **The key.** Its SHA-256 goes in the lead's ledger file before that verifier
  is dispatched, and the key itself after the last planted-copy verifier has
  reported. The plants never reach `round4`: the lead merges the parcel's own
  commit, by its SHA. The plant branches are local, are never pushed, and are
  deleted at the round's end, after a bundle of them is kept with the ledger.

## The metrics

As in round 3. Each dispatch and report goes in the lead's ledger file, with
the runtime's own figures, its "tokens" recorded as the context at the run's
end. `tools/round_metrics.py` in the ledger, round 2's script with this
round's prefix, "R4 ", reads the transcripts at the round's end, the lead's
own session from the request at 19:41:32 -0700, which the script takes in UTC
as 2026-12-02T02:41:32Z. Its table goes in the round's entry
in `docs/VALIDATION.md`, beside the wall clock and the planted-fault yield. It
counts the agents described "R4 " in the lead's own subagent folder, so a
parcel's own subagents are not counted (each brief asks a parcel to say in its
file when it spawns one).

## Time and cost (an estimate, not a measurement)

- The plan's verification and P0's, about two hours, the map's fourth lane
  most of it. Wave 1's designs, about half an hour; the builds, about an hour
  and a half; their verifiers, about an hour. The merges, the integration
  verifier and the push, about two hours. Most of a day of wall clock in all.
- The cost is read from the transcripts afterwards, never estimated in the
  record.

## What READY means

READY is "a gate, or a stated limit": every property of the work is held by a
gate the verifier has watched fail on a fault it picked itself, or is stated
as a limit where the claim is made, and the verifier's own evading fault lands
inside that limit. "Found nothing" is an acceptable answer.

Each verifier has up to three passes, a re-check scoped to the diff since its
previous pass. If a third pass still finds a wrong answer, the lead records it
and asks Logan before going on. The lead checks every Haiku finding against
the records before acting on it (decision 35).

## The ledger

At `<repos>/loganw-dev-r4-ledger/`, outside every repository. Its README
holds the rules: round 3's, with round 3's lessons added. Everything in it may
be published, so it holds no absolute path, no secret, and no address but the
contact. Whether it is archived in this repository, as rounds 2's and 3's
were, is Logan's to say at the round's end.
