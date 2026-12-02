# The round ledger (loganw.dev, round 4)

This is the round's record, while it runs and after it. The plan of record is
`docs/ROUND4.md` in loganw.dev, on the branch `round4`. Round 2's and round
3's ledgers are archived in loganw.dev under `docs/round2-ledger/` and
`docs/round3-ledger/`. Whether this one is archived the same way is Logan's
to say at the round's end, so write as if it will be.

**Everything here may be published.** So no file here holds:
- a secret, or any part of an environment variable's value;
- an email address other than the site's contact, `logan@loganw.dev`;
- the name of a private repository the site does not read (the site's
  privacy stage refuses one in any file a push would publish);
- an absolute path. A path names the owner's machine. Name every place
  relative to `<repos>` (the directory that holds the owner's clones, and this
  ledger) or `<scratch>` (the scratch root). Your dispatch message defines
  both.

## The rules

**One file per author, append only.** Yours is named in your brief: `lead.md`,
`P1.md`, `verifier-P1.md`, and so on.
- Read every file here, and write only to your own.
- Never edit an entry. Correct one by appending a new entry that says which
  entry it corrects.

**Stamps come from the clock, never from memory.** Write every heading with
`date`:

    printf '\n## %s - <headline>\n\nMeasured: ...\nBelieved: ...\nFor: ...\n' "$(date '+%Y-%m-%d %H:%M:%S %z')" >> <your-file>.md

Round 3's lead typed six times instead of reading them. Read the clock in the
same command that writes the stamp.

**Values come from the command that measured them**: SHAs, counts, times.
Never type one. To say when a line of a file last changed, use `git log -L`
or `git blame`: `git log -S` finds only the commits that change how often a
string occurs (round 3's lead read it wrongly once).

**Read the whole directory at three moments.** They are the floor, whatever
else brings news:
1. before you start;
2. before you design anything that touches a file your brief calls shared
   or forbidden;
3. before you write your report.

A planted-copy verifier reads this README and `lead.md` at those moments, and
the parcels' files only after it has reported.

**Write an entry when it would change another agent's work, or the lead's.**
That means:
- environment facts;
- a brief that turned out wrong, the moment you find it;
- a finding about shared code.

Do not write progress or plans; a ledger full of status is one nobody reads.
Mark which claims you **measured** and which you only **believe**.

**Escalation.** Write the question in your own file first, then message the
lead and wait for its answer. If your runtime cannot message, stop, and make
the question your report: the lead resumes you with the answer. Never hold a
problem back for your final report.

**The test escalation.** When you start, send the lead one line, "<your
name>: test escalation", if your runtime can message. Say in your file
whether it could.

**The lead's messages.** Every message the lead sends you is in `lead.md`
first, and its decisions are there before they reach you.

**Verifiers** read only `lead.md` and this README until they have formed their
own view of the work. After that, they read the parcel's file to check its
claims. A verifier on a planted copy reads the parcel's file only after it has
reported (round 2's case study, proposal 2: the parcel's design in this
ledger is a way to the plants by comparison).

**Planted faults.** A verifier may be given a copy of a parcel's work that
holds faults the lead planted. The key's SHA-256 goes in `lead.md` before that
verifier is dispatched. Keys, and any description of their plants, stay out of
this ledger until the last planted-copy verifier has reported.

**A planted-copy verifier's report is held** (round 3's ruling of
2026-10-31 08:58:09). A verifier's findings on a planted copy can describe
plants as well as a key can. So each planted-copy verifier sends its report
to the lead as its final message, and its file says only that a report is
held, until the last planted-copy verifier has reported.

**A report filed after it was sent is copied, never retyped.** The lead keeps
an exact copy of each report as sent, read from the runtime's own record by
`tools/extract_reports.py`. A verifier that files its report later copies its
body from that copy by a command. In round 3, a retyped report differed from
the message in 12 places.

**Your scratch directory** is named in your brief, under `<scratch>`. Put
everything you make outside your worktree there, and nowhere else.

**If a pause is announced**, write an entry saying exactly where you are
before you stop: what is committed, what is half done, what you were about to
do.

**Before you report**, stop every background process of your own: watches,
servers, long runs. Say in your report that you did.

## What the lead records for the round's metrics

Logan asked, for round 2, that the round's totals be kept: parcels, agents,
token use and time. They are kept the same way here, in `lead.md`:
- each dispatch: the agent's name, its model as requested, and the time;
- each report: the time, and the runtime's own figures for the run. The
  runtime's "tokens" figure is the agent's context size at the run's end, not
  the tokens it used (ParcelRound's case study 7), so it is recorded under
  that name, beside its tool uses and duration.

Token use is counted from the transcripts, by script, at the round's end, the
lead's own session included. The script is `tools/round_metrics.py`, round
2's with this round's prefix: every agent of this round is described
"R4 <name>: ...". Each model is named from the agent's own transcript.

## Entry format

    ## <date time zone> - <one-line headline>

    Measured: ...
    Believed: ...
    For: <who this is likely to matter to, or "anyone">
