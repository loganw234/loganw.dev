"""Dossier: cft-rebound (docs/SPEC.md, "Work"; decision 15)."""
from pages import _dossier
import facts
from facts import prose
from render import C, L

NAME = "cft-rebound"
PAGE = {"file": "work-cft-rebound.html", "nav": "Work",
        "title": "cft-rebound — Work — loganw.dev",
        "description": "The dossier for cft-rebound: what it is, its contract, what has verified it, "
                        "the failures it kept, and how to try to prove it wrong."}


def _sections(built):
    S = _dossier.section

    what_it_is = S("What it is", [_dossier.para([
        prose(NAME, "README.md",
              r"^(REBOUND's IAS15 integrator with its arithmetic routed through libcft,\s+the IEEE 754-2019 "
              r"binary32/64/128/256 library of the cft-fp256\s+project, so that the same integrator runs at "
              r"binary64, binary128 and\s+binary256 - and, given an artifact, on the FP256 tile - with the same"
              r"\s+bits everywhere)\."), "."]),
        _dossier.para(["On a GPU, the README says: “",
                       prose(NAME, "README.md", r"(`HIP=1` builds libcft with cft-fp256's GPU backend, the `hip:N`\s+device)\s\(docs"),
                       "”. Of the record-making legs of its GPU check, ", C("check-gpu"), ": “",
                       prose(NAME, "README.md",
                             r"(Every process those legs start\s+must print the device's `CFT_HIP_INFO` line, and "
                             r"its record and output\s+files must be the software backend's from the same arguments, "
                             r"byte for\s+byte but for the backend's name, the self-tests' banners, the timings\s+and "
                             r"the routes the device does not publish)\."), ".”"])])

    what_it_is_not = S("What it is not", [
        _dossier.para(["The README carries no “what it is not” heading. Its nearest equivalent is “",
                       prose(NAME, "README.md", r"## (Scope: what it integrates, and what it refuses)"),
                       "”, a refusal list rather than a limits statement. In the README's own words: “",
                       prose(NAME, "README.md",
                             r"(Everything below is refused, \*\*by name, with a message\*\* - never\s+silently "
                             r"ignored, never approximated)\."), ". ",
                       prose(NAME, "README.md",
                             r"(The list is one table in code\s+\(`cft_support_rows`, src/cft_supported\.c\) that "
                             r"both entry points walk,\s+and the gate walks it too and fails on any row no case "
                             r"exercises)\."), "”"]),
        _dossier.para(["Separately, the README names known defects in checkpoints: “",
                       prose(NAME, "README.md", r"\*\*(Two known defects in checkpoints, measured 2026-12-01 and not yet\s+fixed\.)\*\*"),
                       "” Its first warning: “",
                       prose(NAME, "README.md", r"\*\*(Do not resume a save above binary64 made without\s+`cft_archive_bind\(r\)`\.)\*\*"),
                       "” Its second: “",
                       prose(NAME, "README.md", r"\*\*(Do not load any ias15_cft checkpoint from Python on Windows),\*\*"),
                       ".”"]),
        _dossier.list_([
            [prose(NAME, "README.md", r"\| the tree code \(`REB_GRAVITY_TREE`\) \| "
                                       r"(this is direct summation\. `REB_GRAVITY_COMPENSATED` is refused too: a "
                                       r"different summation from the one ported) \|")],
            [prose(NAME, "README.md", r"\| every integrator except IAS15 \| "
                                       r"(WHFast is ranked first to follow \(docs/INTEGRATORS\.md\) and has not "
                                       r"been done) \|")],
            [prose(NAME, "README.md", r"\| `N_active > N` \| "
                                       r"(a heap overread in REBOUND's own gravity loop\. There is no bit-identity "
                                       r"to claim against undefined behaviour) \|")],
        ])])

    contract = S("The contract", [_dossier.para([
        prose(NAME, "README.md",
              r"(At binary64 it is\s+REBOUND's own IAS15 bit for bit, which is a gate the port passes on\s+every "
              r"build)\."), "."])])

    verified = S("Verified", [
        _dossier.para(["Last verified: ", facts.last_verified(NAME), "."]),
        _dossier.list_([
            [L(facts.pin(NAME).href("docs/VALIDATION.md", 124), _dossier.ledger_title(NAME, "docs/VALIDATION.md", 124))],
            [_dossier.ledger_date(NAME, "docs/VALIDATION.md", 3639), " — ",
             L(facts.pin(NAME).href("docs/VALIDATION.md", 3639), _dossier.ledger_title(NAME, "docs/VALIDATION.md", 3639))],
            [_dossier.ledger_date(NAME, "docs/VALIDATION.md", 8408), " — ",
             L(facts.pin(NAME).href("docs/VALIDATION.md", 8408), _dossier.ledger_title(NAME, "docs/VALIDATION.md", 8408))],
            [_dossier.ledger_date(NAME, "docs/VALIDATION.md", 8722), " — ",
             L(facts.pin(NAME).href("docs/VALIDATION.md", 8722), _dossier.ledger_title(NAME, "docs/VALIDATION.md", 8722))],
        ]),
        _dossier.para(["What the newest of these does not establish, in its own words: “",
                       prose(NAME, "docs/VALIDATION.md",
                             r"- (\*\*New library code on the desktop\.\*\* Without HIP the two pins compile\s+to the "
                             r"same machine code \(above\), so the desktop checks hold the build\s+and its identity\. "
                             r"The new code ran only in the GPU builds\.)"), "”"])])

    kept_failures = S("Kept failures", [_dossier.list_([
        [prose(NAME, "docs/VALIDATION.md",
               r"(REBOUND's IAS15 was thought to leave a \*stale polynomial\* behind when a\s+particle is "
               r"removed):"), ". ",
         prose(NAME, "docs/VALIDATION.md",
               r"(So the polynomial is not stale\. It is aliased, and the survivors do not\s+inherit each other's "
               r"coefficients - they inherit fragments of the level\s+above)\."),
         " — ", _dossier.ledger_date(NAME, "docs/VALIDATION.md", 2706), ", ",
         L(facts.pin(NAME).href("docs/VALIDATION.md", 2706), _dossier.ledger_title(NAME, "docs/VALIDATION.md", 2706)),
         ". Fixed by commit ",
         _dossier.kept_failure(NAME, "1561d35", "ias15_engine_alias_resize gathers the seven coefficient levels "
                                "into a shadow at the old stride and reads them back at the new one"), "."],
        [prose(NAME, "docs/VALIDATION.md",
               r"(A banner is the only place in this suite that states a step count\s+without executing it, so "
               r"under `--light` it was the only place that\s+could overstate the work done)\."),
         " — ", _dossier.ledger_date(NAME, "docs/VALIDATION.md", 3071), ", ",
         L(facts.pin(NAME).href("docs/VALIDATION.md", 3071), _dossier.ledger_title(NAME, "docs/VALIDATION.md", 3071)),
         ". Fixed by commit ",
         _dossier.kept_failure(NAME, "e12aed9", "every banner prints light_ran(steps), the count that actually ran"),
         "."],
        [prose(NAME, "docs/VALIDATION.md",
               r"(state_to_problem\.py wrote the name, G, N and the bodies\.\s+Round 4's P0 gave the grammar its "
               r"`active` and `zonal` lines, and no one\s+owned this tool, so it dropped them \(entry 46's limits, "
               r"READ by\s+DEBRIS-A\)\. No gate ran either tool\.)"),
         " — ", _dossier.ledger_date(NAME, "docs/VALIDATION.md", 6646), ", ",
         L(facts.pin(NAME).href("docs/VALIDATION.md", 6646), _dossier.ledger_title(NAME, "docs/VALIDATION.md", 6646)),
         ". The entry names its fix “",
         prose(NAME, "docs/VALIDATION.md", r"### (The fix, `68551e2` to `06c4384`)"),
         "”, by these commits: ",
         _dossier.kept_failure(NAME, "68551e2", "the tools, the gate and its leg, in the entry's words"), ", ",
         _dossier.kept_failure(NAME, "ac2a152", "the entry names it as the commit after its verifier's first look"), " and ",
         _dossier.kept_failure(NAME, "06c4384", "the entry names it as the commit after its verifier's second look"),
         ". Of them the entry says: “",
         prose(NAME, "docs/VALIDATION.md",
               r"(VS, the fix's verifier, said READY on `68551e2`, with a\s+defect and a gap in the gate that "
               r"`ac2a152` answers, and READY on\s+`ac2a152`, with three items that `06c4384` answers)\."), ".”"],
    ])])

    test_it = S("Test it", [_dossier.list_([
        [C("make check-quick"), ": ", prose(NAME, "CLAUDE.md", r"\| `make check-quick` \| (cheaper arguments \+ "
           r"the gate cache) \|"), ", ", prose(NAME, "CLAUDE.md", r"\| `make check-quick` \|[^|]+\| ([^|\n]+?) \|$", num=True),
         "."],
        [C("make check-light"), ": ", prose(NAME, "CLAUDE.md", r"\| `make check-light` \| (cheaper arguments \+ "
           r"cache \+ \*\*scaled step counts\*\*) \|", display="cheaper arguments, the cache, and step counts "
           "scaled down"), ", ", prose(NAME, "CLAUDE.md", r"\| `make check-light` \|[^|]+\| ([^|\n]+?) \|$", num=True), "."],
        [C("make check"), ": ", prose(NAME, "CLAUDE.md", r"\| `make check` \| (every gate at every format, "
           r"\*\*never skips\*\*) \|", display="every gate at every format, never skipping one"), ", ",
         prose(NAME, "CLAUDE.md", r"\| `make check` \|[^|]+\| ([^|\n]+?) \|$", num=True), "."],
    ], ordered=True),
        _dossier.para(["The cells are CLAUDE.md's “last measured” column, and CLAUDE.md says under it: “",
                       prose(NAME, "CLAUDE.md",
                             r"(24 legs each at `d9c8c8c`, 25 since check_reversal \(entry 52\), and 26\s+since "
                             r"check_wave \(entry 56\): count the `--leg` lines under each target,\s+since every "
                             r"round adds some\.\s+A time from a shared host is that host's load as much as the "
                             r"suite's,\s+and the rows are not like for like: `9e9879f`'s and round 5's ran from\s+"
                             r"clean with the build, round 4's on a built tree\.)"), "”"])])

    prove_it_wrong = S("Prove it wrong", [
        _dossier.prove_it_wrong_opening(built),
        _dossier.list_([
            [C("make check-quick"), " on a clean clone, and see whether the cache lets anything silently pass: ",
             prose(NAME, "CLAUDE.md", r"(Every skip prints itself by name)"), "."],
            [C("make check-light"), " end to end, and compare it against ", C("make check"), " on the same "
             "commit: a scaled leg that disagrees with the full one is a disproof."],
            ["Point ", C("CFT_REBOUND_ARTIFACT"), " at the software backend and at a card image on the same "
             "problem and diff every coordinate: the contract is bit identity at binary64, not agreement within "
             "a tolerance."],
            ["Run ", C("make check"), " itself, which ", prose(NAME, "CLAUDE.md", r"`make check` is the one whose "
             r"meaning must not change, so it always\s+(executes)"), ", and read the log rather than the exit "
             "code."],
        ], ordered=True)])

    connections = S("Connections", [_dossier.connections_block(NAME)])

    provenance = S("Provenance", _dossier.provenance_block([
        (NAME, ["README.md", "CLAUDE.md", "docs/VALIDATION.md"]),
    ]))

    return [what_it_is, what_it_is_not, contract, verified, kept_failures, test_it, prove_it_wrong,
            connections, provenance]


def render_page(ctx):
    sections = _sections(ctx["built"])
    ctx["_p3_sections"] = sections
    return _dossier.html(NAME, sections)


def extra_files(ctx):
    sections = ctx.get("_p3_sections") or _sections(ctx["built"])
    text = _dossier.twin(NAME, "%s — dossier" % NAME, sections)
    html = _dossier.html(NAME, sections)
    _dossier.twin_ids(NAME, html, text)
    return {"work-cft-rebound.txt": text}
