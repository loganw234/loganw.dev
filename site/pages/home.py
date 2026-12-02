"""Map & Ledger: the current truth, on one page (docs/SPEC.md, "Home"). The
spec's Home moved here when the front page took its place, one click before
it, and its biography went with the front page (decisions 29 and 30).

Everything here is read at the pins through facts.py, or said to be stated.
The ledger's rows are the projects the site covers so far; the round adds the
threads and work pages that explain them.
"""
import datetime
import re

import facts
from facts import V, fact
import mapgen
from render import C, L, SOURCE_REPO, esc, render

PAGE = {"file": "map-ledger.html", "nav": "Map & Ledger", "title": "Map & Ledger — loganw.dev",
        "description": "Logan W.'s projects, and the record behind every figure about them."}

PRINTS = [("pauli-print.png", "Pauli"), ("poisson-print.png", "Poisson"), ("trix-print.png", "TRI-X")]
ASSETS = [("assets/" + f, "Quantum-Film", "docs/prints/" + f) for f, _ in PRINTS]

LEDGER_CAP = ("Each figure names where it was read: a repository at the commit in the footer, or the GitHub snapshot. "
              "<i>Last verified</i>: the newest recorded pass of the repository's own gate at or before its pin, on "
              "its author's calendar &mdash; a run of a workflow pins.json classes as verifying, on the pinned commit "
              "or an ancestor of it, or a ledger line in a form pins.json declares as a pass; a dash means neither "
              "records one. <i>Agent-credited</i>: commits with a Co-Authored-By line naming Claude, Gemini or Muse, of all "
              "its commits &mdash; a trailer, not a line count, and a lower bound: ")

# Logan, 2026-09-29, correcting the lead's reading of that column: the counts
# are honest, and they are not a measure of how much of a project an agent did.
# Logan's words are recorded in docs/SPEC.md (decision 23); this is their meaning.
AI_USE = "every project here was AI-driven, and the co-author line was not always added to its commits"

def S(text, **kw):
    return facts.stated(text, "Logan", "2026-09-29", **kw)


@fact
def unread_gate(name):
    """A repository read only through the snapshot: its gate runs are not read."""
    return V("—", facts.api_src(name, "read only through the GitHub snapshot; no gate runs are read for it"),
             raw="", num=True)


@fact
def fork_agents(name):
    """A fork's history is mostly its parent's: nextpnr-xilinx showed 45/3397,
    a true count of the wrong commits. So a fork gets a dash, and the reason."""
    if not facts.repo_meta(name).get("isFork"):
        raise facts.Refusal("%s is not a fork" % name)
    return V("—", facts.api_src(name, "a fork: a count over its history would mostly count its parent's "
                                            "commits, so none is given"), raw="", num=True)


# A repository's newest ledger entry, for its state cell. It took the place of
# Logan's word of 2026-09-29, "a revision-7 round is under way off main", held
# to cft-fp256 at 77b8440: a statement has to be said again by hand at every
# pin move, and this reading moves with the pin (docs/ROUND2.md, P0).
def _newest(name, path):
    """The last heading in an append-only ledger is its newest entry. A ledger
    in which an earlier heading carries a later date is refused by name rather
    than read, since its last heading would then not be its newest."""
    _, ents = facts.entries(name, path)
    if not ents:
        raise facts.Refusal("%s %s: no ledger entries" % (name, path))
    e = ents[-1]
    later = [x for x in ents if x["date"] > e["date"]]
    if later:
        raise facts.Refusal("%s %s:%d: the last heading is dated %s, and line %d is dated %s, so the last entry "
                            "is not the newest" % (name, path, e["line"], e["date"], later[0]["line"],
                                                   later[0]["date"]))
    return e


@fact
def newest_date(name, path):
    e = _newest(name, path)
    return V(e["date"], facts.pin(name).src("file", "%s:%d" % (path, e["line"]),
                                            "the newest entry's own date (%s)" % e["how"], path, e["line"]),
             raw=e["date"], num=True)


@fact
def newest_subject(name, path):
    """The newest entry's heading, from after its date to its first colon; or,
    in a heading written `YYYY-MM-DD: subject` with no colon after it, as
    softfloat-bootstrap's are, everything after its date; or, in one written
    `YYYY-MM-DD — subject`, as edsdk-bridge's are, everything after the dash.
    A stated limit: the cut is at the first colon even inside brackets, which
    no heading at the pin has (verifier-P0)."""
    e = _newest(name, path)
    m = re.match(r"\d{4}-\d{2}-\d{2} - ([^:]+):", e["title"])
    how = "the newest entry's heading, to its first colon"
    if not m:
        m = re.match(r"\d{4}-\d{2}-\d{2}: ([^:]+)$", e["title"])
        how = "the newest entry's heading, after its date"
    if not m:
        m = re.match(r"\d{4}-\d{2}-\d{2} — ([^:]+)$", e["title"])
        how = "the newest entry's heading, after its date and dash"
    if not m:
        raise facts.Refusal("%s %s:%d: the newest heading has no subject before a colon: %r"
                            % (name, path, e["line"], e["title"][:70]))
    return V(m.group(1), facts.pin(name).src("file", "%s:%d" % (path, e["line"]), how, path, e["line"]),
             raw=m.group(1))


def row(thread, name, what, state, check):
    pinned = name in facts.PINS["repos"]
    meta = facts.repo_meta(name)
    project = L(meta["url"], name) if facts.is_public(name) else name
    if pinned:
        last, agent, red = facts.last_verified(name), facts.agents(name), facts.ci_red(name)
        if red.text:
            state = state + [" · open: ", red]
    else:
        last = unread_gate(name)
        agent = fork_agents(name) if meta.get("isFork") else facts.api_agents(name)
    return dict(thread=thread, project=project, what=what, state=state, last=last, agent=agent, check=check)


def rows():
    P = facts.prose
    out = []
    T = "Determinism"
    out.append(row(T, "PrettyCloud",
                   [P("PrettyCloud", "README.md", r"^(A WebGL2 point-cloud atlas)\.")],
                   ["served at ", P("PrettyCloud", "README.md", r"served at (prettycloud\.io)")],
                   [L("https://prettycloud.io/", "open it")]))
    out.append(row(T, "atlas-engine",
                   [P("atlas-engine", "README.md", r"^(A language for platonography),")],
                   [P("atlas-engine", "README.md", r"\*\*(Sixty-eight of sixty-eight, one hash)\.\*\*")],
                   ["cft-fp256's ", C("photograph"), " stage, ",
                    P("cft-fp256", "README.md", r"`photograph`\s+stage reruns it in (a minute and a half)")]))
    out.append(row(T, "cft-fp256",
                   [P("cft-fp256", "README.md", r"^\*\*(A math coprocessor that gets the same answer everywhere)\.\*\*")],
                   ["ABI ", facts.macros("cft-fp256", "host/include/cft.h",
                                         ["CFT_ABI_VERSION_MAJOR", "CFT_ABI_VERSION_MINOR"]),
                    " on main; its newest ledger entry, of ", newest_date("cft-fp256", "docs/VALIDATION.md"),
                    ", is “", newest_subject("cft-fp256", "docs/VALIDATION.md"), "”"],
                   [C("make verify-quick"), ", ",
                    P("cft-fp256", "CLAUDE.md", r"^make verify-quick\s+# (~\d+ min, \d+ of \d+ stages)", num=True)]))
    out.append(row(T, "cft-rebound",
                   [P("cft-rebound", "README.md", r"^(REBOUND's IAS15 integrator with its arithmetic routed through libcft)")],
                   [P("cft-rebound", "README.md", r"(At binary64 it is\s+REBOUND's own IAS15 bit for bit)")],
                   [C("make check-quick"), ", ", P("cft-fp256", "CLAUDE.md", r"the (\d+-second warm)\s+`make check-quick`")]))
    out.append(row(T, "binary-sites",
                   [P("binary-sites", "README.md", r"^(Four sites, one per IEEE 754 binary interchange format)")],
                   [facts.api_visibility(["binary-sites"]), " for now; ",
                    P("binary-sites", "README.md", r"^\*\*(binary32\.com · binary64\.com · binary128\.com · binary256\.com)\*\*")],
                   ["—"]))
    out.append(row(T, "nextpnr-xilinx",
                   [P("cft-fp256", "docs/README.md",
                      r"(openXC7's router does not converge on the tile, what to change in it and in what order, and "
                      r"why a fork of it \(loganw234/nextpnr-xilinx, `dense`\) starts at the pinned 0\.9\.6)",
                      display="a fork of openXC7's router, which does not converge on the tile")],
                   ["listed, not covered here"],
                   [L(facts.repo_meta("nextpnr-xilinx")["url"], "repository")]))
    out.append(row(T, "ParcelRound",
                   [P("ParcelRound", "README.md",
                      r"^(A method for splitting one body of work across several coding agents\s+at\s+once)")],
                   [facts.count_paths("ParcelRound", r"CASE-STUDY(-\d+)?\.md", "CASE-STUDY*.md files at the pin"),
                    " rounds recorded; METHOD.md last changed ", facts.last_change("ParcelRound", "METHOD.md")],
                   [C("python " + facts.exists("ParcelRound", "tools/check_method.py").text)]))
    out.append(row(T, "HonestFramework",
                   [P("HonestFramework", "README.md",
                      r"^(A way to lay out a project so that an AI can write nearly all of it\s+and\s+"
                      r"\*\*no claim about it ever rests on the AI's judgement\*\*)")],
                   [P("HonestFramework", "README.md", r"The (\w+) mechanisms\. Start here"),
                    " mechanisms, and a gate of its own"],
                   [C("python " + facts.exists("HonestFramework", "tools/check_claims.py").text)]))
    out.append(row(T, "HonestHarness",
                   [P("HonestHarness", "README.md",
                      r"^(A harness for running \[ParcelRound\]\([^)]*\)\s+and \[HonestFramework\]\([^)]*\) on\s+"
                      r"open-weight models)\.")],
                   [P("HonestHarness", "README.md", r"^\*\*Status: (research, with its first code)\.\*\*"), "; ",
                    P("HonestHarness", "README.md", r"HonestHarness's\s+(round 1, closed \d{4}-\d{2}-\d{2})\.", num=True)],
                   [C("python " + facts.exists("HonestHarness", "tools/check.py").text)]))
    # The hackathon's two (docs/SPEC.md, decisions 47 and 48): rows and map
    # nodes now, dossiers once the hackathon closes on 2026-11-04. The kit's
    # README also says the repository "stays private"; it has been public from
    # its creation, Logan's word is that public is right, and the line is not
    # quoted.
    out.append(row(T, "softfloat-bootstrap",
                   [P("softfloat-bootstrap", "README.md",
                      r"^(The builder of the bootstrap kit for Logan's Meta AI hackathon, 2026-10-26 to 2026-11-04):")],
                   ["its newest ledger entry, of ", newest_date("softfloat-bootstrap", "docs/VALIDATION.md"),
                    ", is “", newest_subject("softfloat-bootstrap", "docs/VALIDATION.md"), "”"],
                   [C("bash " + facts.exists("softfloat-bootstrap", "verify/run.sh").text + " --budget quick")]))
    out.append(row(T, "muse-softfloat",
                   [P("muse-softfloat", "README.md",
                      r"^(An IEEE 754 softfloat library for the RP2040 — binary16, binary32 and binary64 —\s+"
                      r"built with Meta's Muse models)")],
                   [P("muse-softfloat", "README.md",
                      r"^\*\*(Tier 1 and Tier 2 complete: 849 of 849 instantiations,\s+three workloads "
                      r"bit-identical on silicon)\.\*\*")],
                   [C("bash " + facts.exists("muse-softfloat", "tools/run.sh").text + " smoke"),
                    "; its record, which the Record does not merge, is ",
                    L(facts.pin("muse-softfloat").href("docs/RECORD.md"), facts.exists("muse-softfloat", "docs/RECORD.md"))]))
    # Round 4 (SPEC decision 59): two new projects in this lane, each in its own README's words at its pin.
    out.append(row(T, "cft-debris",
                   [P("cft-debris", "README.md", r"^(Space-debris tracking and simulation), held to the methods of")],
                   [P("cft-debris", "README.md", r"since round DEBRIS-E, (the first build: M1, a CPU reference "
                                                 r"propagator), in `src/`", num=True)],
                   [C("bash " + facts.exists("cft-debris", "tests/build.sh").text + " <cft-fp256>/host <build dir>")]))
    out.append(row(T, "muse-softfloat-toy",
                   [P("muse-softfloat-toy", "README.md",
                      r"^(A deterministic desk toy: a gallery of exact simulations \(orbits,\s+chaos, precision "
                      r"demos\))")],
                   # The state is its record's newest entry, not its README's "Thirteen cartridges so far"
                   # and "proven today on RP2040": the README was last changed on 2026-11-04, and the record's
                   # entry of 2026-11-06, at the same pin, has the proof on the RP2350 (P5's design, round 4).
                   [P("muse-softfloat-toy", "docs/RECORD.md",
                      r"^## Hardware day: the toy is a product on its own glass \((\d{4}-\d{2}-\d{2})\)$", num=True),
                    ": ",
                    P("muse-softfloat-toy", "docs/RECORD.md",
                      r"(the 23-cartridge proof\s+reproduced host == RP2350 at every reported step)", num=True)],
                   [C("bash " + facts.exists("muse-softfloat-toy", "tools/run.sh").text + " check")]))
    T = "Film & photography"
    for name in ("CanonBracketTool", "Microscope-Stacker"):
        out.append(row(T, name, [facts.api_description(name)], [S("a beginning project, from before the method")],
                       [L(facts.repo_meta(name)["url"], "repository")]))
    # Round 4 (SPEC decision 59): after CanonBracketTool's line, in its own README's and ledger's words.
    out.append(row(T, "edsdk-bridge",
                   [P("edsdk-bridge", "README.md", r"^(Unofficial, cross-platform Python bindings), "), " for ",
                    P("edsdk-bridge", "README.md", r" for (Canon's EOS Digital SDK) \(EDSDK")],
                   ["its newest ledger entry, of ", newest_date("edsdk-bridge", "docs/VALIDATION.md"),
                    ", is “", newest_subject("edsdk-bridge", "docs/VALIDATION.md"), "”"],
                   [C("python " + facts.exists("edsdk-bridge", "tools/check.py").text)]))
    out.append(row(T, "atlas-darkroom",
                   [P("atlas-darkroom", "README.md",
                      r"^(A print engine for the \[Atlas of Mathematical Forms\]\(https://github\.com/loganw234/PrettyCloud\))")],
                   [facts.api_visibility(["atlas-darkroom"]), " for now"], ["—"]))
    out.append(row(T, "atlas-optical",
                   [P("atlas-optical", "README.md", r"^(The glass of the Eidograph, on its own)")],
                   [facts.api_visibility(["atlas-optical"]), " for now; spun out of atlas-darkroom ",
                    P("atlas-optical", "README.md", r"Extracted whole from\s+atlas-darkroom on (\d{4}-\d{2}-\d{2})", num=True)],
                   ["—"]))
    out.append(row(T, "atlas-film",
                   [P("atlas-film", "README.md", r"^(The medium of the Eidograph)")],
                   ["branch ", C("pinned"), " at ",
                    P("ParcelRound", "CASE-STUDY-4.md", r"\*\*atlas-film's `pinned`\*\* at `([0-9a-f]{7})`", num=True),
                    ", ", P("ParcelRound", "CASE-STUDY-4.md", r"(Whether atlas-film's `pinned` merges into its main)",
                            display="its merge left open")],
                   [L(facts.pin("atlas-film").href("PROVENANCE.md"), facts.exists("atlas-film", "PROVENANCE.md"))]))
    url = P("Quantum-Film", "README.md", r"\]\((https://loganw234\.github\.io/Quantum-Film/)\)")
    out.append(row(T, "Quantum-Film",
                   [P("Quantum-Film", "README.md", r"^\*\*(Film stocks whose crystals are laid by quantum circuits)")],
                   [facts.stage_count("Quantum-Film", "verify/run.sh"), " runner stages"],
                   [L(url.raw, P("Quantum-Film", "README.md", r"^- \*\*(The web demo)\*\*, live at"))]))
    out.append(row(T, "QRO-Crate",
                   [P("QRO-Crate", "README.md", r"^(An RO-Crate profile for quantum computing runs)")],
                   [P("QRO-Crate", "README.md", r"^- (P0 is built):"), "; “",
                    P("QRO-Crate", "README.md", r"^- (Nothing else is built): no adapter"), "”"],
                   [C("bash " + facts.exists("QRO-Crate", "verify/run.sh").text + " --budget quick")]))
    T = "Preservation"
    out.append(row(T, "Mercenaries2",
                   [P("Mercenaries2", "README.md", r"^(A revival project for \*\*Mercenaries 2: World in Flames\*\*)")],
                   ["online play through ", P("Mercenaries2", "README.md", r"The public server at `(refesl\.live)`")],
                   [L(facts.pin("Mercenaries2").href("README.md"), facts.exists("Mercenaries2", "README.md"))]))
    out.append(row(T, "mercs2-lua-essentials",
                   [C("Ess"), ", ", P("mercs2-lua-essentials", "README.md",
                                      r"^`Ess` — (the foundational Lua library for Mercenaries 2 modding)")],
                   ["one of ", facts.family("(mercs2-|merc2-|wad-simulator)", ["Merc2-Mods-Exp"]),
                    " public mercs2 repositories on Logan's own account besides Merc2-Mods-Exp"],
                   [L(facts.repo_meta("mercs2-lua-essentials")["url"], "repository")]))
    # Round 4 (SPEC decision 59): ProbeTab in this lane, beside the Mercenaries2 work, in its own words.
    out.append(row(T, "ProbeTab",
                   [P("ProbeTab", "README.md", r"^(Classroom sensors in a browser tab)\.")],
                   ["status, ", P("ProbeTab", "README.md", r"^\*\*Status, (\d{4}-\d{2}-\d{2}):", num=True), ": ",
                    P("ProbeTab", "README.md", r"^\*\*Status, \d{4}-\d{2}-\d{2}: (Phase 0, the first contact with a "
                                               r"LabPro, is under way)\.\*\*", num=True)],
                   [C("python " + facts.exists("ProbeTab", "tools/check.py").text)]))
    # Round 4 (SPEC decision 57): the fourth thread, Machine learning, each in its own words at its pin.
    T = "Machine learning"
    out.append(row(T, "ML-AirHockey",
                   [P("ML-AirHockey", "README.md",
                      r"^(A small neural network that learns to play air hockey by neuroevolution),")],
                   # Its README's newest of three status paragraphs, not its first (P3's design, round 4).
                   [P("ML-AirHockey", "README.md",
                      r"^\*\*(Pinning the best champion, measured \d{4}-\d{2}-\d{2}, did not help)\.\*\*", num=True)],
                   [C("node " + facts.exists("ML-AirHockey", "tools/check.ts").text)]))
    out.append(row(T, "Portal-ML",
                   [P("Portal-ML", "README.md",
                      r"^A \*\*(4-layer decoupled neuroevolutionary reasoning agent)\*\* for \*Portal 1\*", num=True),
                    " for ", P("Portal-ML", "README.md", r"reasoning agent\*\* for \*(Portal 1)\* \(Source Engine\)",
                               num=True)],
                   ["release ", P("Portal-ML", "CHANGELOG.md", r"^## \[(\d+\.\d+\.\d+)\] — \d{4}-\d{2}-\d{2}$",
                                  num=True), " of ",
                    P("Portal-ML", "CHANGELOG.md", r"^## \[\d+\.\d+\.\d+\] — (\d{4}-\d{2}-\d{2})$", num=True), ": “",
                    P("Portal-ML", "CHANGELOG.md", r"^(First full 4-layer core release):", num=True), "”"],
                   [C("python " + facts.exists("Portal-ML", "tools/check.py").text + " --control")]))
    out.append(row(T, "Undertone",
                   [P("Undertone", "README.md",
                      r"^A research project: (a small machine-learning model in FPGA fabric whose weights stay "
                      r"adaptable while it runs, on one AMD Alveo U50),", num=True)],
                   ["where it stands, ",
                    P("Undertone", "README.md", r"^## Where it stands \((\d{4}-\d{2}-\d{2})\)$", num=True), ": ",
                    P("Undertone", "README.md", r"^\*\*(Round \d+ is done: stage E2, induced drift, on the card)\.\*\*",
                      num=True)],
                   [C("bash " + facts.exists("Undertone", "verify/run.sh").text)]))
    return out


def ledger_table():
    head = ("<thead><tr><th>project</th><th>what it is</th><th>state</th><th>last verified</th>"
            "<th class=\"n\">agent-credited</th><th>check it</th></tr></thead>")
    body, thread = [], None
    for r in rows():
        if r["thread"] != thread:
            thread = r["thread"]
            body.append('<tr class="th"><td colspan="6">%s</td></tr>' % esc(thread))
        body.append('<tr><td class="p">%s</td><td>%s</td><td>%s</td><td class="d">%s</td><td class="n">%s</td><td>%s</td></tr>'
                    % tuple(render(r[k]) for k in ("project", "what", "state", "last", "agent", "check")))
    return "<table>%s<tbody>%s</tbody></table>" % (head, "".join(body))


def checks():
    P = facts.prose
    url = P("cft-fp256", "README.md", r"\*\*<(https://loganw234\.github\.io/cft-fp256/)>\*\*")
    items = [
        ["cft-fp256's web page ", L(url.raw, P("cft-fp256", "README.md",
                                               r"It (replays\s+the published conformance vectors in front of you)")),
         ". Nothing to install."],
        [C("make golden"), " in a clone of cft-fp256: ", P("cft-fp256", "README.md", r"^(The golden model's self-tests)"), "."],
        [C("make verify-quick"), ": ",
         P("cft-fp256", "CLAUDE.md", r"^make verify-quick\s+# (~\d+ min, \d+ of \d+ stages)", num=True), "."],
        [C("python site/build.py --verify-facts"), " in a clone of ", L(SOURCE_REPO, "this site"),
         ": every figure on this page read again, from its repository at its pin or from the committed GitHub "
         "snapshot. One read at a private repository's pin is skipped by name, and a stated one has no source "
         "to read."],
    ]
    return "<ol>%s</ol>" % "".join("<li>%s</li>" % render(i) for i in items)


def not_here():
    P = facts.prose
    items = [
        [C("atlas-darkroom"), " and ", C("atlas-optical"), " are ", facts.api_visibility(["atlas-darkroom", "atlas-optical"]),
         " for now. HonestFramework's case study has a row for each, ",
         P("HonestFramework", "CASE-STUDY.md", r"^\| `(atlas-darkroom)` \|"), " and ",
         P("HonestFramework", "CASE-STUDY.md", r"^\| `(atlas-optical)` \|"),
         ", and those rows cannot be checked from here yet."],
        [S("Nothing here is for sale, and there is no newsletter.")],
    ]
    return '<ul class="plain">%s</ul>' % "".join("<li>%s</li>" % render(i) for i in items)


def prints():
    P = facts.prose
    figs = "".join('<figure><img src="assets/%s" alt="The %s print" width="512" height="512" loading="lazy">'
                   '<figcaption>%s</figcaption></figure>' % (f, esc(alt), esc(alt)) for f, alt in PRINTS)
    # Each print's own last commit: the folder's is a later commit that wrote
    # another file there (ec65c44), and the verifier found the first caption
    # naming the pin instead (a7f02db). One caption holds only if they agree.
    laid = [facts.last_commit("Quantum-Film", "docs/prints/" + f) for f, _ in PRINTS]
    if len({v.text for v in laid}) != 1:
        raise facts.Refusal("the prints were last written by different commits (%s); caption each one"
                            % ", ".join(v.text for v in laid))
    cap = render([P("Quantum-Film", "README.md", r"(Pauli, its Poisson twin and TRI-X) below"),
                  ", as Quantum-Film's commit ", laid[0], " laid them. ",
                  P("ParcelRound", "CASE-STUDY-4.md", r"(Every print re-developed to the same bits) \(`--check`\)"),
                  " when checked."])
    return '<div class="prints">%s</div><p class="cap">%s</p>' % (figs, cap)


def render_page(ctx):
    cap = LEDGER_CAP + render(["Logan's word is that ", S(AI_USE), "."])
    return ('<h1>Map &amp; Ledger</h1>'
            '<h2><small>I</small>Where each project came from</h2>%s'
            '<h2><small>II</small>Ledger</h2><div class="table-wrap">%s</div><p class="cap">%s</p>'
            '<div class="measure"><h2><small>III</small>Check it yourself</h2><div class="cta"><p>Don\'t trust this page.</p>%s</div>'
            '<h2><small>IV</small>The film thread</h2>%s'
            '<h2><small>V</small>Not here</h2>%s</div>'
            % (mapgen.block(), ledger_table(), cap, checks(), prints(), not_here()))


def controls():
    """A red run, planted in the snapshot: Map & Ledger shows it as an open regression,
    and a run with no verdict is passed over. atlas-film is public, so this runs
    wherever its pin can be fetched."""
    out = []
    name, wf = "atlas-film", facts.verifying("atlas-film")[0]
    p = facts.pin(name)
    runs = facts.snap()["runs"].setdefault(name, [])
    newest = max(r["created"] for r in runs) if runs else "2026-01-01T00:00:00Z"
    later = (datetime.datetime.fromisoformat(newest.replace("Z", "+00:00")) + datetime.timedelta(hours=1)
             ).strftime("%Y-%m-%dT%H:%M:%SZ")
    for conclusion, red in (("failure", True), ("timed_out", True), ("startup_failure", True),
                            ("cancelled", False), ("action_required", False)):
        plant = dict(workflow=wf, sha=p.full, branch="main", status="completed", conclusion=conclusion,
                     created=later, url="https://example.invalid/planted")
        runs.append(plant)
        try:
            html = render(row("planted", name, ["x"], ["x"], ["x"])["state"])
        finally:
            runs.remove(plant)
        shown = "open: " in html and "red on" in html
        out.append(("red-run", shown == red, "a %s run on %s's pin was %s" % (
            conclusion, name, "shown as open" if shown else "passed over, as a run with no verdict must be"
            if not red else "NOT SHOWN")))
    return out
