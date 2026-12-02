"""Print a held report's body, from the lead's exact copy, for its verifier to append to its own ledger file.

    { printf '\\n## %s - <headline>\\n\\n' "$(date '+%Y-%m-%d %H:%M:%S %z')"; python -I file_report.py <copy>; } >> <file>

The copy's first line is the runtime's "enqueued" stamp, which is left out; the rest is the report as it was sent,
with one change, the only one: this machine's absolute paths are written as <repos> and <scratch>, since the ledger
holds none (its README). The two prefixes are read from LOGANW_REPOS and LOGANW_SCRATCH, so no path is written in
this file, and each is replaced in its Windows, forward-slash and Git Bash spellings. Round 4: two of the five held
reports named the clones' folders by their absolute paths.
"""
import os
import sys


def spellings(path):
    win = path.rstrip("\\/")
    fwd = win.replace("\\", "/")
    out = [win, fwd]
    if len(win) > 2 and win[1] == ":":
        out.append("/" + win[0].lower() + fwd[2:])
    return out


text = open(sys.argv[1], encoding="utf-8").read().split("\n", 1)[1]
# The longer prefix first: the scratch root may sit under the repos' folder on another machine.
pairs = sorted([(s, "<scratch>") for s in spellings(os.environ["LOGANW_SCRATCH"])] +
               [(s, "<repos>") for s in spellings(os.environ["LOGANW_REPOS"])], key=lambda p: -len(p[0]))
for old, new in pairs:
    text = text.replace(old, new)
sys.stdout.reconfigure(encoding="utf-8", newline="\n")
sys.stdout.write(text.rstrip("\n") + "\n")
