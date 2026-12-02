# Validation ledger

This file records every run that established something, in the order it
happened. A figure here is a fact about the run that produced it, on the date
given. It is never updated to match a later measurement; a later run gets a
later entry, and a correction is a new entry naming the old one. Failures stay
in, including the ones caused by whoever wrote this file. A ledger of
successes would be a brochure.

This file is not a description of how the site works; that's
[README.md](../README.md). It's not a list of what's true now either; that's
the site, generated from pins.json. It is the evidence those two cite.

---

## 2026-09-29 - the spec measured against the repositories it describes

Logan pasted a build spec for the site and asked for the site to adhere to
HonestFramework. Before any build, the spec's premises were checked against
the repositories. That applies ParcelRound's rule to read the requester's
code rather than its list of asks, to Logan's own spec. The results are in
[SPEC.md](SPEC.md) section 3. The runs:

- `git log --format=%ad --date=short | sort | head -1` in each local clone
  gives each repository's first commit. PrettyCloud 2026-07-15;
  atlas-darkroom 07-27; atlas-film 07-27; atlas-optical 07-30; atlas-engine
  08-22; cft-fp256 08-28; cft-rebound 09-09; ParcelRound 09-11;
  HonestFramework 09-12; Quantum-Film 09-25. For repositories not cloned,
  `gh api .../commits`: CanonBracketTool 2025-11-04, Microscope-Stacker
  2025-11-06. atlas-film's and atlas-optical's READMEs each state they were
  split out of atlas-darkroom with its history on 2026-08-28. Extraction
  rewrote their hashes, so their root commits don't match the darkroom's.
- `gh repo list loganw234` found 45 repositories: 35 public and 10 private.
  Among the private ones are atlas-darkroom, atlas-optical, StoryDocs and
  binary-sites.
- Across every local clone, the Co-Authored-By trailers name Gemini once, on
  Mercenaries2 `d66f97a`, alongside Claude.
- `git grep -E '1 ?: ?24'` across every repository found no source for "1:24".
  None of the matches is a ratio. ParcelRound's are clock times ("11:24"),
  cft-fp256's are register bit ranges (`[31:24]`) and libming's is a
  timestamp. Quantum-Film's and notes-on-the-released-game's are in JSON data:
  roll records and a debugger database. The one measurement of the ratio is in
  ParcelRound CASE-STUDY-2, lines 35 and 532: 1 h 38 min human-active against
  23 h 40 min API time.
- Of every repository, only three keep a `docs/VALIDATION.md`: cft-fp256
  (152 headings), cft-rebound (37: 24 dated, 13 numbered) and Quantum-Film
  (19).

### What the lead got wrong along the way

- `git rev-parse --short HEAD origin/main` failed with "Needed a single
  revision". The fault was the command (`--short` takes one revision), not
  the repository.
- A `grep -m4` for Quantum-Film's "14 of 14" stopped at four matches, and was
  nearly read as "not found". Run again without the cap, it still found no
  "14 of 14". The 14 comes from ParcelRound's case study and from the runner's
  own stage count.
- A "runner/Makefile" column in the method-signals table counted the
  mod-build Makefiles in the Mercenaries 2 repositories as gates. It was
  dropped before it was used.
- The figure "21 of 46" agent commits for Merc2Reborn, given to Logan
  earlier that day, counted trailer lines. The commit count is 20. See the
  next entry but one.

## 2026-09-29 - design experiments A to E, and the one chosen

`design/experiments/build.py` renders one Home page in four directions. Each
figure is read at 13 pinned commits and from a GitHub snapshot. A fifth
direction, E, is the combination Logan chose: "D looks good, but the color
scheme of A (the blue), and the font and header choice of B". Later: "E looks
good as it is".

- `python build.py --check`: 10 files exactly what the pins render.
- `python build.py --control`: both plants were caught. A stale ABI was found
  in page A, at line 122. With cft-fp256 re-pinned to `644ee2d`, the build
  refused, naming cft-fp256.
- A stale ABI planted by hand in a written page made `--check` exit 1, and 0
  again after a rebuild.
- A to D hash-identical (`sha256sum -c`) before and after the change that
  made E's source paths break only at `/`.
- At 375 px wide, run in iframes in the browser pane:
  - no page scrolls sideways, whether the width reads 375 or 360 (360 when
    the frame shows a scrollbar);
  - a planted 600 px element was caught, at scrollWidth 616.

  The first run of that control read `scrollWidth` after its frame had been
  removed, got 0, and could not fail. It was run again with the reading taken
  first, and caught the plant.

## 2026-09-29 - the shared core (P0): pins, facts, the Home page, the gate

The site's generator, built so that every figure it prints is read at a pin
and logged.

### Measured

- `python site/snapshot_github.py` took `sources/github-2026-09-29.json`:
  - 45 repositories captured, and 43 recorded (see "Found, and fixed");
  - 7 read only through the API;
  - CI runs for the four repositories that declare a test workflow:
    atlas-engine 24, atlas-film 2, cft-fp256 470, mercs2-lua-essentials 82.
- The fonts: 8 files, 512,869 bytes, fetched at Logan's word
  (`site/fonts/SOURCES.txt`, with each file's sha256). The browser pane's
  network log for the built page showed three font requests, all local: the
  three Latin files, 310,304 bytes. Nothing was fetched from another host.
- `python site/build.py`: 17 files, 15 pins, 144 figures in `facts.json`.
  - The first build took 76 s. Memoising git reads per pin, and one
    `rev-list` for ancestry, brought it to 4.0 s.
  - `facts.json` was byte-identical before and after that change: 144 figures
    each time.
- The ledger parser refused, by name, twice on its first builds:
  - cft-fp256 `docs/VALIDATION.md:678`, a heading dated in brackets at its
    end;
  - cft-rebound `docs/VALIDATION.md:2705`, a numbered entry with no date
    anywhere; entries 30 to 33 all lack one.

  Both are now rules (`site/facts.py`, `entries()`). A numbered entry is dated
  by the commit that wrote its heading.
- `bash verify/run.sh --require-all` (run `20260929-145924`, before the first
  commit): 7 passed, 0 failed, 0 skipped. `VERDICT: PASS, nothing skipped`.
  - `build`: 17 files exactly what the pins render.
  - `facts`: 139 figures read again and the same, 0 different, 0 skipped,
    5 stated.
  - `controls`: 7 planted faults, each caught by name.
  - `runner-control` failed, as it must.
- The runner's own control was watched failing. With `check_links` sabotaged
  in a copy of the tree, `runner-control` reported "NEGATIVE CONTROL DID NOT
  FAIL" and the run failed.
- With no clones reachable, `build` skipped by name, and `--require-all`
  turned that into a failure.

### Found, and fixed, on the way

- The first no-clones run printed "1 skipped" over 118 figures skipped inside
  the passing `facts` stage. The VERDICT line now counts figures skipped
  inside passing stages.
- **Correction to the entry two above:** Merc2Reborn has 20 commits carrying
  an agent trailer, of 46. `d66f97a` carries two trailers (Claude and Gemini),
  which is how a count of trailer lines reached 21.
- nextpnr-xilinx showed 45 of 3397 agent-written commits. That count is true,
  but it describes the fork's parent's history. A fork now gets a dash, and
  the reason.
- **Both snapshots named private repositories the site never reads,** with
  their descriptions, in files that were about to become public. This was
  found while reviewing the first commit's staged files. Both snapshots were
  filtered in place, and both scripts now filter when they capture. A
  snapshot records every public repository, and a private one only if it is
  read.
  - Two private repositories were dropped from the site's snapshot, and eight
    from the experiments'.
  - Afterwards, `grep` found neither unrelated name in any file.
  - The experiments' `--check` still passed, and so did
    `verify/run.sh --require-all` (run `20260929-150827`, 7 of 7).
- A control written for the documents check first invented its own finding,
  because the check it controlled could not see the planted file. It was
  rewritten to call the same function that `--docs` uses on README.md and
  CLAUDE.md, and caught its plant.

### Not done, and why

- **The map on a phone.** It opens on its sparse 2025 stretch. That is
  parcel P2's job ([ROUND1.md](ROUND1.md)).
- **The other eight pages and the plain-text twins.** They are the round's.
- **The site's own watched-fail gate against its sources.** The spec asks
  that a stale number planted in a source record turn the build red. The
  `stale-pin` control re-pins cft-fp256 to its first commit and requires a
  refusal. It does not edit a source repository, and never will: those
  repositories are read, never written.

## 2026-09-29 - a correction: the trailer count is a lower bound, not a measure of AI use; and where StoryDocs came from

**What the lead got wrong.** The first measurement of the day counted
Claude and Gemini Co-Authored-By trailers per repository:
CanonBracketTool 0 of 9, Microscope-Stacker 0 of 7, and 83% to 100% from
PrettyCloud on. The lead read those counts as a measure of how much of each
project an agent had done. On that reading it:

- scoped the biography to "From PrettyCloud on";
- called the spec's "agents write the lines" false for the two earliest
  projects;
- greyed those projects out on the map.

Logan's correction: "basically every project was entirely AI driven, the
commit co author line simply wasn't always there. So the counts are honest,
but the overall work is basically entirely AI." A trailer count measures
the trailers. Reading it as the work was a domain error, the same kind
ParcelRound's round 4 found in its verifiers' figures.

**Changed on branch `p0.1`:**

- The biography: "AI agents have written essentially all of the code in
  these projects", stated.
- The Home column is renamed "agent-credited". Its caption calls the count a
  lower bound and gives Logan's word, stated.
- The map no longer greys out any node by its trailer count, and its legend
  entry is gone.
- `docs/SPEC.md`: decision 23, the corrected row in section 3, and the
  definition in section 4.

**StoryDocs** (decision 22). Logan: it "came from the darkroom project, its
'art books' were the basis of the system", and it has touched most of the
projects. Its README at `673148c` agrees: the book side was "taken out of
atlas-darkroom", and the paper side is "a hybrid of a research paper and
that book's idiom". Its `projects/` directories at that pin are atlas-engine,
atlas-film, atlas-optical, cft-fp256, method, prettycloud and quantum-film.
Its first commit is 2026-09-20. Its place on the map, and edges derived from
those directories, are parcel P2's work.

### Measured

`python site/build.py` published 17 files, now holding 131 figures:

- 14 figures fewer, because the map no longer reads each node's trailer
  count;
- 1 more, Logan's stated sentence.

`bash verify/run.sh --require-all` passed, with nothing skipped.

## 2026-09-29 - P0.1: verifier-P0's report on the shared core, and what each finding changed

verifier-P0 checked `2c02ffe` and reported **NOT READY**. Only two properties
were held by a gate it had watched fail: the drift gate, and `--verify-facts`
for figures read at a pin. For every other claim it built a fault that passed
all 7 stages of that runner. Every finding is accepted.

**Fixed with a gate**, each watched failing in `--control`:

- **The figures.**
  - `fig()` now prints a figure only if it is exactly what its fact returned
    (`facts.logged`), and marks it with its fact's id.
  - A new `numbers` stage refuses:
    - a numeral on a page outside a mark;
    - a mark whose text or source label isn't its own fact's;
    - a figure span with no id;
    - the number words it lists.
  - The stamp's page count, the footer's pins and "private" markers, and the
    map's dates and markers are now facts.
- **Paraphrases.** The page prints the source's words beside the paraphrase.
  A display carrying a numeral its source lacks is refused, and so is a
  pattern that matches more than once.
- **"Last verified".** Every workflow of every pin is classed, and the build
  refuses an unclassed one. Ledger passes are declared as named forms.
  cft-fp256 now counts CI only: its ledger's last `VERDICT: PASS` was a
  2-stage `--only` run. CI times are converted to the pinned commit's
  author's calendar.
- **Open regressions.** A control plants a failure, a timed_out and a
  startup_failure, each shown as open, and a cancelled and an
  action_required run, each passed over.
- **Pins.** The snapshot records the SHA GitHub gives for each pin. The
  build refuses a pin the snapshot didn't look up, one GitHub doesn't have,
  or one a local directory resolves differently.
  - atlas-darkroom's pin `6a33735` existed only in Logan's clone: one commit
    on top of GitHub's `c1b9b6e`, "the fp256 overlap, brought current". It is
    re-pinned to `c1b9b6e`.
- **Manifest.** A `manifest` stage, which CI runs, holds `public/` to its
  MANIFEST file for file. It also holds pins.json and the snapshot to the
  hashes MANIFEST now records.
- **Local-only.** An allowlist of elements and attributes replaces the list
  of refused loads, and every page carries a Content-Security-Policy. CSS
  `url()` is read in any case, and CSS escapes and `@import` are refused.
- **Links.** A link must name a published file exactly, and its `#anchor`
  must exist.
- **Documents.** No document states the stage count. `--docs` refuses a
  count in any form, including inside fences. It also checks links with
  titles, reference links, raw anchors and heading anchors.
- **The runner.**
  - `--require-all` refuses `--only` and `--skip`, and `--resume` refuses a
    dirty tree.
  - The runner's control must print `CAUGHT:`.
  - A skip inside any stage fails under `--require-all`, and the count
    survives a resume.
  - With `--only`, the verdict names the selection.
- **Privacy.** A `privacy` stage runs on the desktop, with Logan's `gh`
  login. It looks for any private repository the site doesn't read in every
  tracked or new file, every commit message and every branch name, and
  prints places, never names.
- **Statements.** `stated()` takes who and when, with no default.
  - "A revision-7 round is under way off main" is tied to cft-fp256 at
    `77b8440`, and refuses the build once that pin moves.
  - The biography is labelled as drafted from Logan's words and not yet
    approved, until Logan approves it (decision 14).
- **The ledger parser.** A heading inside a code fence is not an entry.

**Stated as limits**, in `facts.py`, the README and CLAUDE.md:

- The numbers stage sees number words only from its list, not "one" or
  ordinals.
- A paraphrase's meaning is not checked.
- A snapshot figure is re-read from the committed snapshot, not from GitHub
  today.
- A numbered ledger heading that was retitled is dated at its retitling.
- A hand edit that also rewrites MANIFEST passes CI; only the desktop's
  `build` stage sees it.
- The privacy stage sees names, not descriptions.

**Corrected claims:**

- SPEC section 3's Preservation row: two people besides Logan, not three
  ("Rebase" is Headless Rebase's own account). The organisation has 12
  public repositories, of which the site pins 4.
- The ledger caption, the footer, the README, CLAUDE.md, and the runner's
  header and stage descriptions.
- The map's caption now names the UTC dates. Its family is "mercs2
  repositories": it includes a fork and a wiki, so "tools" was wrong. Its
  axis end is derived, and its two bare-name edges now quote a sentence.
- The prints' caption.

### The lead's own errors in this work

- **The snapshot pointer.** The lead pointed `pins.json` at a new snapshot
  with `ls | sort | tail -1`. `-1554.json` sorts before `.json`, so it
  picked the morning's file. Now CLAUDE.md trap 10.
- **The first `--control` run.** It reported one control not failing. That
  label plant had replaced nothing, because the label is wrapped in a link.
  All twelve docs controls reported caught, but on the real CLAUDE.md's
  `7 stages`, not on their plants. Every plant now counts as a failed
  control when it plants nothing, or when its base already fails. Each
  control must name its own plant.
- **The prints caption.** The first fix named `ec65c44`, the last commit to
  touch the prints *folder*. That commit wrote another file there. Reading
  the rendered page caught it. Each print's own last commit is read now, and
  the caption refuses if the three disagree. It shows `e7935ef`, which is
  what verifier-P0 measured.

### Measured

- **Build.** `python site/build.py` published 17 files, with 178 figures in
  facts.json. `--numbers` found 270 marks, each tied to its own fact.
- **Changes to published figures.**
  - atlas-darkroom, atlas-optical and binary-sites showed a dash for last
    verified; they now show a date, because their test workflows are now
    classed.
  - cft-rebound moved from 2026-09-13 to 2026-09-14 (entries 36 and 37).
  - mercs2-lua-essentials moved from 2026-08-05 to 2026-08-04: its run was
    created at 19:21 -0700, three seconds after its pinned commit.
  - The new agent-credit rule changed no count. atlas-darkroom went from
    1006/1157 to 1005/1156 because of its re-pin; the dropped local commit
    was agent-credited.
- **Ledger entries.** Still 152, 37 and 19 at the pins.
- **Gate.** `bash verify/run.sh --require-all` ran 10 stages, all passing,
  with nothing skipped, in 52 s. `--control` caught 65 of 65.
- **Build time.** The build takes 12 to 14 s against 4 s at P0. The code is
  not the cause: a bare `git rev-parse` took 0.68 s here this hour, and the
  build makes about 97 git calls.

## 2026-09-29 - P0.1, continued: text in CSS generated content

Before sending P0.1 back to verifier-P0, the lead looked for a way past the
numbers stage. It found one: a stylesheet's `content:` puts text in front of
a reader, and no check of the HTML reads it. A rule like
`.stamp::after{content:" 3397 tests"}` would have printed a typed figure
past every stage.

The numbers stage now reads generated content in every published
stylesheet, holding it to the same rule as a page's loose text. It refuses
`counter()` and `attr()` there, since the text they print comes from no fact.
Both are planted in `--control`, and both are caught. The count is now 67 of
67.

A new stated limit, in the README: an image is checked only as the bytes its
pin gives. What it shows is not read.

## 2026-09-29 - P0.1, continued: two more ways past the numbers stage, closed while the verifier re-checks

The lead found two more ways past its own numbers stage after sending P0.1
to verifier-P0:

- **A figure behind a sign.** A numeral counted only if its word started
  with a digit or one of six prefixes, so `$5` or `=5` passed. Now any run
  of digits counts unless a letter or an underscore comes before it, so a
  name such as cft-fp256 or Mercenaries2 is still not a figure. A name
  caught anyway, like "UTF-8", goes in a page's `NUMERAL_NAMES`.
- **The tick exemption.** A month label was allowed in any element classed
  `tick`, so `<span class="tick">Sep 2026</span>` could state a date in
  prose. Now only SVG text of that class, inside an `svg`, is exempt.

Both are planted in `--control` and caught, which makes 69 of 69. The page
itself still passes: 270 marks, and no numeral outside one.

## 2026-09-29 - P0.2: verifier-P0's first five findings on bc2ffbc, fixed while it finishes

verifier-P0's re-check logged five ways past the new gates at 17:15:17, each
passing all 10 stages. It also found CLAUDE.md trap 9 false. These fixes are
on branch `p0.2`, cut from `bc2ffbc`, so that `p0.1` stays still while it
works.

- **Duplicate attributes.** A browser keeps the first of two same-named
  attributes, and the checks' `dict()` kept the last. So a page ran under a
  policy the check never read. Both local-only and numbers now refuse a
  repeated attribute, and numbers reads every alt, title and aria-label
  value.
- **Stylesheet text.** Every string in a stylesheet is now held to the
  numbers rule, which covers `quotes`, `list-style-type` and generated
  content. `counter-reset`, `counter-set`, `counter-increment` and
  `@counter-style` are refused, since they print numbers without a string.
- **Number words in a paraphrase.** A display may not add a number word its
  source lacks, as it already could not add a digit.
- **Allowed names.** A page module can no longer allow names; one that
  defines `NUMERAL_NAMES` is refused. Allowed names live in
  `site/data/numeral_names.json`, which is the lead's. Each must appear in
  some fact's text, and the numbers stage prints each one it allowed.
- **Published types.** An asset must be a `.png`, `.jpg` or `.webp` under
  `assets/`, and must be that type by its bytes. local-only refuses any
  published file that is not a page, text, JSON, image or font of its
  claimed type, apart from BUILD and MANIFEST.
- **CLAUDE.md trap 9**, rewritten: no page reads the organisation's pins
  yet, so nothing needs the fetch.

Three more, found by the lead reading its own gates:

- A `<meta name="twitter:description">` would put a card's text before
  readers unchecked. Only the site's own four meta tags are allowed now.
- `fonts/SOURCES.txt` publishes typed sizes, hashes and a total. The
  manifest stage now checks each against the fonts' bytes.
- The privacy stage reads a name wrapped at one of its own hyphens as one
  word.

Each is planted in `--control` and caught, 87 of 87.
`bash verify/run.sh --require-all` on this tree passed 10 of 10, with
nothing skipped.

## 2026-09-29 - the biography approved

Logan, 2026-09-29: "Biography is good, once the verifier finishes you are
clear to begin".

- **The biography.** Home's biography is the lead's draft, built from the
  spec's own words. Its label no longer calls it a draft. It now reads
  "stated by Logan, 2026-09-29". SPEC decision 14 records the approval in
  Logan's words.
- **The round.** Once verifier-P0 reports READY, the lead may:
  - merge;
  - create the public repository;
  - push, which deploys (decision 7);
  - begin the round.

  Logan gave this clearance in the same message.

## 2026-09-29 - the workflow's actions, moved to their current majors before the first push

Read from each action's GitHub releases, 2026-09-29:

| action | was | now |
|---|---|---|
| actions/checkout | v4 | v7 |
| actions/setup-python | v5 | v7 |
| actions/upload-pages-artifact | v3 | v5 |
| actions/deploy-pages | v4 | v5 |

The old majors ran on Node 20; checkout v5 and setup-python v6 moved to
Node 24. The breaking changes in between don't touch this site:

- upload-pages-artifact v4 leaves dotfiles out, and `public/` has none;
- setup-python v7 removed the `pip-install` input, which this workflow never
  used, and Python versions past their end of life. 3.12 is not one of them.

The first push tests the deploy job itself; nothing here can run it locally.

## 2026-09-29 - verifier-P0 on bc2ffbc: NOT READY; the rest of its findings, fixed on p0.2

verifier-P0's re-check of `p0.1` at `bc2ffbc` came back **NOT READY**.

**Held by gates it watched fail:**

- open regressions;
- drift and manifest;
- the runner;
- CI.

**Beyond the five findings fixed in the P0.2 entry above, still open:**

- **The "newest" rule.** Making `last_verified` take the *oldest* pass
  changed four dates on Home, and every stage passed.
- **The ledger parser.** A fence left open, or 4 backticks closed by 3,
  dropped every later heading without a word.
- **MANIFEST.** Its header said the source lines hash what the build read
  besides the pins. They hashed only pins.json and the snapshot.
- **Pins.** The rule that GitHub has each pin was only the snapshot's word.
  A local-only pin plus a hand-edited snapshot passed everything, and SPEC
  section 4 stated the rule as absolute.
- **Assets.** An asset named with `../` wrote outside `public/`.
- **Docs.** The stage-count rule missed "Stages: 10.", "The stage count is
  10.", "a dozen stages", "ten separate, independent stages" and "10 (ten)
  stages". VALIDATION.md's links were never checked, and a raw `<img src>`
  to a missing file passed.
- **Privacy.** The search skipped any file with a NUL byte, so UTF-16 went
  unread. It never read earlier commits, which a push would publish.
- **False claims:**
  - CLAUDE.md trap 13 ("in any form");
  - "refuses any numeral", in the README, CLAUDE.md and facts.py;
  - the footer ("every figure ... names where it was read", while its own
    pins print without a label);
  - Home's fourth check, which said "a figure from a private repository is
    skipped by name", while private snapshot figures are re-read.

**Fixed on `p0.2`:**

- **The "newest" rule.**
  - A control plants a newer passing run for atlas-film.
  - For each ledger, a control finds the newest pass a second way, by
    walking the entries from the newest back, and compares it with the
    page.
- **The ledger parser.**
  - It refuses an unclosed fence, and a heading underlined with dashes.
  - It reads a heading indented up to three spaces, or with a tab after its
    marks, as CommonMark does.
  - At the pins, none of the three ledgers has any of these shapes.
- **MANIFEST** now hashes every file under `site/`, and `--manifest` checks
  each against the checkout. So in CI, a code change that was never rebuilt
  into `public/` fails too. The header now says exactly what the source
  lines hash.
- **A new `github` stage** asks GitHub itself about every pin, with Logan's
  login, on the desktop. In CI it is skipped by name, and `facts` fetches
  each public pin from GitHub. SPEC section 4 now names all three ways the
  rule is held.
- **Writing.** `write()` refuses any published path that climbs out of
  `public/`.
- **Docs.** The stage-count rule now matches a count close to "stages" on
  either side, and near "stage count" and "number of stages". "stage 2", an
  index, is not a count. Links are checked in every document, the ledger
  included, and raw `<img src>` links are read.
- **Privacy.** The search reads every file as bytes: UTF-16 by its
  byte-order mark or its NUL pattern, and the name as UTF-8 or UTF-16 in any
  other binary file. It also reads every blob reachable from any ref.
- **The claims.** Each is reworded.
  - The numerals limit is stated in the README, CLAUDE.md and facts.py:
    digits straight after a letter are read as a name, so "x3397" would
    pass.
  - Trap 13 names its rule.
  - The footer says what it labels, and what facts.json lists.
  - The fourth check says what is skipped and what is only listed.

**Correction to the P0.1 entry.** It credited cft-rebound's move to
2026-09-14 to "entries 36 and 37". Only entry 36 matches a declared pass
form: `hw/verify-image.sh` 8 of 8 PASS, and `device-test` 813 checks 0
failed. Entry 37's "60 rows, 0 failures" is a benchmark table, which no
declared form matches. The date is right, and so is its source.

**binary-sites, measured.** Its `build` workflow is classed as verifying.
Its Chromium smoke test exits 0 when the runner has no Chromium. The run at
the pinned commit, `35645956458`, ran the test: its log prints "ok" for all
four sites. So the pass Home shows included the browser check. The
skip-and-exit-0 is a weakness in binary-sites' own gate. It is reported to
Logan, and the site doesn't paper over it.

**The count.** `--control` caught 109 of 109. The runner now has one more
stage, `github`.

## 2026-09-29 - verifier-P0 on p0.2 at 3743c52: NOT READY on four small gaps; fixed

verifier-P0 re-checked `p0.2` at `3743c52`: 11 of 11 passed, and controls
caught 109. It held these by faults it chose:

- the newest rule, both ways;
- the manifest, including a stylesheet built into `public/` that existed
  only untracked;
- a local-only pin vouched for by a hand-edited snapshot, caught by the
  `github` stage;
- local-only;
- docs.

Four gaps passed every stage:

1. **Ancestry.** Removing the check that a run is on the pinned commit or an
   ancestor of it changed nothing at these pins, and no control planted a
   run outside the pin's history.
2. **A single dash.** A heading underlined with one dash was dropped without
   a word. The rule matched two dashes or more, and the docstring promised a
   refusal.
3. **Privacy.** The search missed a name that appeared only as a path, in an
   annotated tag's message, or in a compressed PNG text chunk.
4. **The footer.** It said every figure above it names where it was read.
   Four of the map's figures had no source anywhere on the page: the
   snapshot date, two "private" markers and "refesl.live".

**Fixed:**

1. A control plants a newer run on a commit outside atlas-film's history,
   once passing and once failing. Neither may change last verified or the
   open column.
2. The parser refuses:
   - an underline of one dash or more;
   - a heading inside a quote or a list item;
   - an HTML `<h2>`.

   A rule after a closed fence is still read as a rule. On the desktop, a
   control reads every ledger a second way, with markdown-it-py's CommonMark
   parser, and compares counts: 152, 37 and 19 entries match 152, 37 and 19
   level-2 headings. Where markdown-it-py is missing, the control is skipped
   by name.
3. The privacy search reads every path, now and in history, every annotated
   tag's message, and every PNG text chunk, compressed ones inflated. What it
   cannot read is stated: text drawn as pixels, and compressed data in other
   formats.
4. The list under the map now gives the source of everything the drawing
   marks. The numbers stage refuses a figure above the footer whose source
   is nowhere on the page, and the footer says where the map's sources are.

**The two side notes:**

- A name in `numeral_names.json` must now have the shape of one:
  capitalised words, then one number. So "28 of 41", which a fact holds,
  can't be allowed as a name.
- Headings in a quote or as HTML are refused, as above.

**Also recorded:** decision 24, Logan's word that the parcels, and their
verifiers, run on Sonnet.

`--control` now catches 123 of 123.

## 2026-09-29 - verifier-P0 on p0.2 at 00c847e: NOT READY on three overclaims; fixed

verifier-P0 re-checked `00c847e`: 11 of 11 passed and controls caught 123.
The four gaps from its previous report are closed; it removed each fix and
watched the matching control name it. Three sentences still claimed more
than their gates held:

1. **The footer.** It says every figure above it names its source "beside
   it, or ... in the list under the map". The gate only checked for a label
   somewhere on the page, so a second, unlabelled copy of a figure passed.
2. **The parser's docstring.** It said every other shape of level-2 heading
   is refused. Not refused:
   - a quote in a list item, and a list item in a quote: both dropped;
   - a heading inside a multi-line HTML comment: read, though it never
     renders;
   - an `<h2>` inside another HTML block: escaped both the parser and the
     cross-check.
3. **Privacy.** The search didn't read commit identities (author,
   committer, tagger), and didn't say so.

It also noted that CI pinned markdown-it-py by version only, not by hash.

**Fixed:**

1. **The numbers stage** now holds the footer's own words. A figure outside
   the map must have its label directly after it. A figure the map draws
   must have its label in the list under the map. Two controls plant the
   verifier's second copy and a missing line under the map.
2. **The parser now follows CommonMark's HTML-block rules.**
   - A comment runs from `<!--` to `-->`, and a block-level tag's block runs
     to the next blank line. Neither holds a heading.
   - It refuses an `<h2>` anywhere outside a code span, and a comment left
     open.
   - It refuses a heading under any nesting of quotes and list items.
   - The cross-check now compares every level-2 heading's line and title
     with CommonMark's, not just the count. All three ledgers are identical:
     152, 37 and 19.
   - The docstring now says which shapes are refused, and that the
     cross-check holds the rest.
3. **Privacy** now reads every author, committer and tagger, name and
   email, and the docstring lists them.
4. **CI** installs `markdown-it-py` and `mdurl` with `--require-hashes`
   from `verify/requirements.txt`. The hashes are PyPI's published sha256,
   matched against a hash-checked download.

`--control` now catches 131 of 131.

## 2026-09-29 - verifier-P0 on p0.2 at e6ce3d3: NOT READY on one gap, a stylesheet hiding the sources; fixed

verifier-P0 re-checked `e6ce3d3`: 11 of 11 passed, and controls caught 131.
It closed all three overclaims from its previous report, each by watching
the matching control fail on its own sabotage. Its line-and-title
cross-check caught a parser that put every heading one line off, while the
counts all still matched.

**The gap.** One file under `site/styles/` holding `.src{display:none}`
passed every stage. In the browser, 49 of the 124 labels vanished. The gates
read the HTML, and nothing read what a stylesheet hides.

**Fixed:**

- The numbers stage refuses any stylesheet rule that hides what it styles,
  unless `site/data/css_hides.json` (the lead's, empty today) names its
  selector. The hiding forms it refuses:
  - `display:none`;
  - `visibility:hidden` or `collapse`, and `content-visibility:hidden`;
  - zero opacity, zero font size, and a zero scale;
  - transparent text;
  - `clip` and `clip-path`;
  - `text-indent`;
  - an opacity filter.
- Three controls plant `.src{display:none}`, `.fig{visibility:hidden}` and
  `main .src{font-size:0}`.
- The README states what remains: the gates don't lay the page out, so
  text coloured like its background, or stacked under something else,
  would pass.
- The page contract, `_common.md` and P2's brief say how to ask for a
  hiding selector. P2's phone layout will need one, and its hidden view may
  hold no figure the shown one lacks.

**The side note.** The parser's docstring said a block-level HTML block runs
to the next blank line, and that isn't true of `<pre>`, `<script>`,
`<style>` or `<textarea>`. The parser now follows CommonMark's HTML block
types 1 to 5, each ending at its own marker:

- the closing tag;
- `-->`;
- `?>`;
- `>`;
- `]]>`.

It refuses any of them left open. Seven shapes agree with markdown-it-py,
including a `<pre>` spanning a blank line. The ledgers are unchanged at 152,
37 and 19 entries.

`--control` now catches 135 of 135.

## 2026-09-29 - verifier-P0 on p0.2 at 1c1779b: NOT READY on transparent text spelled another way; fixed

verifier-P0 re-checked `1c1779b`. It watched the hiding controls and the
`<pre>` control fail on its own sabotage. One claim still went further than
its check:

- **Transparent text.** The README listed it as refused, but the check
  matched only the word `transparent`. `.src{color:rgba(0,0,0,0)}` made all
  124 labels transparent in the browser, and every stage passed. So did
  `#0000`.
- **Two more spellings.** `font-size:calc(0px)` and the standalone `scale:0`
  also passed.

**Fixed.** The hiding check now reads each declaration's value, not its
words:

- **Colour.** It reads a colour's alpha in every notation: `#rgba`,
  `#rrggbbaa`, `rgb()`, `rgba()`, `hsl()`, `hsla()`, and the newer colour
  functions. It checks `color`, `fill` and `-webkit-text-fill-color`, and
  refuses `fill-opacity:0`.
- **Custom properties.** It follows them: `var(--x)` is read as every value
  `--x` is given anywhere in the stylesheet, fallbacks included.
- **Zero values.** It refuses a zero, and anything computed with `calc()`,
  `min()`, `max()` or `clamp()`, in each of these:
  - opacity;
  - font size;
  - the `font` shorthand;
  - `scale`;
  - `zoom`;
  - `transform`;
  - an `opacity()` filter.
- **Other properties.** It refuses `mask`, and `fill:none`.

The site's own stylesheet uses `fill:none` on the map's axis and arrows,
which are SVG paths drawn as strokes and hold no text. Those two selectors
are now named in `site/data/css_hides.json`, with that reason.

Six new controls plant the verifier's spellings and three more:

- `rgba(0,0,0,0)`;
- `#0000`;
- a transparent custom property;
- `calc(0px)`;
- `scale:0`;
- map text with `fill:none`.

The README lists exactly what the check refuses. Near-zero values, text
coloured like its background, and text off screen or stacked under
something else remain the stated limit.

**The side note.** An empty comment, `<!-->` or `<!--->`, is complete in
CommonMark, but the parser had held it open. CommonMark tests an HTML
block's end on its whole first line, and the parser now does the same.
A control plants the empty comment.

`--control` now catches 142 of 142.

## 2026-09-29 - verifier-P0 on p0.2 at 1b87925: NOT READY, the README's CSS list claimed more than the check read; fixed both ways

verifier-P0 re-checked `1b87925`. It watched the custom-property control
fail on its own sabotage. The empty comments now agree with CommonMark.

The README said a colour with zero alpha is refused "in any notation", and
zero opacity "in any property that sets one". Six spellings inside those
claims passed:

- a `var()` fallback containing parentheses, which stopped the property
  being read;
- a property registered with `@property` and an initial value of
  `transparent`;
- an alpha written with `calc()`;
- a negative alpha, and a negative opacity, both of which browsers clamp to
  zero;
- `-webkit-clip-path`.

Two of them hid all 124 labels, and every stage passed. The verifier said
why the rounds keep finding new spellings: the check reads CSS text, and the
browser renders it. It suggested the README name the spellings the check
reads, and let "anything else passes" cover the rest.

**Fixed, both ways.**

1. **The check.**
   - It reads `var()` with nested parentheses.
   - It takes an `@property`'s initial value as a definition.
   - It refuses a computed alpha, and values below zero.
   - It reads property names without a vendor prefix.

   Seven new controls plant each spelling, plus the side note below.
2. **The README.** It now lists exactly what the check refuses, as the
   check's own comment does, and says anything else passes. "In any
   notation" and "any property that sets one" are gone.

**The side note.** An entry in `css_hides.json` exempted its selector from
every hiding form, so `.map .edge{display:none}` passed. An entry now names
the declarations it may use, and allows only those. The map's two entries
allow `fill:none` alone. The page contract, `_common.md` and P2's brief
say so.

`--control` now catches 149 of 149.

## 2026-09-29 - verifier-P0 on p0.2 at 72f8525: NOT READY on nested and at-rule blocks; fixed

verifier-P0 re-checked `72f8525`.

**Closed.** All six spellings from its last round are refused, and so is
`display:var(--d)` with `--d:none`. The allowlist is scoped per
declaration: `.map .edge{display:none}` is refused. When it sabotaged the
check back to whole-selector exemptions, the control named it.

**Still open.** The check skipped every block whose prelude starts with
`@`. With CSS nesting, an at-rule inside a style rule holds declarations
that apply to the parent. These passed every stage:

- `.src{@media all{display:none}}`
- `@scope (.src){display:none}`
- `.src{@supports (display:block){display:none}}`

In Chrome, each of the first two hid 49 of the 124 labels.

**Found while fixing it.** The lead found a sibling: the old block reader
matched only innermost blocks, so in `.src{display:none; .x{...}}` the
declaration beside the nested rule was never read.

**Fixed.**

- A brace-depth scanner replaces the old regex. It reads the declarations
  directly inside every block, at any depth, at-rules included, and keeps
  quoted strings whole.
- A string left open ends at its line, as a browser ends it, so a stray
  quote can't swallow the rules after it.
- A nested block is named by its own prelude, so `css_hides.json`, which
  names flat selectors, never allows one.

**New controls, each caught:**

- the verifier's three blocks;
- a declaration beside a nested rule;
- a keyframe that fades to nothing;
- an allowed declaration nested under its parent;
- a hiding rule after a string left open;
- the scanner reading all 88 blocks of the real stylesheet, one per opening
  brace outside a string.

The README's "Styles" item says every block is read.

`--control` now catches 157 of 157.

## 2026-09-29 - verifier-P0 on p0.2 at d1b34d1: NOT READY on a quote inside an unquoted url(); fixed by one CSS tokenizer for every check

verifier-P0's run was cut short by a dropped connection, then resumed from
the same copy.

**Closed.** At `d1b34d1` its three at-rule forms are refused, and so is the
lead's sibling, a declaration beside a nested rule. It sabotaged the
reading of at-rule blocks, and the controls named the change. The
block-count control caught its first plant.

**The gap.** The two-line file

    .src{background:url(assets/pauli-print.png');display:none}
    }

passed every stage.

- A browser reads the quote as a malformed URL that ends at the `)`, so
  `display:none` applies. In Chrome it hid 49 labels.
- The scanner read the quote as the start of a string running to the end of
  the line, so it never saw `display:none`.
- The stray `}` on the next line kept the block count even, so the
  block-count control passed too.

**Fixed.** Stylesheets are now cut into tokens once, the way CSS Syntax 3
cuts them, by `build.css_tokens`:

- a comment runs to `*/`;
- a string runs to its closing quote or, if left open, to the end of its
  line;
- an unquoted `url(` runs to its first `)`, and is malformed if it holds a
  quote, a space, `(`, `{`, `}` or `;`.

Every stylesheet check reads through it:

- the hiding check's block scanner;
- the numbers stage's strings and counters;
- local-only's loads;
- the links check's `url()`s.

No check strips comments with a regex any more. While fixing this, the lead
found that such a regex spans from a `/*` inside one string to a `*/` inside
another, deleting the rule between them before the check sees it.

Local-only also refuses every shape in which a reading of the text and a
browser's could still part:

- a string or a comment left open;
- a comment marker inside a string;
- a malformed `url()`;
- a backslash escape, which it already refused.

**Controls.** Seven new ones: the verifier's plant, the comment-marker
trick, a semicolon inside an unquoted `url()`, and each refused shape. The
block count now reads the tokens. The README's "Styles" item says how
stylesheets are read.

`--control` now catches 164 of 164.

## 2026-09-29 - verifier-P0 on p0.2 at b40598b: NOT READY on a form feed in a string; fixed, with a tinycss2 cross-check

verifier-P0 re-checked `b40598b`.

**Closed.** Last round's `url()` plant is refused. The verifier stopped
`css_tokens` recognising `url(`, and three controls named the change.

**The gap.** CSS Syntax 3 turns carriage returns and form feeds into line
feeds before it reads anything, so a browser ends a string at a form feed.
The tokenizer ended a string only at a line feed. The plant was
`.src{content:'a<FF>;display:none;x:'` followed by a newline and `}`. It
passed every stage, and in Chrome it hid 49 labels. Carriage returns never
reached the tokenizer, since the build reads files as text, but form feeds
did.

The verifier also noted that each of the last five rounds found one more
place where a hand-written reading and a browser's part. A cross-check
against a real CSS parser would end that, and it needed Logan's approval
for the dependency.

**Logan, in chat:** "Installing something for a cross check is fine".

**Fixed:**

- `css_tokens` now does what CSS Syntax 3 does first: CR LF, CR and form
  feed become line feeds, and NUL becomes U+FFFD.
- Local-only refuses any control character in a stylesheet other than a line
  feed or a tab.
- **The cross-check.** A control reads the published stylesheet a second
  time with tinycss2, which follows CSS Syntax 3 and CSS nesting. It fails
  the gate if the two readings differ in the number of blocks, any block's
  prelude or properties, or the hiding check's verdicts.
  - On the real stylesheet the two readings agree: 88 blocks.
  - Every plant from the last five rounds reads the same in both.
  - A second control shows the comparison bites. A reader that sees only
    innermost blocks, as this build's first one did, is named: it reads 1
    block where tinycss2 reads 2.
- **The claim.** The docstring and the README now say local-only refuses
  "the shapes this build knows of", and that the cross-check holds the rest.
  "Any shape" is gone.
- **Pins.** `verify/requirements.txt` pins tinycss2 1.5.1 and webencodings
  0.5.1 by PyPI's published sha256, next to markdown-it-py and mdurl. All
  four were matched by a hash-checked download. They are the versions this
  desktop already had installed, so nothing was installed here. CI installs
  from the file.

`--control` now catches 168 of 168.

## 2026-09-29 - verifier-P0: READY on p0.2 at ed990fb

verifier-P0 re-checked `ed990fb` and reported **READY**. Every item on its
list is now either held by a gate it watched fail on a fault of its own
choosing, or stated as a limit where the claim is made. Every fault it
built that passes the gates lands inside a stated limit.

**What it ran:**

- **The desktop.** `bash verify/run.sh --require-all` passed 11 of 11 stages,
  with nothing skipped, and the controls caught 168.
- **Simulated CI.**
  - build, privacy and github were skipped by name;
  - facts read 153 figures again and skipped 19;
  - the controls caught 165 and skipped 3;
  - both cross-checks ran.

**The backstop, watched working.** In a copy, it undid both form-feed fixes
and published its plant. The hand-written checks let it through. The
tinycss2 cross-check failed the gate and named the block: `.src` read as
`['content']` in this build and as `['content', 'display', 'x']` in
tinycss2.

**Its one side note, a wording fix, is made.**

- Local-only refuses ASCII control characters, which is also the CSS
  specification's own set.
- The README's sentence and the check's sentence now say "an ASCII control
  character".
- It is the only change after `ed990fb`.
- `bash verify/run.sh --require-all` passed 11 of 11 again after it.

**For the push.** The verifier could not test the deploy job itself: its
four action versions, and Pages set to deploy from Actions, run only on the
first push to main. That run is watched.

## 2026-09-29 - the first push: main at 7174f67, deployed; the custom domain set

**Before the push.**

- Logan cleared the step: "once the verifier finishes you are clear to
  begin".
- main was fast-forwarded to `p0.2`, at `7174f67`.
- `bash verify/run.sh --require-all` on main passed 11 of 11, with nothing
  skipped.
- The commits carry the author identity Logan's other public repositories
  already carry.
- Pages was enabled with Actions as its source, through
  `gh api -X POST repos/loganw234/loganw.dev/pages -f build_type=workflow`.

**The first run**, `36660606803`: every step passed.

- **The gate job**, 1 min 5 s.
  - It installed `verify/requirements.txt` with `--require-hashes`.
  - It ran `LOGANW_FETCH=1 bash verify/run.sh`.
  - build, privacy and github were skipped by name.
  - facts read 153 again and skipped 19.
  - The controls caught 165 and skipped 3.
  - The verdict was PASS, with those skips counted. That is the same result
    as the local CI simulation.
- **The deploy job**, 12 s. It ran checkout v7, upload-pages-artifact v5 and
  deploy-pages v5. This is the first time these ran; verifier-P0 could not
  test them.

**Live**, at `https://loganw234.github.io/loganw.dev/`:

- `BUILD` reads "Deployed from 7174f67cbcd0bc6a9d9e1fbadbd26cbdcce732a9".
- index.html, style.css, facts.json and the three prints are byte-identical
  to `public/`.
- In the browser pane the fonts loaded under the Content-Security-Policy,
  and the console showed no errors.
- The prints were not fetched there, because the pane was hidden and they
  load lazily. They load where the pane is drawn, as they did at 16:4x
  locally.

**The custom domain.** `gh api -X PUT repos/loganw234/loganw.dev/pages -f
cname=loganw.dev` succeeded. It was set before any DNS change, as GitHub
advises against a takeover.

- HTTPS is enforced once GitHub has a certificate, which needs Logan's DNS
  records first.
- loganw.dev still resolves to 15.197.148.33 and 3.33.130.190, not to
  GitHub.

## 2026-09-29 - live at https://loganw.dev

Logan updated the DNS and turned on HTTPS: "I enabled HTTPS already, site is
live and working at loganw.dev". Measured from the desktop:

- **DNS.** Cox's, Google's and Cloudflare's resolvers give loganw.dev
  GitHub Pages' four A records. `www` is a CNAME to loganw234.github.io.
  There are no AAAA records, so there is no IPv6, which is optional.
- **Pages settings.** cname `loganw.dev`, `https_enforced` true, and a
  certificate `approved` for loganw.dev and www.loganw.dev.
- **The site.**
  - `https://loganw.dev/` answers 200, and its index.html is byte-identical
    to `public/`.
  - `BUILD` reads "Deployed from 86d31be3df3d1e6bdb50c74c15c53f35b0932f60",
    from the second push's run, `36660975285`, which passed.
  - `http://loganw.dev/`, `https://www.loganw.dev/` and
    `https://loganw234.github.io/loganw.dev/` each answer 301 to
    `https://loganw.dev/`.
- **The desktop's cache.** This desktop's own DNS cache still held the
  domain's old address, 15.197.148.33, which fails the TLS handshake. So
  these checks pinned curl to 185.199.108.153 with `--resolve`. The public
  resolvers above all have the new records, and the stale entry is this
  machine's alone.

## 2026-09-29 - P1 and P3 merged and live; no email address may be published

**Merged and live:**

- **P1**, Record and Verify, merged as `2c5faa2`. verifier-P1 said READY at
  `1e21d8e`, after three rounds.
- **P3**, Work and the five dossiers, merged as `ff23593`. verifier-P3 said
  READY at `729461d`. The lead's control on that verifier caught 2 of 2
  planted faults.
- Both deploys passed. `BUILD` read each merge commit, and the new pages
  answer 200 at loganw.dev.

**Found in P2's work, before any merge.** P2's credits keyed an account by
its commit email. As a result, facts.json on P2's branch held Logan's own
address, in 4 facts' arguments. The pages themselves print no address.

**The new rule.** No published file may hold an email address except the
site's contact, `logan@loganw.dev` (decision 14).

- The local-only stage now refuses any other address in any text file it
  publishes: pages, text twins, facts.json, the stylesheet, BUILD and
  MANIFEST.
- It reports only how many addresses it found, because CI's logs for a
  public repository are public.
- Two controls plant an address, one in a page and one in facts.json, and
  both are caught.
- Main's published files hold none today. P2 must meet the rule before its
  merge.

## 2026-09-29 - P2 merged (squashed), live; the lead's seam fix: one list of edges for the map and the dossiers

**P2.** verifier-P2 said READY at `bdbac1f`.

- Its first NOT READY was on a gap in a control: `credits-grouping` never
  exercised case-folding. P2 added `credits-case-fold`, and the verifier
  watched it fail on its own fault.
- The lead's own finding was that P2's facts.json keyed an account by its
  email address. P2 now keys by a hash, and the verifier found no trace of
  the address in any tracked or published file.
- P2's earlier branch commits held that address. So P2 was squash-merged as
  `6c163dd`, and main's history never holds it in a file.
- `bash verify/run.sh --require-all` on the squash passed 11 of 11, with
  nothing skipped.

**The seam.** At the merge, all five dossiers' Connections read
relations.json alone. The map, since P2, also draws the edges derived at
StoryDocs' pin, so each dossier missed StoryDocs.

- `mapgen.all_edges()` is now the one list. It holds relations.json's own
  edges, then those derived at a pin, each with its evidence.
- `mapgen.build()` and `_dossier.edges_for()` both read it.
- cft-fp256, Quantum-Film, HonestFramework and ParcelRound now list
  StoryDocs. cft-rebound does not, since StoryDocs has no `projects/`
  directory for it.

**New controls:**

- Each of the 5 dossiers lists exactly the map's edges touching it.
- The old reading, relations.json alone, is shown to miss 4 edges.

`--control` caught 187 of 187.

## 2026-09-29 - edff2b0 live; the site's own ledger becomes a source

**Live.** The deploy of `edff2b0` passed (run 36670593449).

- `BUILD` names `edff2b0`.
- threads.html, thread-film.html, thread-preservation.html,
  work-cft-fp256.html and facts.json answer 200 at loganw.dev.
- The live facts.json holds no trace of Logan's own address.

**Why a new source.** Two of wave 2's pages state facts about this site's
own history: the failures its verifiers caught, and the rounds that built
it. That history is recorded here, in this file. This repository can't be
one of its own pins, so the file is read from the tree being built.

**What holds it:**

- `facts.own_prose()` and `facts.own_entry()` read this file under
  `prose()`'s rules.
  - A pattern must match once.
  - A paraphrase prints its source's words beside it.
  - Every heading must be dated at its start.
- MANIFEST hashes this file, as it hashes pins.json and the snapshot. An
  entry appended after the build fails the `manifest` stage until public/ is
  rebuilt.
- `--verify-facts` reads it again from the checkout, in CI too.
- A figure taken from it links to its line on main. Entries are only
  appended, so a line keeps its entry.

**New controls** (7): the ledger changed after the build; a file outside
the own record; a pattern that matches more than once, and one that matches
nothing; a paraphrase adding a date; an entry asked for at a line with no
heading; and a heading not dated at its start.

`--control` caught 194 of 194.

## 2026-09-29 - wave 1's verifier findings, folded from the round ledger; a cited commit must be on main

**Where this comes from.** Each verifier kept its own file in the round's
ledger, which sits outside this repository and is archived at the round's
end. What follows is what each found before its parcel merged, and where the
fix reached main. The verifiers measured it; the lead read their files.

**verifier-P1** (Record and Verify):

- On `d474080`, it found that the Record's link to each entry, the one a
  reader clicks, was checked by nothing. A link one line off passed every
  stage. Fixed at `5128ce6`: the link and its check now read one href, and
  the check compares it with a fresh read of the ledger.
- On `d474080`, verify.html stated details of cft-fp256's contract in its
  own words, outside any quote. Fixed at `5128ce6`, by quoting.
- On `5128ce6`, one more such sentence remained, in check 3. Fixed at
  `1e21d8e`, where verifier-P1 said READY.

**verifier-P2** (the map on phones, and the Threads):

- On `137157f`, it found that the `credits-grouping` control never exercised
  case-folding. A one-token change to `account_of` passed that control and
  broke the page. P2 added a `credits-case-fold` control, which the verifier
  watched fail on its own fault, and it said READY at `bdbac1f`.
- P2 was squash-merged, so `bdbac1f` is not on main. Its fix reached main
  in `6c163dd`.

**verifier-P3** (Work):

- On `9260b4f`, which carried the lead's two planted faults, it reported
  both, and nothing else in P3's work. The lead's control on the verifier
  caught 2 of 2.
- The lead then asked P3 to quote one sentence the verifier had judged
  borderline, and to look for others like it. P3 quoted five, at `729461d`,
  where verifier-P3 said READY.

**A cited commit must be on main.** A page that cites a commit of this
site's own, as the fix for a finding, goes through `facts.own_commit`. It
refuses a commit that the commit being built doesn't descend from, such as
`bdbac1f`, which GitHub doesn't have. CI's checkout now fetches the whole
history, since a shallow one can't show descent; a shallow checkout is
skipped by name.

- New controls (3): a commit only a side branch holds; a commit the history
  lacks; and a shallow checkout.
- The workflow's comment said the gate used one library. Its controls use
  two, markdown-it-py and tinycss2, each with one dependency, and the
  comment now says so.

`--control` caught 197 of 197.

## 2026-09-29 - Wally only on the game thread's page: decision 16 becomes a gate, before wave 2

**Why now.** Decision 16 says Wally appears only on the game thread's page.
The spec itself names Wally twice more: on Home, and in About's register. P5
writes About, and nothing yet refused the name there.

**What holds it.** The local-only stage refuses the name in every published
text file except `thread-preservation.html` and `facts.json` (`build.ONLY_IN`).
facts.json records the text of every figure and statement, so the
Preservation page's own statement of the name is there too.

- It reads each file with character references decoded, and a second time
  with its tags stripped as well, so an entity, an attribute or markup
  inside the word doesn't hide it.
- It matches the whole word, in any case.
- 5 new controls plant the name on Home: in a sentence, in lower case,
  split by markup, as a character reference, and in an attribute.

`--control` caught 202 of 202.

## 2026-09-29 - verifier-seam's early findings on the lead's seam, fixed; two corrections

verifier-seam is checking the lead's own commits since `ed990fb`. Before
its verdict, it wrote four findings on shared code into the round's ledger.
Each is fixed here, with a control, for its re-check.

**The email gate read raw bytes only.** A page carried a made-up address in
each of these shapes, and every stage passed:

- as `&#64;`;
- as `%40`, in a `mailto:` link and in a GitHub link;
- split by `<wbr>`;
- URL-quoted in facts.json's arguments.

A browser decodes each to the address. The gate now reads every published
text file in each of the ways `build.readings` gives: as it is, with
character references decoded, with inline tags removed and other tags read
as spaces, each of those percent-decoded, and a JSON file as its strings.
The Wally gate reads the same way. 7 new controls plant an address in these
shapes, on a page and in facts.json. An address spelled out for a person to
reassemble is not recognised, which CLAUDE.md states as a limit.

**The Connections control compared two functions, not the pages.** It held
`_dossier.edges_for()` to `mapgen.all_edges()`. An edge dropped where a
dossier renders it, or where the map draws it, passed every stage. The
`links` stage now reads the published pages: each dossier's Connections
must be exactly the edges the map on Home draws touching its project. 3 new
controls: a dossier missing an edge, a dossier listing an edge the map
doesn't draw, and the map no longer drawing an edge a dossier lists.

**The site's own ledger, cited by position.**

- `own_entry(path, line)` returned whatever entry was at that line, so an
  entry inserted above a cited one made it return another entry, silently.
  It now takes the heading's whole text, which must match exactly one
  entry.
- `own_prose(..., last=True)` moved its citation to a later entry that
  repeated the words. `own_prose` no longer takes `last=`: a second match
  refuses by name.
- `--verify-facts` compared a figure's text alone, so a citation that had
  moved to another line read again as the same. It now compares everything
  the record says about where the figure was read. On this tree, 1512
  figures read again as the same.
- 3 new controls: a heading two entries share; an entry inserted above a
  cited one; and a citation published at another line, with the same
  words. The control that asked for an entry at a line with no heading now
  asks for a heading the ledger lacks.

**Two corrections to the lead's records:**

- The entry "P2 merged (squashed), live…" says "each dossier missed
  StoryDocs". That is false for cft-rebound, for which StoryDocs has no
  `projects/` directory: it had no edge to miss. Four of the five missed
  StoryDocs' edges. `mapgen.all_edges`'s docstring said the same, and is
  corrected.
- The README said a figure comes "from one of two places" over three
  bullets. It now says "one of these places".

`--control` caught 215 of 215.

## 2026-09-29 - verifier-seam: NOT READY on main and on wave2-prep; each finding fixed, and seven records corrected

verifier-seam read `2b5c292` and `0176ce4` together, then re-checked
`wave2-prep` at `71c82fe`. It said NOT READY on both. It confirmed the
site itself everywhere it looked:

- the merges took exactly the verified commits;
- `6c163dd`'s tree is `bdbac1f`'s, byte for byte;
- no file in main's history holds the author address;
- the live site is `public/` at `2b5c292`, byte for byte, apart from
  `BUILD`.

What failed was gates and records. Each finding, and what changed:

**Text put together past the email and Wally checks.** A comment, a
zero-width space, a soft hyphen or an SVG `<tspan>` inside the word, CSS
`content` built from two strings, an IDN domain, a non-ASCII top-level
domain, and an address literal each passed every stage. Now:

- `build.readings` removes comments and inline tags, and drops characters a
  browser draws as nothing.
- `build.INLINE` and `build.BREAKING` place every allowed tag. The import
  refuses a tag in neither set.
- The address pattern takes any script, a quoted local part and an address
  literal. A PNG's text chunks are read.
- Local-only refuses an HTML comment, a processing instruction and a CDATA
  section, none of which the build writes.
- A stylesheet string that holds a letter or a digit is refused unless
  `build.CSS_STRINGS` lists it.
- The README states what is left: text put together by layout alone, a
  name in look-alike letters from another script, and an address spelled
  out for a person. A font's compressed tables aren't read.

**A map class on another element.** verifier-seam gave Verify's source
labels the narrow map's class, and at one width they vanished. Each entry
in `css_hides.json` now names the elements its class may be on. The
numbers stage refuses the class anywhere else: `div>svg` is a div holding
one svg and nothing else.

**A Connections item written another way.** An item with a parenthesis
before its colon was never parsed, so its false edge passed. A Connections
section must now be one list, and each item an edge as the dossiers write
it.

**`own_commit` took any name.** `HEAD~1`, a tag and `ff23593^2` were each
printed as the figure. `HEAD~1` then moved to another commit as history
grew. `own_commit` now takes 7 to 40 hex digits only, and ignores
replacement refs.

**A CRLF copy.** On the desktop a CRLF copy of a source passed the gate
with a clean `git status`, and a fresh checkout then failed. The build now
refuses a text source that holds a carriage return.

**Side notes, acted on:**

- A GitHub `#L` link into a Markdown file opens the rendered view at its
  top. Links to a line of a Markdown file now carry `?plain=1`
  (`facts.line_anchor`), and the links stage refuses one without it.
- A StoryDocs directory with fewer bends than nodes lost edges silently in
  `zip()`. The build now refuses it.
- The invariant in the controls that compared two functions and reported
  itself as a control is gone. Its one real plant stays: the dossiers
  rendered from relations.json alone, which the links stage refuses.
- The footer now names this site's own ledger among the places a figure
  is read again.
- The ten CSS load controls were each satisfied by any problem. After the
  string rule, two were caught by it rather than their own rule. Each now
  needs its own rule's words.

**Corrections to earlier entries, found by verifier-seam:**

1. "Live at https://loganw.dev" says the resolvers gave "GitHub Pages' four
   A records". Today the authoritative server, Google, Cloudflare and Quad9
   return three. Whether four were returned at 19:50 isn't known.
2. The wave 1 fold says verify.html's unquoted sentences were "Fixed at
   `5128ce6`, by quoting". Two of the three were cut, not quoted.
3. The same entry says verifier-P3 "reported both, and nothing else in P3's
   work". It also flagged sentences in P3's work as borderline. That is
   what the lead then asked P3 to quote.
4. "The site's own ledger becomes a source" says `own_prose` requires every
   heading to be dated at its start. Only `own_entry` did. `own_prose` does
   from this commit.
5. The P0.2 READY entry says local-only's control-character rule "is also
   the CSS specification's own set". It isn't: the rule also refuses the
   form feed and the carriage return, which CSS reads as line breaks.
6. `6c163dd`'s commit message credits only the lead's model. P2's commits,
   which it squashes, were made on Sonnet 5. It also had no CI run of its
   own: it was pushed with `edff2b0`, whose run deployed both.
7. CLAUDE.md said `own_commit` refuses a commit "that main doesn't hold".
   It refuses one the commit being built doesn't descend from, and CLAUDE.md
   now says so.

`--control` caught 245 of 245.

## 2026-09-30 - verifier-seam: NOT READY on 56a5b82; pages held to a subset of HTML that a browser reads the same way

verifier-seam re-checked `0176ce4..56a5b82`. Every earlier finding held on
its own faults. It then built new shapes that passed all 11 stages outside
the stated limits:

- a name or an address joined across a tag a browser drops or never draws:
  a stray end tag, a `<td>` outside a table, a `<title>` or `<meta>` in the
  body, and a second doctype;
- a `>` inside an attribute, which the tag-stripping pattern misread;
- the unassigned code points U+2065, U+FFF0 and U+E0000, which a browser
  draws as nothing;
- an at sign printed by CSS;
- a second edge appended to a Connections item;
- an annotated tag's hash, given to `own_commit`;
- a figure drawn only in a page's own wide map;
- every source label on Verify, wrapped in `<title>`: 0 px wide, while the
  numbers stage still counted each as beside its figure.

**One cause.** The gates read a page as Python's parser does, and a browser
repairs a broken page another way. Answering each shape wouldn't converge.
So pages are now held to a subset of HTML in which the two build the same
page, as the stylesheet check refuses the shapes where two readings part.

- **The subset** (`build.PARENTS`):
  - strict nesting;
  - each element only where HTML allows it (a `<title>` or `<meta>` only in
    the head, a cell only in a row);
  - text only where a browser draws it;
  - no self-closed HTML element, and one doctype, first;
  - no comment, processing instruction or CDATA section.

  The site's own 13 pages fit it unchanged.
- **Text is read by the parser** (`build._Text`), not a pattern. Inline
  tags join a word, and every other tag breaks it. Each attribute's value
  is read on its own. Then come Unicode's compatibility forms, so a
  fullwidth letter or at sign reads as itself.
- **A character a browser draws as nothing is refused.** That is Unicode's
  whole Default_Ignorable_Code_Point set and every format character,
  right-to-left overrides included, in any published text file,
  facts.json's strings included.
- **A stylesheet may hold only the strings `build.CSS_STRINGS` lists.**
- **A Connections item must be exactly** its edge, its evidence's figure,
  and that figure's source.
- **`own_commit` refuses a hash that names a tag.**
- **The two maps that swap by width come in pairs,** and each pair draws
  the same figures.
- **An image is a PNG,** whose text chunks are read. JPEG and WebP, whose
  metadata no check read, are no longer allowed. A PNG chunk that could
  hold text no check reads (`eXIf`, where verifier-seam put an address,
  `iCCP`, or a private chunk) is refused, and so are bytes after `IEND`.
  The site's prints hold only `IHDR`, `IDAT` and `IEND`.
- **Links to a range of lines** in a Markdown file need `?plain=1` too.
- **Masking.** Everything build.py prints has each address but the contact
  masked. A check that quotes what it refused can't print one, and CI's
  logs are public.
- **Controls.** The email controls "split by a comment" and "split by an
  SVG tspan" were caught by the raw text, which still held a whole
  address. They now split inside the domain. verifier-seam broke the
  comment removal and the tspan joining in a copy, and the old controls
  still reported the fault caught.
- **Speed.** Characters are matched with one pattern built from code
  points, not a loop, and each file's readings are kept by its bytes.
  Local-only takes about a second, as before.

**Corrections to the entry above:**

- It says an IDN domain, a non-ASCII top-level domain and an address
  literal "each passed every stage". verifier-seam measured those three
  at unit level only.
- CLAUDE.md trap 14 said local-only "names only how many it found". The
  rules that quote a stylesheet string or a comment printed what they held.
  The output of every stage is now masked instead, and trap 14 says so.

**A fault in the lead's own controls, found while writing these.** On the
desktop, 24 of the controls' `write_text` calls wrote CRLF: Python on
Windows turns each line feed into a carriage return and a line feed unless
told not to.

- A plant restored that way left carriage returns behind, in MANIFEST
  among other files.
- The five new controls that plant a character drawn as nothing, on a
  page, were then satisfied by MANIFEST's U+000D, not by their own plant.
- Every write now passes `newline="\n"`. Each of those controls names the
  file and the code point it planted, and no control output holds U+000D.
- CI runs on Linux, where the fault could not arise.

`--control` caught 275 of 275.

## 2026-09-30 - verifier-seam: NOT READY on c06a0ea; the subset's own gaps closed, one tag syntax, one Python

verifier-seam re-checked `0176ce4..c06a0ea`. Every fault from its previous
verdict was refused, by the rule meant for it. It then broke the subset
itself, and each break is closed here:

- **A `<title>` inside SVG `<text>`,** empty, split the name and an address.
  A browser draws the text whole, while the check read a break. An SVG
  title now stands only in `<svg>`, `<g>` or a shape.
- **A no-break space after the charset `<meta>`.** Python's `strip()` calls
  it whitespace; HTML doesn't. In a browser it closes the head, and the
  policy and title land in the body. The parsers now use HTML's own
  whitespace (`build.HTML_SPACE`), and `<html>` must hold a head and then
  a body.
- **An override written as a character reference** (`&#x202E;`) drew the
  name backwards. The check refused only the literal character. Characters
  drawn as nothing are now refused after references are decoded too.
- **An end tag holding an attribute** passed on the desktop's Python 3.12.9,
  and CI's floating 3.12 would have refused it. Two answers:
  - Every tag must now be written the one way the build writes them, and
    every `&` must start a reference ending in `;`. The site's 13 pages
    already are.
  - The gate runs only under the Python `.python-version` names (3.12.9),
    and CI's setup reads the same file. Measured: `python3`, which is
    3.13.14 here, is refused before any stage runs.
- **An address in `IEND`'s data** passed the chunk rule. Chunks the format
  sizes must be that size. A PNG may now hold no text chunk at all:
  verifier-seam also carried an address in a UTF-16 string inside one.
- **Encoded addresses in printed output.** A line that names an address in
  any reading (`&#64;`, `%40`, a fullwidth at sign) is withheld whole.
- **Side notes:**
  - CSS `direction` and `unicode-bidi` are refused, since they draw a word
    backwards.
  - The name is matched between letters, so "Wally2" and "Wally_" count.
- **The author address in the round's ledger.** It was in three files,
  never in this repository. The lead redacted it from two, and P4 from its
  own. The privacy stage now refuses an address in any file or commit
  message that pushing HEAD would publish, history included. Allowed are
  the contact, domains and address blocks reserved for examples, and the
  co-author trailer's address. A folding of the ledger into this file
  would be refused.
- **P4 found a control reading the wrong fact.** "A figure the map draws,
  with its line under the map removed" took the first `snapshot_date` fact
  in facts.json, which is Home's only while no page sorts before
  `home.py`. P4's `corrections.py` does. The control now takes the id from
  the line it removes. Two others that picked a fact the same way now take
  theirs from the page they plant in.

**Corrections to the entries above:**

- "24 of the controls' `write_text` calls": that is right at the fix. At
  `56a5b82` there were 22, as verifier-seam counted. The same round added
  two more, all in `controls()`.
- The entry dated 2026-09-30 lists U+FFF0 and U+E0000 among shapes that
  "passed all 11 stages". verifier-seam measured those two at unit level
  only.
- The README's "Pages" and CLAUDE.md trap 14 said the subset holds pages "in
  which this check's parser and a browser build the same page". The gaps
  above contradicted that until now, and on the desktop's Python only
  until the version was pinned.

`--control` caught 294 of 294.

## 2026-09-30 - P4 merged; a page may keep a text to itself (ONLY_HERE)

**P4 merged.** verifier-P4 said READY on P4's own `4d11e60`. The lead's
control on the verifier caught 2 of 2: a misquoted rule of engagement, and
an unsourced sentence on Propose. The merge takes `4d11e60`, never the
commit that carried the plants. Not pushed.

**Why ONLY_HERE.** verifier-P5 found that "the one place the site states
it", on Method, was held by no gate. P5's control rendered Method and
About only, and a copy of decision 9's statement on Home passed every
stage. No page module can read another page, so the gate is the lead's:

- A page may declare `ONLY_HERE = [text, ...]`: texts that only it may
  print.
- local-only refuses each such text on any other published page or text
  file. It reads a page's text as the parser gives it, with whitespace
  collapsed and in lower case, so markup or line breaks inside it don't
  hide it.
- facts.json, which records every statement's text, holds each by design.
- A restatement in other words passes. That limit is stated in the page
  contract.
- 1 new control, with a planted declaration: refused on another page,
  split by markup, and passed on its own.

`--control` caught 304 of 304.

## 2026-09-30 - wave 2 merged: P5 after one send-back; every page built; the seam's own push first

**The seam, pushed first.** verifier-seam said READY on `0176ce4..07b1526`
after five passes. main fast-forwarded to `07b1526`, and the gate passed on
the clean tree: 11 of 11, 294 controls. The push deployed.

- Run 36690194219 passed.
- Its log says "Resolved .python-version as 3.12.9", so CI now runs the
  desktop's Python.
- `BUILD` named `07b1526`, and the live facts.json held no trace of the
  author address's domain.

**P5, Method and About.** verifier-P5 said NOT READY on `d445b42`, with two
findings:

- **A stale "newest entry".** Method said the ledger's newest entry recorded
  "275 of 275". That was true when P5 wrote it, and false once this ledger
  grew. A fact now reads the newest entry that records the controls at
  build (`newest_control_count`). verifier-P5 grew a copy of the ledger
  twice, and the figure followed.
- **"The one place the site states it"** (decision 9) was held by no gate.
  Method now declares the statement `ONLY_HERE`. verifier-P5 planted it on
  Threads and in a dossier's text twin, and local-only refused both.

P5 fixed both at `4a883e4`, where verifier-P5 said READY. P5's first commit
had held two real mail domains in a control. P5 recommitted rather than
merge them into history, and it disclosed that.

**Every page is built.** Home, Threads (with its three threads), Work (with
its five dossiers), Method, Record, Verify, Corrections, Propose and About.
About's two new sentences are drafts, labelled so until Logan approves
them.

`--control` caught 307 of 307.

## 2026-09-30 - verifier-seam: NOT READY on 576b08a; ONLY_HERE now reads attributes and folded forms

verifier-seam checked the lead's commits since `07b1526`. Both merges took
exactly the verified tips (`4d11e60`, never the planted `bd44300`; and
`4a883e4`), each tree equal to its tip's, and nothing on main was lost.
Every figure in the two newest entries checked out against the bytes.

**The one defect: ONLY_HERE read a page's text, and nothing else.** An
exact copy of decision 9's statement passed every stage in any of these:

- another page's meta description, which a search result or a link
  preview shows;
- a tooltip;
- fullwidth letters.

`only_here_problems` now reads the same readings the name and address
checks use (`texts_of`): the text, each attribute's value, references and
percent-encoding decoded, and compatibility forms folded. 3 new controls
plant the statement in a meta description, in a tooltip and in fullwidth
letters on Home, and each is refused.

**Corrections.** The page contract and the entry "P4 merged; a page may
keep a text to itself" said local-only "refuses each on any other published
page". The merge message of `45a3165` said decision 9's statement is "held
once by ONLY_HERE". Neither held for an attribute's value or a fullwidth
copy until this entry's commit.

`--control` caught 310 of 310.

## 2026-09-30 - verifier-seam: NOT READY on 1142ab9; ONLY_HERE compares letters and digits, not characters

verifier-seam re-checked `1142ab9`. Its earlier copies of the statement in a
meta description, a tooltip and fullwidth letters were all refused. Then it
changed only punctuation:

- the statement without its final period, in Threads' meta description
  (full gate);
- the statement without its comma, on Verify (full gate);
- "wouldn't" for Logan's "wouldnt" (unit level).

Each passed. The check compared characters, punctuation included. Its
stated limit is a restatement in other words, and these are the same
words.

**The fix.** `ONLY_HERE` now compares letters and digits alone, in order,
folded to lower case and to Unicode's compatibility form (`build._folded`).
Spacing, punctuation and case don't count. A declared statement is long
enough that its letters don't turn up in that order by chance: the site's
38 published files hold no false match.

**The controls** use a stand-in text with a declaration of their own. They
don't plant decision 9's statement: that is `statement9-once`, P5's
control. 8 cases are each refused on Home:

- as it is, which also passes on its own page;
- split by markup;
- in the meta description;
- in a tooltip;
- in fullwidth letters;
- without its final period;
- without its comma;
- with an apostrophe its source doesn't have.

The page contract's "refuses each on any other published page" now holds
for the same words in any spacing, punctuation, case or compatibility
form.

**Corrections to the entry above:**

- It says the fullwidth copy "passed every stage". verifier-seam measured
  that one at unit level only.
- It says "3 new controls plant the statement". They plant the stand-in,
  not decision 9's statement.
- From here on, the lead's records name the level each shape was measured
  at: the full gate, or a unit-level call. verifier-seam asked for this
  after the third such overstatement.

`--control` caught 314 of 314.

## 2026-09-30 - every page live at 8260fa8; About had printed a pronoun for Logan that Logan never stated

**Live.** verifier-seam said READY on `8260fa8`. Its punctuation faults were
refused after a full rebuild, and the copies that still passed fell inside
stated limits. main was pushed.

- Deploy run 36701445776 passed.
- `BUILD` names `8260fa8`, and all nine pages and facts.json answer 200.
- The navigation links all nine pages.
- About carries its 2 draft labels, and no "Wally".
- The live facts.json holds no trace of the author address's domain.

**A correction, found by the lead on the live page.** About's lede read
"Logan, in his own register." Logan's pronouns have never been stated, and
every brief said to write "Logan". Neither P5 nor verifier-P5 caught it,
and no gate reads pronouns.

- The lede now reads "In Logan's own register."
- Two comments, in `about.py` and `method.py`, are corrected the same way.
- Measured on the rebuilt site: no he, his, him, she or her in any
  published page's text.
- CLAUDE.md trap 18 records it, and the verifier template now names it.

## 2026-09-30 - the round closes: About's sentences approved, the door kept, the labels made, the ledger archived

**Logan's decisions,** in chat on 2026-09-30:

1. "Both sentences are approved": About's two drafted sentences (SPEC
   decision 26).
   - They are now Logan's statements of that date, and About carries no
     draft label.
   - `render_page` refuses every `stated()` figure the page prints that
     carries no draft label and isn't settled. Settled means its words, who
     said them and when are exactly as `SETTLED` has them.
     - Its marks are read by the numbers stage's own reader, so a mark is
       found however its attribute is cased or its id encoded.
     - Where or when the figure was rendered doesn't matter.
   - A sentence printed as plain text, not through `stated()`, is outside
     it: the check reads figures, and plain text is none.
   - 17 controls check it:
     - in each of About's five blocks, a statement planted before the
       block's content and one planted after it, each refused by name,
       while the same statement with its draft label passes;
     - a statement rendered before the page starts, then printed inside
       it;
     - a settled sentence given another who, and one given another date;
     - a statement whose who reads like a draft label;
     - a statement returned through another fact;
     - a mark whose attribute name is upper case, and one whose id is
       written as character references.

     Each also needs the real page to pass.
   - Measured at unit level, on copies of `about.py`, each of these
     sabotages fails at least one control:
     - a window of the log in place of the printed marks;
     - marks read by a regular expression, not the numbers stage's reader;
     - the page's first printed figure skipped, or its last;
     - the date left uncompared, or who;
     - a draft label read as a substring;
     - a statement known by its method rather than its kind;
     - the refusal removed.
2. On the workloads door: "Keep it, at worst aspirational, at best already
   true" (SPEC decision 27). The door is unchanged.
3. "Go ahead and create them": the labels DISPROOF and proposal now exist
   on `loganw234/loganw.dev` (`gh label list`), so the issue forms' labels
   apply.
4. "Go ahead and cleanup".
   - The five parcel worktrees are removed.
   - The merged parcel branches are deleted, and so are P2's squash-merged
     branch, `p0.1`, `p0.2` and `wave2-prep`.
   - The control branches `verifier-P3-commit` and `verifier-P4-commit` are
     kept locally, as the controls' record.
   - GitHub has one branch, main (`git ls-remote`).
5. "Archive the notes into ParcelRound with a case study doc regarding this
   round". The round's ledger is `archive/round5-ledger.zip` in ParcelRound,
   beside `CASE-STUDY-5.md`. It is on a branch there, and not yet pushed.
6. On pronouns: "He/his is fine" (SPEC decision 28, CLAUDE.md trap 18).

**Wave 2's side notes, closed:**

- The page contract's `ONLY_HERE` paragraph now states what the check
  compares, and its look-alike limit. It also says that a short declaration
  could refuse by chance, loudly.
- README "Pages" says `run.sh` checks Python's version string, not the
  parser's bytes.
- `row-typed-cell`'s docstring no longer understates the numbers stage.
  Text typed over an existing mark is caught, digit or not.
- The Corrections ledger's second row cited `1e21d8e`, where verifier-P1
  said READY. But this ledger's wave 1 entry records its finding as fixed
  at `5128ce6`.
  - The row now cites `5128ce6`, as its source does, so one fix commit
    answers the finding, as the page's caption says.
  - The further sentence verifier-P1 found on `5128ce6` was fixed at
    `1e21d8e`.
- Method's "This is the one place the site states it" shows a reader no
  limit. It stays as it is until Logan words it.

**verifier-close** checked this entry's first three versions. None was
pushed. It said NOT READY on each, and every finding is accepted.

- **On the first,** three findings:
  1. That version said the Corrections row named both commits. It named
     one.
  2. About's control planted in one block only. The register, rendered
     before the refusal started reading, printed a changed sentence as
     Logan's, and every stage passed.
  3. The refusal's reach wasn't stated where the claim was made.
- **On the second,** four findings:
  1. A new block, rendered before the refusal started reading, still
     passed. The check read a window of the log, so a list of blocks to
     plant in couldn't cover it. It now reads the page's printed marks.
  2. That version counted two findings where there were three.
  3. The privacy stage's summary line claimed more than the stage checks.
     It now says what README says: any file or commit message that
     pushing HEAD publishes.
  4. Two sabotages passed every control: the date left uncompared, and
     the page's first figure skipped. Each now fails one.
- **On the third,** one finding. The check read mark ids with a regular
  expression. So an upper-case attribute name, or an id written as
  character references, passed it, while the numbers stage still read the
  mark as a figure. The check now reads marks with the numbers stage's own
  reader.

Each is answered above. Its side notes:

- A statement known by its method rather than its kind would have let one
  returned through another fact pass every control. A control plants one
  now.

- SPEC section 2's heading and the list at the top of SPEC now give both
  dates.
- README and CLAUDE.md trap 14 now name every address the privacy stage
  allows: the contact, the co-author trailer's, and those reserved for
  examples, domains or documentation address blocks.
- A who that reads like a draft label no longer passes: a draft is read
  from the label's start.
- The question to Logan quoted About's first sentence and described the
  second. Both were live on About, word for word, when Logan approved them.
- Method's sentence had not been put to Logan. The lead's report of this
  close puts it to him.

**A correction to the entry above.** It says "every brief said to write
"Logan"". Wave 2's briefs did. The rule was added at 22:20 on 2026-09-29,
after wave 1 was dispatched.

`--control` caught 330 of 330.

## 2026-09-30 - a front page in Logan's own words, and Map & Ledger one click on

**What Logan asked for** (SPEC decisions 29 and 30): a lighter landing page
for a general reader, before the dense one. The lead asked two rounds of
questions first, drafted the page from the answers, and Logan approved the
draft as written. Before it shipped, the lead found three phrases in it that
claimed more than the site does, and Logan approved narrower ones. Map &
Ledger prints one number as Logan's word, so its figures "name where they
came from" rather than all being "read from their source". And other pages
print plain sentences too, so the front page is the one that gives its
sources "in one note instead of beside each figure". The message that
proposed those phrases wasn't kept in the session's record, so Logan
confirmed them as printed ("Confirmed, add the carpenter credit, keep the
link"). His footer note now also credits PrettyCloud's about page for the
carpenter paragraph.

**What changed:**

- `index.html` is now the front page (`site/pages/front.py`). It holds
  Home's biography and Logan's approved words. Its one link in its body is
  to Map & Ledger, and its footer's note links the PrettyCloud page it
  retells.
- The old Home is now Map & Ledger (`map-ledger.html`): its map, ledger,
  checks, prints and "Not here". It comes right after Home in the
  navigation, and every entry in the navigation has a page.
- Three sentences on other pages that put the map, the ledger or the
  prints on Home now put them on Map & Ledger. The checks that read the map
  read it there.

**The front page's sources.** At Logan's word, its paragraphs print without
a source beside each one, and a note in its footer gives every source once.

- Each paragraph is still a `stated()` figure. The same check as About's
  holds it to Logan's approved words, who and when. That check now lives in
  one place, `pages/_settled.py`, for both pages.
- The numbers stage holds the note. A figure on the front page passes
  without its source beside it only if the note gives a label of exactly
  its own fact's. No other page may carry such a note, and the build
  refuses `footer_note` on any other page.
- The footer's own sentence says where the front page's sources are:
  beside each figure, or, for Logan's words, in the note.

**Controls:**

- The front page's own: in each of its eight blocks, a statement planted
  before its content and one after it, and every shape verifier-close
  found on About.
- Three for the note, each refused by name:
  - a ledger figure on the front page, whose label the note doesn't give;
  - the note without the label of the first figure the page prints;
  - a note on Map & Ledger.
- Measured at unit level, on in-memory copies of `pages/_settled.py`: each
  of eight sabotages fails at least one control, on About and on the front
  page alike.

**verifier-front** checked the first version, which was not pushed, and
said NOT READY. Every finding is accepted:

1. The numbers stage let any mark inside a footer go bare, an exemption
   meant for the footer's own pins and date. The front page's note sits in
   its footer, so a bare figure there passed every stage. Now only the
   footer's own figures go bare: each pin's commit, a private pin's
   visibility, and the snapshot's date.
2. The same exemption let any page print a bare figure inside a footer of
   its own, in its body. That was true before this change too. A page now
   has one footer, the site's.
3. The three narrowed phrases had no record of the message proposing
   them. Logan has confirmed them as printed.
4. The front page's footer sentence said every figure above it names its
   source in the note, but the header's figures name theirs beside them.
   It now says both.
5. README's sentence left out the standing exceptions: the list under the
   map, and the footer's own figures. It now lists them with the front
   page's note.

Its side notes, each taken:

- A class is now split on HTML's own whitespace, as a browser splits it.
  `str.split()` also splits on a no-break space.
- A label must take one of the shapes the build writes, both ways round.
  The front page's note matches labels by their text. The rule is
  described under verifier-front's third verdict below.
- `validate()` now requires a front page and a Map & Ledger page. A
  missing map page is now held by a control.
- The note now also credits PrettyCloud for the carpenter paragraph.
- Two sentences here and in `front.py` said the page leads to one page
  only, and a comment said the build reads PrettyCloud's about page. All
  three are corrected.

**New controls,** each refused by name:

- a ledger figure printed bare in the front page's note;
- the same in the site footer of Map & Ledger;
- a footer of a page's own, in its body;
- a figure that is not a statement, labelled as Logan's word;
- the map's page deleted, with dossiers still published;
- no front page;
- the front page published under another name;
- a footer note on a page other than the front page.

Two existing seam controls now name the rule they exercise.

**verifier-front again,** on the second version, which was not pushed:
NOT READY, one finding, accepted. The rule on a statement's label read
two exact prefixes. "Stated by", and a no-break space after "stated",
each published a sentence Logan never said on About, labelled as his
word, and every stage passed.

- The label was then read folded: compatibility form, case, and every
  kind of whitespace as one space, with either phrase anywhere in it
  making it a statement's label.

**verifier-front's third verdict,** on that folded rule, also not pushed:
NOT READY, both findings accepted.

1. Small capitals, and a braille blank in place of the space, still
   passed. Unicode folds neither to "stated by". So the rule refused a
   list of spellings, and it fell to the next spelling, as such lists have
   all round.
2. The converse passed too, and it predates this change: a statement
   wearing a label that looked like a citation of a repository.

**The rule now allows shapes, both ways round** (`build.label_problems`):

- A statement's label is exactly what `facts.stated` writes: "stated by
  WHO, DATE", or "drafted from WHO's words of DATE, not yet approved".
- Every other label is exactly one of the source shapes `facts.py`
  writes, in ASCII:
  - a pinned repository and a commit, then a path and its lines, two
    paths, `git log` (of a path), or `ls-tree`;
  - "this site's commit", or this site's path and lines;
  - "GitHub snapshot" and a date, with a fork's fixed text, which
    `mapgen.FORK_CREATED` now holds;
  - a bare path.
- Every one of the site's 1737 labels fits.
- "Said by", small capitals, a braille blank, a Latin alpha, and "Logan's
  word" are all refused, as is a statement labelled as a source.
- The control plants ten labels and refuses each by name: nine on a
  figure that is not a statement, among them every spelling
  verifier-front used, and one on a statement.

**verifier-front's fourth verdict,** on that allowlist, also not pushed:
NOT READY, one finding, accepted. Two of the shapes had a free slot:

- **A bare path.** A figure that is not a statement labelled "Logan" read
  as Logan's word.
- **The name in a statement's label.** "stated by HonestFramework
  README.md" read as a source.

Both slots are closed:

- A bare path, or this site's path, must name a file or folder in the
  tree being built. All five the site uses do.
- The name in a statement's label must be on `build.SPEAKERS`, a
  reviewed list. Logan is the only name on it.
- README now states the limit verifier-front noted: a label's shape
  shows its form, not that its fact read that source.
- The control now plants fourteen labels, the new shapes among them,
  and refuses each by name.

**verifier-front's fifth verdict,** on that version, also not pushed:
NOT READY, one finding, accepted. The version claimed no slot was free,
but a repository's path still was. "(cft-fp256 77b8440 Logan)", and
"README.md and Logan" after a repository and commit, read as Logan's
word.

- A repository's path must now look like a path: it holds a dot or a
  slash, or is `LICENSE`. All 23 such paths in today's labels do.
- Whether that path names a file at its pin isn't read by the numbers
  stage, since that would need every clone. README says so.
- This site's own paths are now held to the files git tracks here,
  matched case by case and never through a ".." segment. Before, they
  were held to this machine's folder, where `../work`, `PINS.JSON` and
  the ignored `.cache` all passed: verifier-front's side note.
- The control now plants nineteen labels and refuses each by name.

**verifier-front's sixth verdict,** on that version, also not pushed:
NOT READY, one finding, accepted. The form rule fell to one more
character: "(cft-fp256 77b8440 Logan.)", with a full stop, passed every
stage. Every form rule has been walked past by the next spelling, so a
repository's path is now one of a reviewed list, `build.SOURCE_PATHS`,
kept as `SPEAKERS` is. It holds the 23 paths today's labels name.

- A page that quotes a new file has its path added to the list, or the
  numbers stage refuses the label by name.
- "Logan.", "Logan/", ".Logan", "Logan.said" and "Logan.md" are all
  refused.
- The control now plants twenty-one labels and refuses each by name.

**verifier-front's seventh verdict,** on that version, also not pushed:
NOT READY, one finding, accepted. A printed label is its source part,
then any quoted words, and it may be a link, but the rule read only the
source part. A statement carried a source's citation in its quoted part,
and another's label linked to a source, and every stage passed.

- A statement's record may now carry no quoted part and no link.
  `facts.stated` writes neither, and no statement on the site has either.
- Two more controls plant one of each on a statement, and each is
  refused by name.
- README's limit now also says that a label's quoted words and link
  aren't checked against its source.

`bash verify/run.sh --require-all`: 11 passed, nothing skipped.
`--control` caught 386 of 386.

## 2026-10-08 - round 2: every moved pin at GitHub's main, HonestHarness on Map & Ledger, and each page made the current truth at its pin; parcels on Sonnet, verifiers on Haiku, 8 of 8 planted faults caught

**What Logan asked for** (SPEC decisions 31 to 36): "an update round against
the new information", with "Sonnet models for the parcels and Haiku as
verifiers", and the round's totals kept: parcels, agents, token use and time.
The plan is [ROUND2.md](ROUND2.md). Its verifier, on Haiku, made three passes
before Logan approved it, on 8, then 2, then 2 defects, each checked by the
lead against the records and fixed.

**What moved.** Seven pins, each to GitHub's main on 2026-10-08: cft-fp256
`ab51655`, ParcelRound `f42242e`, Quantum-Film `3a73823`, StoryDocs
`8548802`, and the Mercenaries-Fan-Build organisation's mercs2-modkit
`9acb750`, mercs2-wad-simulator `d18af76` and notes-on-the-released-game
`dac773d`. HonestHarness is pinned at `b310f82`, its main. The snapshot is
`sources/github-2026-10-08-1345.json`.

**What changed:**

- **P0**, the lead's (`05413b2`): the pins and the snapshot. Logan's line of
  2026-09-29 on cft-fp256's revision-7 round, which the build refused once
  the pin moved, is replaced under decision 36 by cft-fp256's newest ledger
  entry at its pin. Verify's three quotes are read again at the pin.
  HonestHarness has a row on Map & Ledger, and a node and three edges on the
  map. ParcelRound's check is its own gate, `tools/check_method.py`.
- **P1**, cft-fp256's pages: the dossier's record since 2026-09-23, the
  contract's profile, and the exp2 tie as a kept failure; Verify's gate
  budget quoted whole; the language and the certificates on the Determinism
  thread.
- **P2**, the two methods: ParcelRound's gate, ADOPTION.md and case studies
  5 and 6, on its dossier and on the Method page.
- **P3**, Quantum-Film: its round 3 on IBM hardware in the dossier, and one
  print on the Film thread, ibm_kingston's law job, its caption held to its
  records by a check, and the hardware's agreement beside its shortfall.
- **P4**, the Preservation thread: the community Modkit, and the
  organisation's pinned repositories in their READMEs' own words.

**Corrections to what the site had published,** found by this round's
parcels and verifiers. The round's ledger gives each with the line that
shows it.

- ParcelRound's dossier said "the method has no build of its own to gate",
  false since its round 6. Three of its items were never true: they sent a
  reader to CASE-STUDY.md for a timeline, timestamps, cited commits and a
  recount it doesn't hold (P2).
- HonestFramework's dossier said its claims were "all re-checked in under a
  second", which no source says (P2).
- cft-fp256's dossier said `make golden` "needs only Python and, optionally,
  mpmath", where it needs pytest too; and that it compares results against
  the vector sets in `vectors/SHA256SUMS`, which it doesn't, and no gate
  does (P1).
- Verify's lede stated, as the contract, what CONFORMANCE.md says it is
  written for (verifier-P0, P1).
- The Preservation thread's credits caption set Logan's statement inside a
  sentence of its own, "Logan goes by ... in this community", which read
  wrongly and added words he didn't say; and a paragraph opened with a full
  stop (P4).
- The Method page credited the round-2 time measurement to "its own
  accounting", where it was the desktop app's; ParcelRound's dossier called
  P0's listing step "the method's own seam test"; the Film thread said
  StoryDocs touched "half" of the map's other projects, where its arrows
  reach 8 of 17; and the mercs2 count didn't say that it leaves out
  Merc2-Mods-Exp (verifier-P2, verifier-P3, verifier-P4).

**Verified.** Every parcel ran on claude-sonnet-5-5 and every verifier on
claude-haiku-5-5, each read from the agent's own transcript. Each parcel's
verifier worked on a copy of its work holding two planted faults, in a
clone that held no other branch: 8 of 8 caught, each on its first pass. The
keys are in the round's ledger. The lead merged each parcel's own commit by
its SHA, built `public/` again at each merge, and restated what the
verifiers found. `bash verify/run.sh --require-all` on `a4a438c`, the
round's last commit before this entry: 11 passed, nothing skipped;
`--control` caught 393 of 393.

**Known limits:**

- Whether a sentence is the current truth at its pin, and not only true at
  it, is read by a verifier. No stage holds it.
- A verifier on a planted copy could also find a plant by comparing the copy
  with the parcel's design in the round's ledger. All four reports note that
  the design reads otherwise at the planted sentences; each also cites the
  source line its plants contradict, and verifier-P2 writes that it did not
  use the design to find them.
- Quantum-Film's "Last verified" stays at 2026-09-26. Its newest full run
  skipped one stage by name, and the form pins.json declares counts only a
  run with none skipped.

**The lead's slips,** each written in the round's ledger when it was caught:
the plan's first draft, with eight defects; a key written through a Bash
heredoc, whose backslashes didn't survive (CLAUDE.md trap 8), caught before
it wrote anything; the metrics script, which missed the notifications kept
as "attachment" records; three full gates run at once, which slowed their
controls stages to between 15 and 25 minutes; and P0's commit subject, which
counts
its refusals as two where there were four.

## 2026-10-08 - round 2's integration verifier: About and Corrections settled at Logan's word, the map's mercs2 label restated, and a citation the lead had corrected wrongly

The round's integration verifier, on Haiku, read the lead's merges, restates
and records from the seam commit to the previous entry. It made each merge
again from its parents with `git merge-tree`, and found every source path
merged cleanly and no planted fault on the branch. Its full gate on the
previous entry's commit passed. It found four things, each checked by the
lead against the source:

- **The map's family label** read "22 mercs2 repositories", drawn beside
  Merc2-Mods-Exp, which the count leaves out: the scope this round had
  already restated in two sentences. It now reads "22 other mercs2 repos".
  The longer "other mercs2 repositories" ran past the map's edge on a phone.
- **About** said the Preservation thread credits "everyone who has worked on
  it directly", where the thread now covers only the repositories it reads.
  About is Logan's approved text, so he was asked: "Narrow it to match"
  (SPEC decision 37). It now says the thread credits "every contributor to
  the repositories it reads".
- **Corrections' fourth gap,** "clause readings in COMPLIANCE", which the
  spec names, had been left out since round 1, because COMPLIANCE.md calls
  none of its readings open to dispute. Logan was asked: "Show it, with its
  evidence" (SPEC decision 38). The page now shows it first, quoting
  COMPLIANCE.md's rows for clauses 9.3 and 9.4 at cft-fp256's pin.
- **A citation the lead corrected wrongly.** The merge of P1's work says the
  digests quote "sits at CONFORMANCE.md lines 317 to 319, not 312 and 316".
  At `ab51655` the known-limit quote starts at line 312, and the sentence
  after it at the end of line 316: P1's citation was right. The lead had
  taken a verifier's reading of those lines without opening them. The merge
  message stands, corrected here.

The verifier also noted that "ESP" in the Film thread's quote of the
pre-registration is not defined on the page; that stands as a note.

`bash verify/run.sh --require-all`: 11 passed, nothing skipped.
`--control` caught 393 of 393.

## 2026-10-08 - round 2's case study and its archived ledger; and a correction to round 2's entry: no three gates ran at once

**What is added.** Round 2's case study, `docs/ROUND2-CASE-STUDY.md`: what
happened, the yield of the planted faults, and the round's cost per agent,
measured from the session's transcripts. And the round's ledger, archived
byte for byte in `docs/round2-ledger/`: every agent's file, the briefs, the
four keys and the scripts. `.gitattributes` stores that directory as its
files are, since one of them holds a carriage return that the repository's
line-ending rule would have removed. A verifier on Haiku, verifier-CS, read
the case study's first version, found six wrong answers in it and eleven
sentences to restate, and each was taken before this entry.

**A correction to the entry "2026-10-08 - round 2: every moved pin at
GitHub's main, ...".** Its list of the lead's slips says "three full gates
run at once, which slowed their controls stages to between 15 and 25
minutes". The gates' own times show otherwise. The gate on `e349b1a` ran its
controls stage from about 16:29:40 to 16:44:17, while parcels were building
and checking in their own copies, and it took 877 s; the two planted copies'
gates, which began at 16:44:11, ran side by side and took about 1,490 s each
on that stage. Alone it takes about 190 s. CLAUDE.md's trap 19 says to run
the full gate alone.

## 2026-10-08 - a correction to the previous entry: the gates' controls stages never overlapped, though three gate runs were in progress for 13 seconds; and round 2's list of the lead's slips is partial

The previous entry's heading says "no three gates ran at once". Its own body
gives the times, and they show something narrower. The gate on `e349b1a`
finished its runner's own control at 16:44:24, by its stage record, and the
two planted copies' gates began at 16:44:11: for 13 seconds three gate runs
were in progress. Their controls stages never overlapped: the planted
copies' began at about 16:49, five minutes after the other's had ended.

Round 2's entry lists the lead's slips, and the list is partial. It leaves
out, among others, the plan's control 1 and the message of the plan's third
draft (`10b6b17`), which said `render.render()` refuses a figure typed by
hand, where it passes a plain string through and only the numbers stage
refuses one. The round's case study, `docs/ROUND2-CASE-STUDY.md`, lists every
slip the round's ledger records.

## 2026-10-15 - an unlisted resume page, quoted from the pins; HonestHarness's pin moved to its round 1, and QRO-Crate pinned and on the map; a verifier on Haiku caught both planted faults

**What Logan asked.** On 2026-10-15: "I'd like to add an unlisted resume page,
that way my resume itself is held to the same standards as the rest of my
work. I have a rough draft of a resume, but it still needs work and likely a
bit of sharpening, the initial focus is towards Anthropic Fellows Program.
This is just meant to be a general draft, nothing is finalized about it."
While it was built: "Id also prefer more come from cited sources than my
claims where able", and "You may add the map node for QRO-Crate". SPEC
decisions 42 to 44 hold his words.

**What is added.** `resume.html`, unlisted: it claims no navigation entry and
carries render.NOINDEX. The links stage refuses a link to it from any other
page, relative, or a full address on the site's own hosts. A full address
is cleaned as the URL Standard cleans one and resolved from each of the
site's two hosts, and an http(s) address that lacks its slashes is read with
them too. Its host is read as a browser reads it, and again more broadly.
Most of the page quotes Logan's projects at their pins, each quotation
labelled with its file and line. Four lines are drafted from his draft
resume and carry the draft label: his role, his summary, cft-fp256 as his
experiment, and the Moth Hack result. Its background is Home's
biography and About's first approved sentence, as he approved them.
`--control` holds the new rules with 57 more controls: 32 spellings of a
link to the page, a navigation page marked unlisted, a robots tag other than
noindex, the page seam's two rules, and the resume's own statements held as
About's are.

**What moved.** pins.json: HonestHarness from `b310f82` to `b69ed76`,
GitHub's main, on which its round 1 is merged; QRO-Crate pinned at
`8858978`, its main. Both were GitHub's main when the lead read them with
`gh api` at 19:11 on 2026-10-15. The snapshot is
`sources/github-2026-10-15-1921.json`: 62 repositories, QRO-Crate and two
of the Mercenaries-Fan-Build organisation's new since the last. Map &
Ledger's HonestHarness row is restated at the new pin. QRO-Crate has a row
in Film & photography, a map node and one edge, Quantum-Film underlies
QRO-Crate, quoting its README. Beyond every footer's pins and the snapshot's
date, the other pages change by reading what moved:
- the map on Map & Ledger and on the three thread pages draws QRO-Crate's
  node and edge, and the Film & photography thread lists QRO-Crate among
  its lane's nodes;
- Quantum-Film's dossier lists the edge among its connections;
- Work lists QRO-Crate;
- the Record reads QRO-Crate's ledger;
- Method reads this entry's count of the controls, its newest;
- a label naming HonestHarness's pin names the new one;
- the dossiers' plain-text twins number their figures afresh, since the
  resume's figures come before theirs;
- the stylesheet every page loads gains the resume's rules.

**Verified.** verifier-resume, on claude-haiku-5-5 (read from its own
transcript), read a copy of the work holding two planted faults, in a clone
holding no other branch. The key's sha256,
`d687ba7821ce03fc6bc0bc08da56ce5b8d05a09fff501206c612dacf8906a1c8`, was
recorded at 19:43:10, before its dispatch at 19:45:58. It caught both on its
first pass: R-1, "ParcelRound's fifth round" for "sixth" on the page, and
R-2, SPEC 44's "Determinism lane" for "Film & photography lane". The first
planted copy sat on the work's own commit, so a diff would have shown both
plants; it was made again as one commit on main before the dispatch.

Its real findings, each checked at its source before it was taken:
- **W2, a wrong answer, over two passes:** full addresses on the site's
  hosts that reached the page past the links stage. Pass 1 found a
  percent-encoded or fullwidth host, backslashes and a trailing dot; its
  dot-segment forms the lead had already found and fixed in `e3b59c2`.
  Pass 2 found IDNA's full stops and ignorable code points in a host. Pass
  1's were answered in `68450d3`, and pass 2's in `de03335`. The lead's own
  forms joined them: an http(s) address without its slashes, and U+180F,
  which Python's Unicode 3.2 IDNA tables pass and a browser's current
  tables delete.
- **R1 to R4, restates, taken in `68450d3`:**
  - the Atlas line said the stock was printed on Atlas;
  - QRO-Crate's three listed parts read as all six;
  - the IBM result left out its first sentence;
  - "strong models" was dropped.
- **Notes taken:**
  - the page's note on its quotations;
  - Map & Ledger's "nothing after it yet";
  - two forms missing from the controls;
  - `ascii()` for every address the links stage prints;
  - ParcelRound's reason, quoted as its README gives it.
- **Notes not taken:**
  - N-P2-4 misread `68450d3`'s message, which reads "_own_page() gave way to
    _own_pages()".
  - N-P2-3 read a key in a commit message, after the one verifier on a
    planted copy had reported, as a breach of ParcelRound's proposed rule
    on keys. That proposal keeps keys out of the ledger only until every
    verifier on a planted copy in the round has reported, later waves'
    included.

The lead's own findings, logged before the first report:
- an address with no extension, with dot segments, or with a doubled slash;
- the page's note, which said every line names a file and line;
- two parts of Logan's draft the page had left out: cft-fp256 as his
  experiment, and the methods' origin in cft-fp256's rounds;
- "facts.json names it", which was false. MANIFEST names the page, and
  facts.json holds its figures.

The gate on `68450d3` failed at its controls stage, on a crash printing the
fullwidth control's address to the console; `ddb9b8b` fixed it.

**Pass 3, on `de03335`: READY.** Its sweep used Node 22.19.0's URL parser,
with Unicode 16.0. It put every code point outside ASCII in place of each
letter and dot of `loganw.dev`, and of the first of each letter of the
GitHub host, and inserted each at four places in the host. A browser sends
1,604 of those spellings to a site host, 1,080 of them insertions of 270
code points a browser deletes. The links stage refused all 1,604, and as
many again percent-encoded. It refused none of 20 links it should pass: to
other pages and hosts, from the page to itself, and to an email address. The
verifier withdrew N-P2-4, its misreading, and its wording of N-P2-3. One
restate was taken: README and SPEC 42 said a host is read "more broadly than
a browser reads it" through both readings, where only the one that drops
every character outside ASCII is broader. Two of its notes correct
`de03335`'s message, which stands as written:
- NFKC maps U+FF0E to a dot, so its "NFKC does neither" is wrong of that one.
- The rule on planted-fault keys is a proposal of ParcelRound's sixth case
  study (`CASE-STUDY-6.md:346`), still pending in its `ADOPTION.md`, not a
  rule of its METHOD.md. It keeps keys out of the ledger until every
  verifier on a planted copy in the round has reported, later waves'
  included.

**The gate.** `bash verify/run.sh --require-all` on `de03335`: VERDICT: PASS,
nothing skipped; 11 passed; `--control` caught 450 of 450.

**Cost**, from the session's transcripts, from Logan's request at 19:07:13
to 21:11:46, 125 minutes of wall clock. Round 2's script measured it, with
this work's agent prefix, "RES ":

| agent | model | runs | minutes | tool uses | output | fresh | cache reads |
|---|---|---:|---:|---:|---:|---:|---:|
| verifier-resume | claude-haiku-5-5 | 3 | 64 | 207 | 543 k | 2.3 M | 86.0 M |
| the lead | claude-opus-5-5 | - | 125 (wall) | 238 | 260 k | 790 k | 67.2 M |
| all | | 3 | 64 | 445 | 803 k | 3.1 M | 153.2 M |

Fresh tokens are input, cache writes and output. The "all" row's minutes are
the verifier's; the lead's are wall clock, and are not added to them. The
verifier wrote 67.6% of the output. A notification's "subagent_tokens" is
the context at the run's end (769,751 after pass 3), not usage. The
verifier of this entry ran after it was written, and is not counted here.

Pass 2's report listed seven notes still open from pass 1. Three are
answered under "Left with Logan" below. Four stand as they are, three of
them from pass 1's messages rather than its report:
- two of Logan's approved sentences side by side, "no formal training in
  computing" and "one month of formal computer science";
- the stamp's pages built, which counts navigation entries with a page;
- the group's month, read from ParcelRound, the earliest of the three;
- Mercenaries2's README's notice that its mod development moved.

Pass 1's report has one note of its own, which also stands: the links stage
alone passes a robots tag written two ways, a duplicated attribute and
another crawler's name, which the local-only stage refuses.

**verifier-record**, on Haiku, read this entry against the lead's log, the
verifier's reports, the key, the gate's records and the transcripts. Its
first pass found two wrong answers, the dispatch's time and the cost's
window, four restates and seven notes, each taken here before the entry
reached main. Its second pass found that pass 1's notes were listed from
pass 2's report, not pass 1's, and that this entry's sentence on how an
address is read still had the README's old words; both were taken. Its
wrong answer there, that the lead never read the two repositories' main,
was not taken, and it withdrew it: the lead's read is in its transcript at
19:11.

**Left with Logan:**
- Approving the four drafted lines as printed, or changing them. The
  summary's "research" and its sentence on what makes the work workable
  are the lead's sharpening of his draft.
- The Moth Hack line. No text in Quantum-Film's repository at its pin
  records the win. The entry is "Expert challenge #9" in its README, which
  also says the entry is "not a candidate for cash prizes", and the line
  sits beside that entry.
- Whether commits should carry a noreply author address. Every commit on
  main carries his git author address in its metadata, which the privacy
  stage's address check does not read.
- Whether to push.

## 2026-10-16 - the resume pushed; then its printout, a plain PDF built from its text twin, its sources shown on request, and Logan's statements on it approved; a verifier on Haiku caught both planted faults

**The push.** At Logan's word, "Go ahead and push it", main moved from
`580352f` to `e56a7b4`, after `bash verify/run.sh --require-all` passed on
it: VERDICT: PASS, nothing skipped; 450 controls caught. The site's
workflow passed its gate and deployed. Live, every published file but
BUILD was byte-identical to the build, and BUILD named `e56a7b4`.

**What Logan asked next** (SPEC decisions 45 and 46): "This looks good, the
only 2 minor changes is adjusting to have a pdf output (without all the
styling, more in line with the draft I sent just to have a 'basic'
printout, note in simple monospace type at the bottom that the pdf is built
not written with a link back) and if its possible a 'citations toggle',
where all the lengthy citation marks are hidden to make reading easier.
Perhaps replacing with a simpler dashed underline that on hover shows the
full line? I feel the full citations everywhere may be 'too much' for a
resume, constantly interrupted by citation marks". Then: "Also statements
by me are approved"; "The plain PDF may also need its quotation marks
stripped, as without the citations, the large amount of them can be a bit
confusing. We can also return the links below the projects (The quick
"where to look" links), as well as add a page break before Quantum-film as
it splits it there."; and, asked whether the PDF's "Where to look first"
links should be underlined or left plain like the rest, "Underlined for
clarity".

**What is added.**
- The resume reads without its sources first. Each figure in the resume
  itself, the page's `div.cv`, is underlined and carries its own label as
  a tooltip. The labels beside those figures are hidden until a reader
  opens "Show every source beside its line" (`css_hides.json` names
  `.cv .src`). The header's stamp keeps its labels in view, and the footer
  prints its figures bare, as on every page.
- The numbers stage holds a title on a figure, or inside one, to exactly
  that figure's label. It refuses a figure that carries no tooltip of its
  own when a `css_hides.json` entry lets the stylesheet hide its label.
  Such an entry is one selector written `.X .src`, whose scope that rule
  reads; any other entry naming `src`, and any list of selectors, is
  refused. A label carries the class `src` and no other, and nothing
  inside it carries a class, so any other entry that hides a label hides
  the figure beside it too. A rule the hiding check doesn't read, such as
  one placing a label off screen, needs no entry, as on every page: the
  README states it as a limit, under Styles.
- `site/printout.py` reads the resume's markup into a text twin,
  `resume.txt`, and writes `resume.pdf` from the twin alone, laid out like
  Logan's draft: Helvetica, the dates set right, each project kept on one
  page when it fits, and a note at its foot in Courier linking back to the
  page. It prints no source labels, and none of the quotation marks the
  page sets straight around a quotation. Every link in it is underlined:
  the question named the "Where to look first" links, and the lead
  underlined the rest alike.
- The numbers stage refuses a PDF that isn't exactly what the writer makes
  from its twin. A PDF is published only under a printout's flat,
  lower-case name. The links stage reads the links text files outside
  `fonts/` write, and only a page's own printout and twin may link to it
  while it is unlisted.
- Logan's four statements on the page, his role, his summary, cft-fp256 as
  his experiment and the Moth Hack result, are stated by Logan,
  2026-10-16, and settled.
- `--control` holds it with 35 more controls than main's 450.

**Verified.** verifier-print, on claude-haiku-5-5 (read from its own
transcript), read a copy of the work holding two planted faults, in a clone
holding no other branch. The key's sha256,
`f981570a1b514c7f1c5c1c98ffa080d771b0b1382ad95a8f4de2b8ca22745338`, was
recorded at 04:17:25, before its dispatch at 04:17:55. It caught both on
its first pass: P-1, a toggle whose selector never showed a label, and
P-2, the README naming the links stage for the tooltip rule.

Its real findings, each checked at its source before it was taken:
- **Pass 1.** A PDF named in upper case was never read; a text file could
  link to the resume; a title inside a figure was not held; the reader
  dropped the page's how paragraph and the look lines whole; the PDF's
  note and the page's description claimed every line was sourced. Four
  latent cases each now refuse by name.
- **Pass 2.** W1: the reader's quotation-mark rule took marks in shapes the
  page doesn't make, so it became a state machine with the shapes as
  controls. W2: a figure with no tooltip of its own would show an
  ancestor's, so a figure whose label may be hidden must carry its own.
  Five restates of the records were taken. The lead's first form of the
  W2 rule caught the header's three figures, whose labels are never
  hidden, and was scoped to the labels `css_hides.json` may hide.
- **Pass 3**, its last. W3-1: the tooltip rule read only the `.X .src`
  shape of label-hiding entry. Under the lead's three-pass cap it went to
  Logan, with the lead's fix, `528bb49`. Its six notes were taken.

The lead's own, before the first report:
- the bullet of an item that broke across a page landed on the next page;
- the twin, built inside the page's render, broke the page's own controls.

**The record's verifier.** verifier-record2, on claude-haiku-5-5, read this
entry, `9177ae1` and `528bb49`. Its first pass found the fix short: W-1,
`528bb49` read only an entry's last class, so a list, `.cv .src, .x`, hid
the resume's labels and was no scope of the tooltip rule, while the README
said an entry of any other shape was refused. `8daec16` refuses a list,
and any other entry naming `src` that isn't `.X .src`. While fixing it,
the lead found that a label carrying a second class could be hidden by an
entry that never names `src`, so a label now carries `src` alone and
nothing inside it a class. Of verifier-record2's notes, the twin now
refuses a line with nothing to print, and verifier-print's N3-1 has its
control. verifier-record2 also found this entry's first form wrong twice:
it placed a pass-2 bullet before the first report, and its cost counted
the call that measured it. It also restated the question Logan answered on
underlines.

Its second pass tried 23 ways to hide a label, and a control. Every list,
compound, pseudo-class, attribute, escape, second-class and classed-child
shape was refused, and it found two claims wider than the checks:
- W-4, on the claim that no entry that doesn't name `src` could hide a
  label: an entry for a class around the resume hides its labels, with
  their figures.
- W-5, on the claim that a figure whose label the stylesheet may hide must
  carry a tooltip: the rule reads only `css_hides.json`'s entries, and a
  rule the hiding check doesn't read, such as one placing labels off
  screen, needs none.

`8cf32e8` makes each claim say what its rule reads, and has the page's
reader refuse what the twin refuses as blank, a soft hyphen alone
included; `8daec16`'s message had said the two already agreed (its R-2).

Its third pass, its last, found two more wrong answers, which go to Logan
under the lead's three-pass cap:
- W-6, on the claim that each figure on the page is underlined and
  carries a tooltip: the 58 in the resume itself do, while the header's
  stamp keeps its three labels in view and the footer prints its 26
  figures bare.
- W-7, on the claim that the reader and the twin refuse the same blank
  text: the twin took a project line's bar as nothing and the reader
  didn't, so a paragraph of a bar alone passed the reader, though the
  build still refused it through the twin.

`48aff18` is the lead's fix for each. The README says which figures carry
tooltips, and `printout.blank` holds the bar rule for both, with a control
on each side. No verifier has read it.

Each finding was checked at its source and is answered here, except pass
1's note N-2, which stands as `site/pages/resume.py` documents it.

**The gate.** `bash verify/run.sh --require-all` on `48aff18`, the work's
last commit before this entry: VERDICT: PASS, nothing skipped; 11 passed;
`--control` caught 485 of 485.

**Cost**, from the session's transcripts, from Logan's request at 03:48:14
to 08:12:08, 264 minutes of wall clock, by round 2's script with this work's
prefix, "RES ", in a window that ends before the run that measured it:

| agent | model | runs | minutes | tool uses | output | fresh | cache reads |
|---|---|---:|---:|---:|---:|---:|---:|
| verifier-print | claude-haiku-5-5 | 3 | 64 | 180 | 557 k | 3.1 M | 69.9 M |
| verifier-record2 | claude-haiku-5-5 | 3 | 82 | 289 | 634 k | 2.8 M | 167.3 M |
| the lead | claude-opus-5-5 | - | 264 (wall) | 267 | 315 k | 829 k | 122.2 M |
| all | | 6 | 147 | 736 | 1.5 M | 6.7 M | 359.3 M |

The "all" row's minutes are the verifiers'; the lead's are wall clock, and
are not added to them. The verifiers wrote 79.1% of the output.

**Left with Logan:**
- W3-1's fix: the stricter rule, which the lead made, widened after
  verifier-record2's W-1, and stated as its rule reads after its W-4 and
  W-5. An entry that may hide a label and not its figure is one `.X .src`;
  a rule the hiding check doesn't read stays a stated limit.
- W-6 and W-7, from verifier-record2's last pass, and the lead's fixes in
  `48aff18`, which no verifier has read.
- Every link in the PDF underlined, where the question named the "Where to
  look first" links.

At 06:12, before the verifier had reported, Logan wrote: "You can push
once the verifier and final gate finish". Its last pass ended NOT READY,
so the push waits on his word.

## 2026-10-31 - round 3: cft-fp256 at 19de866, with its nightly sweep and issue 1; softfloat-bootstrap and muse-softfloat on Map & Ledger and the map; Muse counted; parcels on Sonnet, verifiers on Haiku, 5 of 6 planted faults caught

**First, what the entry of 2026-10-16 left waiting on Logan's word.** He
answered at 08:42 that day, through the question tool: "Push now
(Recommended)", for `797f588` with the lead's fixes for W-6 and W-7, and
"Every link (Recommended)", so all ten of the PDF's links stay underlined.
Main moved from `e56a7b4` to `797f588`, a fast-forward, and `48aff18`, those
fixes, went live with no verifier having read it. The site's workflow, run
38926087470, passed its gate, and its deploy failed: deploy-pages found no
`github-pages` artifact 0.3 s after the upload. The failed job's re-run,
attempt 2, uploaded a second artifact, and deploy-pages refused two of the
same name. Deleting them was Logan's to do, and he wrote: "I'm at work so
unable to run them, you have permission to execute the commands, I've
reviewed them." The lead checked each artifact first (each was exactly
`public/` at `797f588`), deleted both, and re-ran the job; attempt 3 passed
its gate and deployed. Live, BUILD named `797f588`, and every other
published file, 42 of 42, was byte-identical to the build. That work's
ledger, `loganw-dev-resume-ledger/lead.md`, holds each step's time.

**The cleanup of 2026-10-31,** at Logan's word: "Go ahead with the cleanup".
Each branch, worktree and clone was checked first: no commit held only
there, nothing untracked but ignored build and run output, and no process
running in it. The branches' tips that main did not hold, plants included,
were bundled first, and `git bundle verify` passed on the bundle
(`leftover-branches-2026-10-31.bundle`, in the same ledger). Then nine
branches were deleted, the worktrees pruned, and the two plant worktrees and
six verifier clones moved to the Recycle Bin, not deleted. Emptying it is
Logan's. loganw.dev then held main alone, at `797f588`.

**What Logan asked for** (SPEC decisions 47 to 56): "Go ahead with the
cleanup, then we will update the site with a couple new projects, a
bootstrap kit and a muse-softfloat hackathon project, as well as updating
the cft information (it has a new nightly page which shows quite a bit
about a nightly case sweep, as well as a separate project which found an
issue in the golden model that can go to the corrections page)". The plan
is [ROUND3.md](ROUND3.md). Its verifier, on Haiku, made three passes before
Logan approved draft 4: on four defects, then one, then one stamp the
record lacked. The lead checked each defect against the records and fixed
it.

**What moved.** cft-fp256's pin went from `ab51655` to `19de866`. Two new
pins: softfloat-bootstrap at `a23a0ff` and muse-softfloat at `a2241fc`. Each
of the three was its repository's GitHub main when the snapshot was taken,
and the two new ones are read
from the site's own clones (CLAUDE.md trap 9). The snapshot is
`sources/github-2026-10-31-0530.json`. The gate's Python is 3.12.15
(decision 54), after the full gate passed under it on main's tree. QRO-Crate
and the three Preservation repositories stay at their pins (decision 51).

**What changed:**

- **P0**, the lead's (`0e87fc2`, `2f52525` and `f57c22e`; `2cbb7e7` for the
  resume; `c5e5e79` and `52983e0` for its verifier; and the seam, `90e36ef`
  and `6eff67b`):
  - the pins and the snapshot;
  - a Map & Ledger row each for the two new projects, and two nodes and six
    edges in the map's Determinism lane, each edge quoting its own file;
  - the agent-credit rule counts Muse (decision 50), with its own controls,
    and its limits are in SPEC section 4;
  - About names Muse (decision 53);
  - the resume cites the card's 61-hour stress run and the nightly sweep's
    totals, dated to the newest night (decision 55);
  - every quote the pin's move broke, read again at it;
  - the map's layout, widened for the lane's new nodes.
- **P1**, cft-fp256's dossier:
  - Verified gains eight rows after 2026-10-06. The last four are the
    lead's, after verifier-P1, and they run to 2026-10-30's, in which sin,
    cos and tan are built at all four formats.
  - The nightly sweep follows, through night 10. Its figures are read from
    `site/nightly.json` at the pin, through a new fact that refuses a key
    the file lacks.
  - Issue 1 is a kept failure, fixed by the merge `48e2aa22`.
  - The contract sets two lines side by side, CONFORMANCE.md's "none moved"
    and the entry's eight moved published records, and settles neither.
  - The golden step's cost is the runner's timing on the build box.
- **P2**, Verify and the Determinism thread:
  - Verify keeps its order and drops "cheapest first" (decision 56). Each
    check's cost says where and when it was measured, where its source says.
  - `make golden`'s cost is the runner's timing, given as the runner's.
    After verifier-P2, the lead put make golden's own Makefile line beside
    it, and the Makefile is now a listed source path.
  - The browser replay's module is said to have been stale from 2026-10-22
    until its rebuild.
  - Among what the gates did not reach is a later shared defect, issue 1.
  - The thread gains the lane's two new projects, in their READMEs' words,
    and cft-fp256's record of the audit.
- **P3**, Corrections and Method:
  - Corrections gains issue 1's row (decision 49). Each quote and figure in
    it is read from its one entry of cft-fp256's ledger, and its fix is
    checked against cft-fp256's history; the signature row stays pending.
  - Method's count sentence says "Claude, Gemini or Muse", and a sentence
    gives muse-softfloat's trailers.

**A correction to what the site had published:** cft-fp256's dossier's
Provenance has left out two files the page reads, `docs/COMPATIBILITY.md`
and `vectors/SHA256SUMS`, since before this round (verifier-P1). Everything
else the round changed follows the new pin or Logan's decisions.

**Verified.** Every parcel ran on claude-sonnet-5-5 and every verifier on
claude-haiku-5-5, each read from the agent's own transcript. Each parcel's
verifier worked on a copy of its work holding two planted faults, in a clone
that held no other branch: 5 of 6 were caught, all on first passes. The one
passed was Verify's "rebuilt with every change to the library", set beside
the quote that the module was stale from 2026-10-22. verifier-P2 took the
README's standing rule, "as every change to its sources requires", for the
module's history. Every plant was of one kind, the words around a quote,
which no stage reads. The keys are in the round's ledger.

A planted-copy verifier's report stayed out of the round's ledger until the
last of them had reported, so that no report could show another verifier
where its plants were. That rule is the lead's addition to round 2's.

The lead merged each parcel's own commit by its SHA, rebuilt `public/` at
each merge, ran the full gate after each merge, and restated what the
verifiers found. Each verifier's later passes were scoped to the lead's
restates, and verifier-P3, verifier-P2 and verifier-P1 were each READY on
its third. `bash verify/run.sh --require-all` on `4bcc3d0`, the round's last
commit before this entry: VERDICT: PASS, nothing skipped; 11 passed;
`--control` caught 512 of 512.

**Known limits:**

- Whether the words around a quote say only what the quote says is read by
  a verifier. No stage holds it.
- Corrections' issue-1 row reads its date from the same heading as its
  other cells, and nothing else ties them. `check_row_words` is lexical.
- Method's Muse reader refuses a name with an ASCII "@". An address spelled
  out in words passes the local-only stage, which CLAUDE.md states as a limit
  (trap 14).
- The dossier's nightly figures are the pin's, through night 10, and the
  live page goes on. Its reader would cite a same-named key with the same
  value, written earlier in a sibling object, in place of the right one. At
  the pin, each figure is cited at its own key's line.
- `_dossier.kept_failure` checks that a commit exists and that the pin
  descends from it, not that it is the fix.
- An entry of another repository's ledger, cited by its line, is re-pointed
  silently if a pin's move puts another heading on that line.

**The lead's slips,** each written in the round's ledger when it was caught:
- **Times typed instead of read,** four of them: two in one entry, one in
  SPEC caught before its commit, and one in a message to a verifier.
- **Two claims too wide for their sources:** the plan's first draft calling
  two private repositories new, and the claim that no file at the pin says
  cft-fp256's profile stepped. That second claim reached two parcels'
  comments through the round's ledger and a message.
- **Records taken unchecked or misread:**
  - two parcels' claims recorded unchecked: that one parcel's quotes had
    the same words at both pins, and that another's rows were those its
    brief named;
  - `git log -S` read as the date of a line's last change;
  - "one worker" in a question to Logan, which no source says;
  - a ledger description of a verifier's entry that the word diff did not
    bear out.
- **Mistakes in its own process:**
  - a tracked file edited while a gate ran;
  - a commit message's figure, amended before it went anywhere;
  - a side note misattributed to its verifier;
  - a gate started outside the runtime's tracking;
  - a verifier's pass scoped to a range that took in a merge;
  - a copy instruction that carried the lead's own note into a verifier's
    file.

**Cost**, from the session's transcripts, from Logan's request at 04:22:42
to 10:24:41, 362 minutes of wall clock, by round 2's script with this
round's prefix, "R3 ", in a window that ends before the run that measured
it:

| agent | model | runs | minutes | tool uses | output | fresh | cache reads |
|---|---|---:|---:|---:|---:|---:|---:|
| verifier-plan | claude-haiku-5-5 | 3 | 48 | 127 | 542 k | 1.8 M | 35.6 M |
| verifier-P0 | claude-haiku-5-5 | 3 | 54 | 172 | 552 k | 2.5 M | 51.7 M |
| P1 | claude-sonnet-5-5 | 2 | 80 | 239 | 331 k | 1.7 M | 107.9 M |
| P2 | claude-sonnet-5-5 | 2 | 97 | 262 | 399 k | 1.9 M | 125.2 M |
| P3 | claude-sonnet-5-5 | 2 | 57 | 182 | 312 k | 1.3 M | 54.2 M |
| verifier-P1 | claude-haiku-5-5 | 3 | 41 | 98 | 483 k | 1.5 M | 32.1 M |
| verifier-P2 | claude-haiku-5-5 | 3 | 37 | 89 | 406 k | 1.4 M | 19.5 M |
| verifier-P3 | claude-haiku-5-5 | 3 | 45 | 105 | 413 k | 1.9 M | 36.8 M |
| the lead | claude-opus-5-5 | - | 362 (wall) | 757 | 736 k | 2.1 M | 276.1 M |
| all | | 21 | 460 | 2031 | 4.2 M | 16.2 M | 739.1 M |

Fresh tokens are input, cache writes and output. The "all" row's minutes
are the parcels' and the verifiers'; the lead's are wall clock, and are not
added to them. The verifiers wrote 57.4% of the output, the parcels 25.0%
and the lead 17.6%. A parcel's two runs are its design and its build. The
integration verifier comes after this entry, so it is not in the table.

**Left with Logan:**
- The push: main to round3's tip, at his word.
- For cft-fp256's own session, findings about cft-fp256 that the site quotes
  and does not settle:
  - CONFORMANCE.md says "The tree is at profile 3.1 (2026-10-13), a minor
    step: cases added, none moved". Issue 1's entry says eight published
    records moved, which by the same document's rule is a major step.
  - CLAUDE.md's budget lines keep time figures written on 2026-09-12, when
    the quick budget chose 24 of 37 stages; at the pin it chooses 31 of 53.
    The box's full-budget gates took 181 to 198 minutes for 36 of 44 stages
    (VALIDATION.md:20886, :21353, :21762 and :22643 at the pin).
  - VERIFICATION.md's golden row still gives September's cells.
  - README.md (lines 436 to 439) still calls sin, cos and tan "the next
    build", where the record has them built at all four formats on
    2026-10-30 (verifier-P1).
- His call, from the verifiers' side notes:
  - the dossiers' "Cheapest first;" over their attack lists, the spec's
    wording (SPEC section 1), after decision 56 dropped it from Verify;
  - issue 1's first known limit, "the gate ran on the desktop, not on the
    box", which neither Corrections nor the dossier quotes;
  - the Determinism thread's budget figures, which name no machine or date;
  - Verify's `cardstress` stage, listed just above the sentence that the
    card's nightly run is none of the checks.
- Gaps that cft-fp256's record names and Corrections' "Where I'd attack
  first" does not, which P3 listed and did not add, since the gap list is
  his (decision 36):
  - DETERMINISM.md's one row where the contract departs from RISC-V, fma(inf,
    0, quiet NaN), "planned for the next RTL revision";
  - issue 1's known limits;
  - CONFORMANCE.md's "none moved" against the entry's eight moved records.
- Where the round's ledger is archived, and the plant branches, which are
  bundled and deleted at the round's end.

## 2026-10-31 - round 3's integration verifier: one figure of the round's entry cited to lines that do not hold it, and two of its phrases restated; the rest it checked holds

**verifier-I**, on Haiku, read the lead's own work on `round3` from
`6eff67b` to `33dc465`:
- **the three merges**, made again from their parents with `git merge-tree`.
  At each, every path outside `public/` is as the merge of its parents gives
  it, and `--check` passes;
- **each merge's second parent**, the parcel's own commit. No plant's new
  text is on `round3`, but for the one the round's entry quotes in telling
  of it;
- **each restate**, against its source at the pin;
- **the round's entry**, sentence by sentence and figure by figure:
  - its cost table, run again from the transcripts;
  - its account of the push and the cleanup, against the resume work's
    ledger;
- **SPEC's decisions 47 to 56**, against the round's ledger's record of
  Logan's words;
- **the published pages**, read together for a sentence that two merges
  made false. It found none;
- **the full gate**, which it ran itself on `33dc465` after the lead's:
  VERDICT: PASS, nothing skipped; `--control` caught 512 of 512.

**What it found.** The round's entry says the box's full-budget gates "took
181 to 198 minutes for 36 of 44 stages (VALIDATION.md:20886, :21353, :21762
and :22643 at the pin)". Those lines hold the minutes and the 36 stages
run. The 44 is at :21354, "36 and 8 make the budget's 44", which the entry
does not cite. So the sentence's lines are :20886, :21353, :21354, :21762
and :22643.

**Two of the entry's phrases, restated:**
- **"The golden step's cost is the runner's timing on the build box."** The
  build box is amd-arc-box, as the pages name it, and as cft-fp256's record
  does (VALIDATION.md:26110 at the pin).
- **"Each of the three was its repository's GitHub main when the snapshot
  was taken."** The snapshot records each pin's commit, not the branch it
  was on. The lead read each repository's main with `gh api` from 05:01 to
  05:02 that morning, and each was the commit pinned. The snapshot followed
  at 05:30. The round's ledger records both.

**Its notes, left as they are:**
- P0 changed SPEC's list of its sections. Section 2 was "Logan's decisions,
  that day, on 2026-09-30 and on 2026-10-08", and is now "from that day to
  2026-10-31". Those are the lead's words, not Logan's.
- verifier-I, like verifier-P2, read some of the round's ledger by search,
  and not whole at each of the README's three moments.

## 2026-10-31 - round 3's integration verifier, its second pass: when the lead read the two new repositories' mains

**verifier-I's second pass** read the entry before this one against its
sources. One sentence of it is wrong: "The lead read each repository's main
with `gh api` from 05:01 to 05:02 that morning, and each was the commit
pinned". That run compared the pins already in pins.json with their default
branches, and cft-fp256's was `19de866`. softfloat-bootstrap and
muse-softfloat were not yet pins. The lead read their mains at 04:30, with
`gh api repos/loganw234/<name>/commits/HEAD`, as `a23a0ff` and `a2241fc`.
The round's ledger now records that read with its time; until this pass it
gave the two mains without when or how they were read. GitHub's
default-branch heads, which verifier-I read at its pass, are the three pins.
The rest of that entry holds, and the round's entry, read with both, says
nothing false.

## 2026-10-31 - round 3 pushed at Logan's word and live byte for byte; its integration verifier READY on its third pass; its ledger archived as docs/round3-ledger/; two slips after the round's entry

**The integration verifier's third pass**, its last, read the entry before
this one sentence by sentence against its sources: READY. The entries of
the second and third pass, read with the round's entry, say nothing false.
Its one note is on wording: "cft-fp256's was `19de866`" means cft-fp256's
default branch, which "its default branch" would say with no doubt.

**The gate before the push.** `bash verify/run.sh --require-all` on
`38a91a9`, round3's tip: VERDICT: PASS, nothing skipped; 11 passed;
`--control` caught 512 of 512.

**The push.** Logan answered at 13:24, through the question tool: "Push
now (Recommended)". GitHub's main was still `797f588`. main fast-forwarded
to `38a91a9`, and main alone was pushed, at 13:25. The site's workflow, run
41238802159, passed its gate and deployed on its first attempt, its deploy
ending at 13:32. Live at https://loganw.dev/:
- BUILD names `38a91a9`;
- every other published file, 42 of 42, is byte-identical to the build;
- /resume serves the same bytes as resume.html;
- resume.pdf is served as application/pdf.

**The round's end.** The three plant branches are kept in a bundle with the
round's ledger, outside the repository, since their plants never reach
main. `git bundle verify` passed on it, and the round's ledger gives its
SHA-256. Then the plant branches and the parcels' three branches, each
merged, were deleted. The round's ten worktrees and the four verifiers'
clones went to the Recycle Bin, not deleted, and emptying it is Logan's.

**The archive.** Logan's second answer: "Archive it (Recommended)". The
round's ledger is copied into this repository as
[round3-ledger/](round3-ledger/), as round 2's was, as it stood at 13:35:
every file but the bundle. The ledger goes on outside the repository after
the copy; its entries on this archive's own push are not in it.

**Two slips after the round's entry,** each corrected in the round's ledger
when it was caught: two more times typed instead of read, for six in the
round. One was a heading of the lead's file, and one the time of the
integration verifier's third report.

## 2026-12-02 - round 4: a fourth thread, Machine learning; seven new projects on Map & Ledger and the map; five pins moved; parcels on Sonnet, verifiers on Haiku, 10 of 10 planted faults caught

**What Logan asked for** (SPEC decisions 57 to 63): "Its time again to
update the site, including potentially adding an AI/ML track along with the
other three". His twelve answers of 2026-12-01 chose the thread's projects,
its name and its door, the other new projects, which pins move, no new
dossiers, and the four choices round 3's entry left with him. The plan is
[ROUND4.md](ROUND4.md). Its verifier, on Haiku, made two passes, on six
defects and then two wording points, and Logan approved draft 3, `83b075c`,
in round 3's shape. One more answer came mid-round (decision 63, below).

**What moved.** Five pins went to their GitHub mains as they were on
2026-12-01: cft-fp256 from `19de866` to `be0653b`, cft-rebound from
`039e3c3` to `6137773`, HonestHarness from `b69ed76` to `e20f7ee`,
muse-softfloat from `a2241fc` to `b78af18`, and QRO-Crate from `8858978` to
`4ddb35a`. Seven new pins, read from the site's own clones (CLAUDE.md trap
9): muse-softfloat-toy at `b74a0aa`, cft-debris at `969b8f4`, edsdk-bridge
at `e530c71`, ProbeTab at `90d3fe1`, ML-AirHockey at `0f78163`, Portal-ML at
`8b4a029` and Undertone at `8ee0978`. The snapshot is
`sources/github-2026-12-02-0454.json`, the round's second: the first lacked
the runs of three workflows P0 then classed `verifies`. The
Mercenaries-Fan-Build organisation's three pins stay where they were
(decision 60).

**What changed:**

- **P0**, the lead's (`0e1e98e`, `15f1017`, `6589b3b` and `cd34825`), and
  the seam (`d9eb942`):
  - the pins and the snapshot; a Map & Ledger row for each of the seven, in
    its thread; the dossiers' "Prove it wrong" opening without "Cheapest
    first;" (decision 62); the resume's nightly item, whose totals are now
    read from the data file beside its date;
  - the map's fourth lane, MACHINE LEARNING, its seven nodes, and eight
    edges, each quoting its file at its pin. The wide map's two labels that
    the later snapshot ran into a neighbour sit left of their markers. The
    phone map places each label in one of eight places next to its marker,
    only where no other node's marker is nearer it, in place of round 3's
    rule, which had put names up to 181 below their own markers at four
    columns;
  - three workflows that run their repository's checks before they deploy
    are classed `verifies`, so ML-AirHockey's, ProbeTab's and
    muse-softfloat-toy's rows read their passes; a new pass form reads
    cft-rebound's RESULT lines, so its "Last verified" reads 2026-11-21;
  - two Map & Ledger rows brought to their repositories' newest words, after
    the designs found them behind (muse-softfloat-toy's record of
    2026-11-06, ML-AirHockey's newest status line);
  - SPEC: decisions 57 to 63, and section 4's rule for a workflow's class,
    with its stated limits.
- **P1**, cft-fp256's dossier: Verified gains six rows, to G3D-2's merge of
  2026-11-30, the date "Last verified" prints; the nightly sweep's legs
  count its 23 timed out; the contract dates the profile's line by its own
  date; the golden stage's timing is the run of 2026-11-30's, 8,286 s on
  amd-arc-box; Kept failures adds the audit's second wrong-pool defect;
  Prove it wrong quotes the audit of the oracle's pools and its known limit;
  and a guard, `nightly_pairing`, refuses a data file whose totals and
  newest night are two nights'.
- **P2**, Verify and Corrections: issue 1's row quotes the entry's first
  known limit, "the gate ran on the desktop, not on the box", then what
  later entries ran on the box, at other commits, and says neither that a
  limit stands nor that it is closed (decision 62). Verify's costs are the
  record's newest, each with where and when; the GPU stages are named, each
  with its own row; the browser replay's module is given its later stale
  period and rebuild; the cardstress item quotes its source's clause
  (decision 62) and the record's later timings; and two later defects join
  what the gates do not reach.
- **P3**, the Machine learning thread (decisions 57 and 58): a new page on
  ML-AirHockey, Portal-ML and Undertone, each in its own repository's words,
  with each result of a model read from the run record that measured it
  where one is committed; the thread's map slice; threads.py's four threads;
  and Propose's fourth door, Logan's words with his full stop.
- **P4**, cft-rebound's dossier: Verified gains entries 58 and 59, and what
  the newest does not establish; Kept failures gains entry 52, fixed by
  `68551e2` to `06c4384` as the entry says; Test it quotes CLAUDE.md's
  paragraph on its costs; and the README's GPU backend and its two known
  defects in checkpoints.
- **P5**, the three threads: Determinism gains cft-debris and
  muse-softfloat-toy in their READMEs' and record's words, and HonestHarness's
  study of muse-softfloat, and names its two make targets without their
  costs (decision 62); Film & photography gains edsdk-bridge, and
  Preservation gains ProbeTab, each in its own README's words.

**What the site had published** at round 3's pins: no verifier of this round
reported a sentence wrong at the pin it was published at. Round 3's "Last
verified" for cft-rebound, 2026-09-14, was right at `039e3c3`, which holds no
RESULT line the new form reads.

**Verified.** Every parcel ran on claude-sonnet-5-5 and every verifier on
claude-haiku-5-5, each read from the agent's own transcript. Each parcel's
verifier read a copy of its work that held two planted faults, in a clone
that held no other branch, and its report was held out of the round's
ledger until the last of them had reported: 10 of 10 were caught, all on
first passes. Five plants were sentences that said more than their sources,
three were quotes their repositories' later words overtake, and two were
captions that named the wrong source or date. The keys are in the round's
ledger.

Beyond the plants, the verifiers found eleven points in the parcels' own
work, none of them in P5's. Two were sentences their sources contradict:
Verify's "the newest box gate of the record", and cft-rebound's entry 52's
fix named by its first commit alone. One changed Logan's words: the Machine
learning door was printed without his full stop, which the lead had told P3
to drop on a claim the lead did not check. One was a quote of a check's cost
that later timings in its repository's ledger overtake. The rest were
wording, comments and a guard. P2, P3 and P4 fixed theirs, and their
verifiers' second passes were READY. The lead restated P1's three, its guard
and two comments, after P1's merge; and after P2's and P3's, what their
verifiers' second passes noted: a comment of P2's, and P3's docstring and
door comment.

verifier-P0 made three passes on P0. Its first was NOT READY on the dash
that said "no workflow of it verifies" of rows whose one workflow runs their
checks, decision 59's note, and cft-rebound's `ci` class, with no workflow
at its pin; its second and third on SPEC's new rule for a workflow's class,
which one workflow and then two contradicted. Logan settled the rule as
decision 63, "Purpose rule, go on (Recommended)". verifier-seam was READY on
its first pass.

The lead merged each parcel's own commits by their SHAs, `--no-ff`, rebuilt
`public/` at each merge rather than merging it (trap 7), ran the full gate
after each, and restated after it. `bash verify/run.sh --require-all` on
`cedbe17`, the round's last commit before this entry: VERDICT: PASS, nothing
skipped; 11 passed; `--control` caught 529 of 529.

**Known limits:**

- Whether the words around a quote say only what the quote says is read by
  a verifier. No stage holds it.
- A workflow's class is the lead's reading of what it is for (decision 63).
  The build holds that every listed workflow has one, not that it is right;
  a listed workflow need not exist at the pin; and the snapshot records runs
  only of the workflows classed `verifies` when it is taken.
- `build.SOURCE_PATHS` is one list for every repository. A Provenance path,
  a `C()` span and a `facts.exists` link are not held to it.
- A thread's door is held to its module's own constant, and the constant to
  Logan's words by reading.
- A quote's control may name words its source never had, and is refused
  whatever the page says.
- cft-rebound's Kept failures names its fix's commits; a list with one of
  them dropped is caught only by `--check`'s comparison of `public/`.
- `_dossier.ledger_date` prints a ranged heading's date as its last day.
- `nightly_pairing` holds the nights, the newest night and the cases, not
  the legs, slices or disagreements the dossier prints.
- No stage reads where the map's text lands. The lead checked both maps in a
  browser at five widths, and verifier-seam read the SVG.

**The lead's slips,** each written in the round's ledger when it was caught:
- **Times typed instead of read,** two, each corrected by a later entry; and
  a key's hash recorded with the backslash `sha256sum` puts before an
  escaped Windows path.
- **Claims unchecked or too wide:** the answer that told P3 to drop the
  door's full stop, taken from P3's design unchecked; SPEC's rule for a
  workflow's class, wrong twice; a commit message's count of the phone
  map's moved labels; the axis called "1100 long", where 1100 is its end; a
  wide map's "0 problems" measured at a width where that map is hidden.
- **Records behind their sources,** in P0's rows: muse-softfloat-toy's
  README line against its newer record, ML-AirHockey's first status line,
  and three rows' dash.
- **Briefs:** P5's, and the plan, put QRO-Crate on the Determinism page,
  which reads it nowhere; a brief of the lead's carried an absolute path,
  taken out in the round.

**Cost**, from the session's transcripts, from Logan's request at 19:41:32
on 2026-12-01 to 10:10:00 on 2026-12-02, 868 minutes of wall clock, which
take in the night's wait for his approval of the plan, by round 2's script
with this round's prefix, "R4 ":

| agent | model | runs | minutes | tool uses | output | fresh | cache reads |
|---|---|---:|---:|---:|---:|---:|---:|
| verifier-plan | claude-haiku-5-5 | 2 | 30 | 81 | 112 k | 380 k | 13.4 M |
| verifier-P0 | claude-haiku-5-5 | 3 | 40 | 144 | 155 k | 1.0 M | 30.4 M |
| P2 | claude-sonnet-5-5 | 3 | 50 | 107 | 102 k | 935 k | 23.0 M |
| P1 | claude-sonnet-5-5 | 2 | 50 | 100 | 74 k | 545 k | 18.3 M |
| P3 | claude-sonnet-5-5 | 3 | 53 | 84 | 95 k | 847 k | 15.8 M |
| P4 | claude-sonnet-5-5 | 3 | 57 | 108 | 57 k | 732 k | 18.2 M |
| P5 | claude-sonnet-5-5 | 2 | 30 | 70 | 51 k | 378 k | 9.8 M |
| verifier-seam | claude-haiku-5-5 | 2 | 20 | 65 | 77 k | 291 k | 8.9 M |
| verifier-P5 | claude-haiku-5-5 | 2 | 10 | 36 | 29 k | 331 k | 3.9 M |
| verifier-P2 | claude-haiku-5-5 | 3 | 21 | 61 | 101 k | 891 k | 12.0 M |
| verifier-P3 | claude-haiku-5-5 | 3 | 19 | 56 | 92 k | 776 k | 9.8 M |
| verifier-P4 | claude-haiku-5-5 | 3 | 18 | 55 | 55 k | 331 k | 7.5 M |
| verifier-P1 | claude-haiku-5-5 | 2 | 14 | 57 | 68 k | 447 k | 7.8 M |
| the lead | claude-opus-5-5 | - | 868 (wall) | 683 | 724 k | 3.4 M | 344.4 M |
| all | | 33 | 413 | 1707 | 1.8 M | 11.3 M | 523.1 M |

Fresh tokens are input, cache writes and output. The "all" row's minutes are
the agents'; the lead's are wall clock, and are not added to them. The
verifiers wrote 38.4% of the output, the parcels 21.2% and the lead 40.4%. A
parcel's runs are its design, its build and any fix. A verifier's runs are
its passes, and for verifier-seam and the five planted-copy verifiers one
more, in which it filed its report by command. The integration verifier
comes after this entry, so it is not in the table.

**Left with Logan:**
- The push: main to round4's tip, at his word.
- For other repositories' own sessions, findings the site quotes around and
  does not settle:
  - muse-softfloat-toy's README, last changed 2026-11-04, still says
    "Thirteen cartridges so far" and "proven today on RP2040"; its own record
    has the 23-cartridge proof on the RP2350 since 2026-11-06;
  - Undertone's README and its roadmap disagree on stage E3 in software,
    which no page quotes;
  - cft-rebound's main moved past the pin on 2026-12-01, with round 6's CI
    workflow.
- Where the round's ledger is archived, and the plant branches, which are
  bundled and deleted at the round's end.

## 2026-12-02 - round 4's integration verifier: SPEC's class rule was in the option Logan chose, and the record now shows it; ProbeTab's line restated; the round's entry corrected in five places

**verifier-I**, on Haiku, read the lead's own work on `round4` from
`d9eb942` to `d25cacc`, and SPEC as P0 left it:
- **the five merges**, made again from their parents with `git merge-tree`.
  Outside `public/`, each is as the merge of its parents gives it, and P5's
  is `07c74bb`'s tree, `public/` included;
- **each merge's second parent**, the parcel's own commit. Each planted copy
  differs from it by its key's two plants alone, each key's SHA-256 is the
  one the round's ledger records for it, and no plant's text is at the tip;
- **each restate**, against its source at the pin. It ran the nightly guard
  in a copy: each malformed file its docstring says it refuses was refused
  by name, and a wrong legs or disagreements figure, which it says it does
  not hold, was accepted;
- **the round's entry**: its pins, its cost table run again from the
  transcripts, its gate figures, and its counts of plants and points;
- **the full gate**, which it ran itself on `d25cacc` after the lead's:
  VERDICT: PASS, nothing skipped; `--control` caught 529 of 529.

It did not do three of its brief's checks, which the lead asks of its
second pass: `--check` at each merge commit, which the lead's gates ran in
their build stage; the held reports' bodies against the lead's exact
copies; and a reading of every page the round changed.

**What it found.** One point, on which it was NOT READY: SPEC section 4
classes a deploy workflow `verifies` "where it holds the repository's only
checks and runs them on every run (round 4's ML-AirHockey, ProbeTab and
muse-softfloat-toy)", which, it said, Logan's answer of decision 63 did not
give. The lead read the question in the lead's transcript. The option
Logan chose showed him, as its preview, the rule section 4 now gives, that
sentence word for word. The three were classed `verifies` at `15f1017`,
after verifier-P0's first pass and before the question, which said that no
class, row or page was wrong. But neither SPEC nor the round's ledger quoted
the preview, so the record could not show what Logan saw. Decision 63 now
says it, and the round's ledger quotes the preview whole.

Beside it, verifier-I would have sent back the Preservation thread's "its
limit", which introduced ProbeTab's statement that it is an independent
project, as verifier-P5 had noted. The README gives that statement under
its own heading, "Not affiliated with Vernier or Texas Instruments", and
never calls it a limit. The page now says "And the README adds".

**The round's entry, corrected.** The lead found these after the entry's
commit, and verifier-I agreed with each, the second and third without
reading their sources:
- "The Mercenaries-Fan-Build organisation's three pins stay where they
  were": pins.json pins four of the organisation's repositories. The three
  that were behind their mains stay where they were; the fourth,
  mercs2-qol-mods, was at its main.
- "The wide map's two labels that the later snapshot ran into a neighbour":
  it was the axis, which now runs to the new snapshot's date, that ran them
  into their neighbours.
- P3's "with each result of a model read from the run record that measured
  it where one is committed": a result of ML-AirHockey's or Portal-ML's
  model is read from the run that measured it, but for two of
  ML-AirHockey's figures, its size, from its protocol, and its one time in
  a browser, from its README. Undertone's figures are quoted from its
  README, which says they are results in software, though Undertone
  commits run records.
- P5's "names its two make targets without their costs": the targets are
  cft-fp256's, make verify-quick and make verify-gate.
- The lead's slips gain one: P3's merge gate passed, run
  `20261202-092305-23b06cc`, and the round's ledger gave its result only
  after the round's entry.

## 2026-12-02 - round 4's integration verifier, its second pass: READY; which commits the planted copies were made from

**verifier-I's second pass** read `9c5d696` against its sources: SPEC's
decision 63 against the question as the lead's transcript holds it, the
Preservation thread's ProbeTab sentence against its README, and the entry
before this one, sentence by sentence. It also did the three checks its
first pass had not:
- `--check` passes at each of the five merge commits;
- each held report, as filed, is `tools/file_report.py`'s output from the
  lead's exact copy;
- the pages the round changed, read as text, contradict each other nowhere
  it looked. It did not read every one of them line by line, nor
  Undertone's run records, nor the map's SVG.

It withdrew its first point: muse-softfloat-toy was not pinned at
`3c61c2c`, and the sentence in SPEC section 4 is the preview's, word for
word.

One sentence of the entry before this one says more than is true: "each
merge's second parent, the parcel's own commit. Each planted copy differs
from it by its key's two plants alone". That holds for P1 and P5. P2's,
P3's and P4's merges took their fixes, `e3b34ca`, `91a29b3` and `b002e83`,
as second parents. Each of their planted copies was made from the parcel's
first commit, `0e7c1bb`, `a6baf49` and `9f26336`, and differs from that
commit by its key's two plants alone.

**The lead's slip.** The full gate on `9c5d696` ran with no other gate, but
beside two reads of the lead's transcript, which slowed its build to 291 s
and its controls to 1353 s, where the gate on `d25cacc` took 55 s and
562 s (CLAUDE.md trap 19). It passed.

## 2026-12-02 - round 4 pushed at Logan's word and live byte for byte; its ledger archived as docs/round4-ledger/

**The gate before the push.** `bash verify/run.sh --require-all` on
`f1bdc3f`, round4's tip, alone: VERDICT: PASS, nothing skipped; 11 passed;
`--control` caught 529 of 529.

**The push.** Logan answered in chat at 13:02: "Push it". GitHub's main was
still `3c61c2c`. main fast-forwarded to `f1bdc3f`, and main alone was
pushed, at 13:02. The site's workflow, run 46958901140, passed its gate and
deployed on its first attempt, its deploy ending at 13:12. Live at
https://loganw.dev/:
- BUILD names `f1bdc3f`;
- every other published file, 43 of 43, is byte-identical to the build;
- /resume serves the same bytes as resume.html;
- resume.pdf is served as application/pdf.

**The round's end.** The five plant branches are kept in a bundle with the
round's ledger, outside the repository, since their plants never reach
main. `git bundle verify` passed on it, and the round's ledger gives its
SHA-256. Then the plant branches and the parcels' five branches, each
merged, were deleted. The round's fifteen worktrees, a verifier's copy of
its worktree, and the eight verifiers' clones went to the Recycle Bin, not
deleted, and emptying it is Logan's.

**The archive.** Logan's answer, through the question tool: "Archive it
(Recommended)". The round's ledger is copied into this repository as
[round4-ledger/](round4-ledger/), as round 2's and round 3's were, as it
stood at 13:20: every file but the bundle and a Python cache the lead's own
scripts left in its tools. The ledger goes on outside the repository after
the copy; its entries on this archive's own push are not in it. His second
answer, "Push when it passes (Recommended)", sends this commit to main once
its own full gate passes with nothing skipped.
