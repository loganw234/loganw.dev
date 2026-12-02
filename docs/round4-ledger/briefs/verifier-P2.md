# Brief: verifier-P2 (Verify and Corrections)

Read `briefs/_verifier.md` first; it holds everything every verifier is
given. This is what is yours.

## What you verify

The commit your dispatch names, the tip of the one branch in your clone:
P2's work on `site/pages/verify.py` and `site/pages/corrections.py`, and the
`public/` built from it (`verify.html` and `corrections.html` above all),
against cft-fp256 at its pin `be0653b`. **The copy may hold faults the lead
planted.** Report everything you find as a finding. Read `P2.md` in the
ledger only after you have reported.

What P2 was asked (ROUND4.md, "P2: Verify and Corrections", and SPEC
decision 62):
- **Verify:** each check's cost, with where and when its source says it was
  measured, at the new pin; the browser replay's module and its stale
  periods; what the gates do not reach; and the cardstress item's clause.
- **Corrections:** issue 1's row with the entry's first known limit, "the
  gate ran on the desktop, not on the box", or what a later entry ran
  instead; the row's other cells read again at the new pin; and "Where I'd
  attack first" read again for a gap the record now closes or names.
- Logan's, and staying: the rules of engagement, the gaps' names, the
  signature row and its "pending".

## Specific things to attack

1. **Every quote on both pages**, against its file at the pin and the lines
   around it (`docs/VALIDATION.md`, `docs/VERIFICATION.md`,
   `bindings/wasm/README.md`, `CLAUDE.md`, `verify/run.sh`), and the words
   between the quotes as closely as the quotes: does a sentence say more, or
   other, than its sources?
2. **Issue 1's row**: decision 62's answer, and every later entry the row
   cites, against the entry: its commit, its date and what it ran.
3. **Every cost on Verify**: where and when, against the entry and the run it
   comes from.
4. **The browser replay**: the module's stale periods and rebuilds at the
   pin, and what the page says of the module now.
5. **What the gates do not reach**: each item at its line; does any word of
   the page's own rank or close one?
6. **The cardstress item** (decision 62).
7. **The new controls** P2 wrote: does each hold what it says? Build a fault
   each one passes.
8. **Logan's words**: are the rules of engagement, the gaps' names and the
   signature row unchanged?
9. **Every comment, docstring and the commit message** P2 wrote.
10. **Anything else.** The list above is what the lead suspects. Tell it
    what it did not think to ask.
