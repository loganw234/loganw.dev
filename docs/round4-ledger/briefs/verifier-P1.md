# Brief: verifier-P1 (cft-fp256's dossier)

Read `briefs/_verifier.md` first; it holds everything every verifier is
given. This is what is yours.

## What you verify

The commit your dispatch names, the tip of the one branch in your clone:
P1's work on `site/pages/work_cft_fp256.py`, and the `public/` built from it
(`work-cft-fp256.html` and its twin `work-cft-fp256.txt` above all), against
cft-fp256 at its pin `be0653b`. **The copy may hold faults the lead
planted.** Report everything you find as a finding. Read `P1.md` in the
ledger only after you have reported.

What P1 was asked (ROUND4.md, "P1: cft-fp256's dossier"): make the dossier
the current truth at the new pin. cft-fp256 moved 477 commits, dated
2026-11-02 to 2026-12-01, from `19de866`; its ledger, `docs/VALIDATION.md`,
says what happened, and its data file `site/nightly.json` holds the nightly
sweep. The sections: Verified and "Last verified"; the nightly sweep; Kept
failures; Test it; and Prove it wrong, whose opening is the lead's.

## Specific things to attack

1. **Every quote on the page**, against its file at the pin and the lines
   around it, and the words between the quotes as closely as the quotes:
   does a sentence say more, or other, than its sources?
2. **Verified**: each row against its entry, and the list against the
   record's verifications at the pin, the newest above all.
3. **The nightly sweep**: every figure, and every word about the figures,
   against `site/nightly.json` at `be0653b`
   (`git -C <repos>/cft-fp256 show be0653b:site/nightly.json`): the totals,
   the nights, the legs, and whatever the page says of them.
4. **The Contract's dates**: each date beside what it dates.
5. **Test it**: the golden stage's timing, its machine, and its dates.
6. **Kept failures and Prove it wrong**: what the audit of the oracle's
   pools and its follow-ups say at the pin.
7. **The new guard, `nightly_pairing`, and P1's controls**: does each hold
   what its docstring says? Build a fault each one passes.
8. **Every comment, docstring and the commit message** P1 wrote.
9. **Anything else.** The list above is what the lead suspects. Tell it
   what it did not think to ask.
