"""Thread: Machine learning (docs/SPEC.md, decisions 57 and 58). The fourth thread page; the section's own page
is threads.py. Each of its three projects is said in its own repository's words at its pin, dated as the
repository dates them. A result of Portal-ML's or ML-AirHockey's model is read from the run that measured it
and held to the README's own, but for two: ML-AirHockey's size (its 210 weights and 16 hidden units), from
docs/PHASE0.md's protocol, and its one time in a browser, quoted from its README (verifier-P3, round 4).
Undertone's figures, among them its E2 results, are quoted from its README, and say there that they are
software results.

What the account leaves out on purpose (round 4, P3's design):
  * ML-AirHockey's Phase 0 times are printed only beside docs/PHASE0.md's own sentence that they were measured on
    the first table and are not comparable with any later run; the README's "steady" median (three runs each) is
    not printed, since docs/PINNED.md reads steady over six seeds, later;
  * Portal-ML's ms/call, which the page does not print (the ablation record holds planner_calls and
    total_planner_ms, but the page makes no claim about speed), and its 5-seed decoupled-versus-unconstrained
    figures, which no committed record holds; its milestone-5 "drop repeatability" limitation, which milestone 9
    and the CHANGELOG overtake. The planner's size appears only inside the README's own phrase;
  * Undertone's +0.35 only with its README's own words that it is a result in software.
Five of the six facts below read a run's record and refuse when the README's figure is not what the record
holds; the sixth, ablation_date, reads the record's own date.
"""
import json
import re

import facts
from facts import V, Refusal, fact
import mapgen
from render import C, L, esc, render

PAGE = {"file": "thread-machine-learning.html", "nav": "Threads", "title": "Machine learning — loganw.dev",
        "description": "A small network that learns air hockey, a layered agent for Portal, and a learner in "
                       "FPGA fabric: the thread's account, its part of the map, and its door."}

AH, PM, UT = "ML-AirHockey", "Portal-ML", "Undertone"
RUNS = "records/runs.jsonl"
ABLATION = "records/ablation_layer4_lfm25_gguf_2026-11-27.json"
LIVE7 = "records/live_7ch_4layer_lfm25_lora_2026-11-27.jsonl"
LIVE_VALVE = "records/live_testchmb_a02_4layer_lfm25_lora_2026-11-27.jsonl"
LLM_ROW, NONE_ROW = "4-layer (llm:lfm25-1.2b-layer4)", "3-layer (none)"


# ---------------------------------------------------------------------------
# Figures read from a run's record, each held to the README's own figure
# ---------------------------------------------------------------------------

def _line_of(text, needle):
    i = text.find(needle)
    return facts._line(text, i) if i >= 0 else 1


def phase0_minutes(runs_text, readme_text):
    """The three Phase 0 runs of records/runs.jsonl (those on the first yardstick, which has no `table`, and that
    reached the bar), their training minutes ascending, as the README gives them. -> (text, first run's line);
    a Refusal when the record's minutes are not the README's."""
    runs = [json.loads(x) for x in runs_text.splitlines() if x.strip()]
    mine = [r for r in runs if "table" not in r["yardstick"] and r["result"].get("reached")]
    if len(mine) != 3:
        raise Refusal("%s holds %d Phase 0 runs that reached the bar on the first table; the README says three"
                      % (RUNS, len(mine)))
    got = sorted(r["result"]["trainSeconds"] / 60 for r in mine)
    m = re.search(r"after (\d+\.\d+, \d+\.\d+ and \d+\.\d+) minutes of training in three runs", readme_text)
    if not m:
        raise Refusal("ML-AirHockey's README no longer says how many minutes the three runs took")
    said = [float(x) for x in re.findall(r"\d+\.\d+", m.group(1))]
    if len(said) != 3 or any(abs(a - b) > 0.01 for a, b in zip(got, said)):
        raise Refusal("the README says %s minutes; %s holds %s" % (m.group(1), RUNS,
                                                                  ", ".join("%.3f" % g for g in got)))
    return m.group(1), _line_of(runs_text, mine[0]["runId"])


@fact
def phase0_runs():
    """The training minutes of ML-AirHockey's three Phase 0 runs, read from the run record."""
    p = facts.pin(AH)
    text, line = phase0_minutes(p.show(RUNS), p.show("README.md"))
    return V(text, p.src("file", "%s:%d" % (RUNS, line), "trainSeconds of the three first-table runs, in minutes",
                         RUNS, line), raw=text, num=True)


def ablation_passes(rec_text, row):
    """Episodes passed and run, over both motor modes, of one planner row of the ablation record."""
    res = json.loads(rec_text)["results"]
    won = total = 0
    for mode in res.values():
        r = mode[row]
        won += r["standard_passed"] + r["multistage_passed"]
        total += r["standard_total"] + r["multistage_total"]
    return won, total


def _claim(claimed, won, total, what):
    if claimed != "%d/%d" % (won, total):
        raise Refusal("%s says %s; %s holds %d of %d" % (what, claimed, ABLATION, won, total))


@fact
def layer4_passed():
    """The LoRA-tuned planner's episodes passed in the committed ablation, held to the README's "20/20"."""
    p = facts.pin(PM)
    rec = p.show(ABLATION)
    won, total = ablation_passes(rec, LLM_ROW)
    m = re.search(r"our \*\*(\d+/\d+) LoRA-tuned", p.show("README.md"))
    if not m:
        raise Refusal("Portal-ML's README no longer gives the LoRA-tuned planner's score")
    _claim(m.group(1), won, total, "Portal-ML's README")
    line = _line_of(rec, '"%s"' % LLM_ROW)
    return V("%d of %d" % (won, total), p.src("file", "%s:%d" % (ABLATION, line), "episodes passed, both motor modes",
                                              ABLATION, line), raw="%d/%d" % (won, total), num=True)


@fact
def no_planner_passed():
    """The same chambers with no Layer 4, from the same record, held to the CHANGELOG's "14/20"."""
    p = facts.pin(PM)
    rec = p.show(ABLATION)
    won, total = ablation_passes(rec, NONE_ROW)
    m = re.search(r"^    - 3-layer \(`none`\): `(\d+/\d+)`", p.show("CHANGELOG.md"), re.M)
    if not m:
        raise Refusal("Portal-ML's CHANGELOG no longer gives the three-layer score")
    _claim(m.group(1), won, total, "Portal-ML's CHANGELOG")
    line = _line_of(rec, '"%s"' % NONE_ROW)
    return V("%d of %d" % (won, total), p.src("file", "%s:%d" % (ABLATION, line), "episodes passed, both motor modes",
                                              ABLATION, line), raw="%d/%d" % (won, total), num=True)


@fact
def ablation_date():
    """The day the ablation record was made, by its own generated_at."""
    p = facts.pin(PM)
    rec = p.show(ABLATION)
    d = json.loads(rec)["generated_at"][:10]
    line = _line_of(rec, '"generated_at"')
    return V(d, p.src("file", "%s:%d" % (ABLATION, line), "generated_at", ABLATION, line), raw=d, num=True)


def chambers(trace_text):
    """chamber -> (steps, its last step's success), from a live trace of one step per line."""
    out = {}
    for x in trace_text.splitlines():
        if x.strip():
            r = json.loads(x)
            n, _ = out.get(r["chamber_id"], (0, False))
            out[r["chamber_id"]] = (n + 1, bool(r["success"]))
    return out


@fact
def live_sweep():
    """Chambers the live seven-chamber sweep ended in success, held to the README's own step counts."""
    p = facts.pin(PM)
    tr = chambers(p.show(LIVE7))
    done = sum(1 for _, ok in tr.values() if ok)
    m = re.search(r"\*\*7/7 PASS\*\* live with Multi-Skill Auto MLPs \(`83w\+208w\+44w`, `([\d/]+)` steps",
                  p.show("README.md"))
    if not m:
        raise Refusal("Portal-ML's README no longer gives the live sweep's steps")
    if m.group(1) and done != len(tr):
        raise Refusal("Portal-ML's README says 7/7 PASS; %s holds %d of %d chambers ending in success"
                      % (LIVE7, done, len(tr)))
    steps = "/".join(str(tr[k][0]) for k in sorted(tr, key=int))
    if m.group(1) != steps:
        raise Refusal("Portal-ML's README says %s steps; %s holds %s" % (m.group(1), LIVE7, steps))
    last = len([x for x in p.show(LIVE7).splitlines() if x.strip()])
    return V("%d of %d" % (done, len(tr)), p.src("file", "%s:%d" % (LIVE7, last), "chambers whose last step is a "
                                                 "success", LIVE7, last), raw="%d/%d" % (done, len(tr)), num=True)


@fact
def valve_steps():
    """Steps of the live run on Valve's unmodified chamber, to its success, held to the CHANGELOG's count."""
    p = facts.pin(PM)
    tr = chambers(p.show(LIVE_VALVE))
    if len(tr) != 1:
        raise Refusal("%s holds %d chambers; it is one run of one" % (LIVE_VALVE, len(tr)))
    n, ok = next(iter(tr.values()))
    m = re.search(r"\(3/3 repeatable in `(\d+)` steps", p.show("CHANGELOG.md"))
    if not ok or not m or int(m.group(1)) != n:
        raise Refusal("Portal-ML's CHANGELOG says %s steps; %s holds %d, success %s"
                      % (m.group(1) if m else "none", LIVE_VALVE, n, ok))
    return V(str(n), p.src("file", "%s:%d" % (LIVE_VALVE, n), "steps to the last, a success", LIVE_VALVE, n),
             raw=str(n), num=True)


# ---------------------------------------------------------------------------
# The account
# ---------------------------------------------------------------------------

def q(v, end=""):
    """A quoted figure: the source's words between quotation marks, any closing punctuation inside them."""
    return ["“", v, end + "”"]


def account():
    P = facts.prose
    paras = []
    paras.append(render(
        ["ML-AirHockey is "] + q(P(AH, "README.md", r"^(A small neural network that learns to play air hockey by "
                                                    r"neuroevolution),"), ",") + [" "] +
        q(P(AH, "README.md", r"neuroevolution, (meant to be played against and tinkered with in the browser)"), ".") +
        [" Its README calls it "] + q(P(AH, "README.md", r"^It is (a toy, on purpose) \("), ",") +
        [" and gives Logan's words from its roadmap: ",
         P(AH, "README.md", r"\((\"less 'scientific bit exact determinism' and more 'ML toy'\"), "), "."]))
    paras.append(render(
        ["It says it keeps "] + q(P(AH, "README.md", r"It keeps (a few checks that can fail and a dated record of "
                                                    r"every training run), so that"), ".") +
        [" Its front door is ", C("node " + facts.exists(AH, "tools/check.ts").text), ", which "] +
        q(P(AH, "README.md", r"^It (runs every gate, then each gate's negative control: the same gate against a "
                              r"planted fault, which must fail)\."), ".") +
        [" Each run appends a line to its run record "] +
        q(P(AH, "README.md", r"^Each run appends a line to \[records/runs\.jsonl\]\([^)]*\), (with the machine, the "
                              r"code's hash, the settings and the learning curve)"), ".")))
    paras.append(render(
        ["Its model, its PHASE0.md says, is a "] +
        q(P(AH, "docs/PHASE0.md", r"^- \*\*The model:\*\* a (network of 10 inputs, 16 hidden units and 2 outputs "
                                   r"\(210 weights\)), unless a run's record says otherwise\.", num=True), ",") +
        [" and it adds: "] +
        q(P(AH, "docs/PHASE0.md", r"\(210 weights\), (unless a run's record says otherwise)\."), ".")))
    paras.append(render(
        ["Its README dates its results, oldest first. "] +
        q(P(AH, "README.md", r"^\*\*(Phase 0, the headless spike, measured \(2026-11-26\)\.)\*\*", num=True)) +
        [" "] +
        q(P(AH, "README.md", r"^\*\*Phase 0, the headless spike, measured \(2026-11-26\)\.\*\* (Grown from random "
                              r"weights and trained only against itself, the model beat the reference bot in 70% of "
                              r"matches after 3\.5, 6\.0 and 6\.75 minutes of training in three runs, on one desktop "
                              r"with six worker threads)\.", num=True), ".") +
        [" Its PHASE0.md adds: "] +
        q(P(AH, "docs/PHASE0.md", r"\*\*(Phase 0's three runs were measured on `table-v1` and are not comparable "
                                   r"with any later run\.)\*\*", num=True)) +
        [" The run record holds those runs at ", phase0_runs(), " minutes of training."]))
    paras.append(render(
        ["Then, the same day: "] +
        q(P(AH, "README.md", r"^\*\*Steadier learning, measured the same day\.\*\* (Re-scoring each generation's "
                              r"champion before naming it made the curve climb higher and hold longer, though it "
                              r"still collapses at times)\."), ".") +
        [" And on the latest day: "] +
        q(P(AH, "README.md", r"^\*\*(Pinning the best champion, measured 2026-12-01, did not help)\.\*\* ",
            num=True), ".") + [" "] +
        q(P(AH, "README.md", r"^\*\*Pinning the best champion, measured 2026-12-01, did not help\.\*\* (Keeping the "
                              r"best champion so far as a permanent opponent held its level less well than steady, "
                              r"and two of its three runs never reached 70%)", num=True), ".") +
        [" In the browser, it says: "] +
        q(P(AH, "README.md", r"(Once, in Chrome on the desktop it was written on, it reached the 70% bar after 4:25 "
                              r"of training, confirmed on 400 fresh matches)\.", num=True), ".")))
    paras.append(render(
        ["Its CLAUDE.md names its method: "] +
        q(P(AH, "CLAUDE.md", r"^(The method is Logan's HonestFramework and ParcelRound, applied \*\*light\*\*)"), ",") +
        [" and says of ParcelRound: "] +
        q(P(AH, "CLAUDE.md", r"(No parcel rounds until there are three or more independent pieces)\."), ".")))

    paras.append(render(
        ["Portal-ML is a "] +
        q(P(PM, "README.md", r"^A \*\*(4-layer decoupled neuroevolutionary reasoning agent)\*\* for \*Portal 1\*",
            num=True)) + [" for "] +
        q(P(PM, "README.md", r"reasoning agent\*\* for \*(Portal 1)\* \(Source Engine\)", num=True), ".") +
        [" Of its layers its README gives reactive reasoning as a "] +
        q(P(PM, "README.md", r"^2\. \*\*Layer 2 \(Reactive Reasoning\):\*\* (Frozen 24-node evolved Behavior Tree "
                              r"DSL)", num=True), ",") + [" motor control as "] +
        q(P(PM, "README.md", r"^3\. \*\*Layer 3 \(Motor Control\):\*\* (6-DOF `MoveVector` \+ automatic multi-skill "
                              r"routing across neuroevolved MLPs)", num=True), ",") +
        [" and strategic memory as a planner that can be "] +
        q(P(PM, "README.md", r"our \*\*20/20 (LoRA-tuned `1\.16 GiB` `LFM2\.5-1\.2B`)", num=True), ".")))
    paras.append(render(
        ["Its README states the claim as architectural: "] +
        q(P(PM, "README.md", r"^(The core claim is architectural: separating \*strategic sequencing\* \(Layer 4\) "
                              r"and \*causal subgoal reasoning\* \(Layer 2\) from \*low-level motor skills\* "
                              r"\(Layer 3\))", num=True,
            display="The core claim is architectural: separating strategic sequencing (Layer 4) and causal "
                    "subgoal reasoning (Layer 2) from low-level motor skills (Layer 3)"), ".") +
        [" What the committed runs show of that planner: its ablation record, made ", ablation_date(),
         ", holds the LoRA-tuned planner at ", layer4_passed(), " episodes passed, over the standard chambers and "
         "the multi-stage ones with scripted and neural motor control, and the same episodes with no planner at ",
         no_planner_passed(), ". Its record of the live sweep with that planner ends ", live_sweep(),
         " chambers in success, and its record of Valve's unmodified chamber ends in success at step ",
         valve_steps(), "."]))
    paras.append(render(
        ["Its README dates its status ", P(PM, "README.md", r"^## Status \((2026-11-27)\)$", num=True),
         " and its changelog lists what it leaves for later under "] +
        q(P(PM, "CHANGELOG.md", r"^### (Known `v1\.0\.0` Scope Boundaries \(Queued for `v1\.1\+`\))$", num=True),
          ":") + [" "] +
        q(P(PM, "CHANGELOG.md", r"^- (Multi-bend campaign corridors \(`testchmb_a_02` Room 2\) need an "
                                 r"`IEngineTrace`-validated 2D/3D `A\*` waypoint pathfinder) \(Milestone 11\)\.",
            num=True), ".") +
        [" Its front door is ", C("python " + facts.exists(PM, "tools/check.py").text + " --control"), "."]))

    paras.append(render(
        ["Undertone is "] +
        q(P(UT, "README.md", r"^A research project: (a small machine-learning model in FPGA fabric whose weights "
                              r"stay adaptable while it runs, on one AMD Alveo U50), tested on whether it can "
                              r"learn to find faint signals it previously missed\.", num=True), ",") +
        [" tested on whether it can "] +
        q(P(UT, "README.md", r"^A research project: a small machine-learning model in FPGA fabric whose weights "
                              r"stay adaptable while it runs, on one AMD Alveo U50, tested on whether it can "
                              r"(learn to find faint signals it previously missed)\.", num=True), ".") +
        [" Of its name: "] +
        q(P(UT, "README.md", r"^(The name is the thing it listens for: a faint signal under the noise)\."), ".")))
    rounds = [
        r"Round 1 \(2026-11-23\): the reference model and the statistics, in software",
        r"Round 2 \(2026-11-23\): the fabric in simulation, and a learner in software",
        r"Round 3 \(2026-11-24 and 25\): first light on the card",
        r"Round 4 \(2026-11-25\): stage E0 on the card, and stage E2 in software",
        r"Round 5 \(2026-11-25 to 27\): learning in the fabric",
        r"Round 6 \(2026-11-27 to 30\): routing, the build and the host",
        r"Round 7 \(2026-11-30 and 12-01\): drift in the fabric",
    ]
    lead = render(["Its README says the work is done in "] +
                  q(P(UT, "README.md", r"The work is done in (rounds, each with a plan the owner approves):")) +
                  [", and dates each round:"])
    lis = "".join("<li>%s</li>" % render(q(P(UT, "README.md", r"^- \*\*(%s)\.\*\*" % r, num=True), "."))
                  for r in rounds)
    held = render(
        ["What it holds itself to, in its README's words: "] +
        q(P(UT, "README.md", r"^\*\*(When two parts of this project disagree, the reference model is right)\.\*\*"),
          ".") + [" "] +
        q(P(UT, "README.md", r"^(Every card result is bit identity with the model, on one card, at its image's "
                              r"clock)\."), ".") + [" "] +
        q(P(UT, "README.md", r"(A sensitivity figure, E2's \+0\.35 among them, is a result in software, which the "
                              r"card's records reproduce word for word and add nothing to)\.", num=True), ".") +
        [" Of that result, in software: "] +
        q(P(UT, "README.md", r"^  - \*\*Stage E2 for that learner, in software:\*\* (its set, named before the run, "
                              r"finds 47% of 100,000 held-out injections of the new pulse, where the frozen model "
                              r"finds 12%: a gain of \+0\.35)", num=True), "."))
    notyet = render(
        ["Not yet shown, in its README's own list: ",
         P(UT, "README.md", r"^- \*\*(stage E3 on the card):\*\*", num=True), "; ",
         P(UT, "README.md", r"^- \*\*(s24x3 on the card),\*\*", num=True), "; ",
         P(UT, "README.md", r"^- \*\*(noise-colour drift),\*\*"), "; ",
         P(UT, "README.md", r"^- \*\*(stage E1 by the fabric's own learner on the card):\*\*", num=True), "; ",
         P(UT, "README.md", r"^- \*\*(a clock above 100 MHz)\.\*\*", num=True), ". It adds: "] +
        q(P(UT, "README.md", r"^(By the owner's word of 2026-12-01, a first release, v1\.0, waits for stage E3 on the "
                              r"card, and for a try of the 24-bit three-channel format and of drift)", num=True),
          ".") +
        [" Its ledger is "] +
        q(P(UT, "README.md", r"^\| \[docs/VALIDATION\.md\]\([^)]*\) \| (The append-only ledger: what ran, when, and "
                              r"what it does and does not show)\. \|"), ";") +
        [" its front door is ", C("bash " + facts.exists(UT, "verify/run.sh").text), "."])
    body = "".join("<p>%s</p>" % h for h in paras)
    return body + "<p>%s</p><ul class=\"plain\">%s</ul><p>%s</p><p>%s</p>" % (lead, lis, held, notyet)


# ---------------------------------------------------------------------------
# The door (decision 58): Logan's words of 2026-12-01, stored exactly as he chose them, with the final full
# stop. (Round 4's design said the other doors are stored without one; Film's, at least, is stored with it, and
# no page adds one to a door.) A stated limit: check_door holds the printed door to door(), and nothing compares
# DOOR with SPEC's decision 58, so DOOR's words are held to Logan's by reading (verifier-P3, round 4).
# ---------------------------------------------------------------------------

DOOR = ("bring a task, a budget and a test that can fail — and see how small a model learns it, with every "
        "run dated.")


def door():
    return facts.stated(DOOR, "Logan", "2026-12-01")


def door_html(ctx):
    d = render(door())
    if "Propose" in ctx["built"]:
        return '<p class="cta">%s <a href="%s">Propose a thread</a>.</p>' % (d, ctx["built"]["Propose"])
    return '<p class="cta">%s The Propose page isn’t built yet, so this isn’t a link.</p>' % d


def _bare(h):
    """Rendered HTML without its figure ids: each call of door() is a fact of its own, with its own id."""
    return re.sub(r' data-f="\d+"', "", h)


def check_door(printed, where):
    """The paragraph a page prints for the door must hold exactly what door() renders: a door retyped, by a word,
    is refused by name. -> printed."""
    if _bare(render(door())) not in _bare(printed):
        raise Refusal("%s prints a door that is not Machine learning's own door()" % where)
    return printed


def render_page(ctx):
    door_body = check_door(door_html(ctx), "the Machine learning thread page")
    return ('<div class="measure"><p class="lede">The thread’s projects, each said in its own README’s words at its pin: a '
           'small network evolved to play air hockey, a layered agent for Portal, and a learner in FPGA '
           'fabric.</p></div>'
           '<h2><small>I</small>The account</h2>%s'
           '<h2><small>II</small>This thread’s part of the map</h2>%s'
           '<h2><small>III</small>Its door</h2>%s'
           % (account(), mapgen.lane_slice(3), door_body))


def controls():
    out = []

    # 1. The door retyped by one word.
    real = door().text
    retyped = real.replace("small", "tiny", 1)
    page = door_html({"built": {"Propose": "propose.html"}}).replace(esc(real), esc(retyped), 1)
    try:
        check_door(page, "a planted copy")
        out.append(("door-retyped", False, "a door retyped by one word: passed"))
    except Refusal as e:
        out.append(("door-retyped", "not Machine learning's own door()" in str(e), "a door retyped by one word: %s" % e))

    # 2. Each figure read from a record is refused when the README's figure is not the record's.
    p = facts.pin(PM)
    rec = p.show(ABLATION)
    flipped = json.loads(rec)
    flipped["results"]["scripted"][LLM_ROW]["multistage_passed"] -= 1
    won, total = ablation_passes(json.dumps(flipped), LLM_ROW)
    try:
        _claim("20/20", won, total, "Portal-ML's README")
        out.append(("record-ablation", False, "one episode flipped to failed: passed"))
    except Refusal as e:
        out.append(("record-ablation", "holds 19 of 20" in str(e), "one episode flipped to failed: %s" % e))

    a = facts.pin(AH)
    runs = [json.loads(x) for x in a.show(RUNS).splitlines() if x.strip()]
    for r in runs:
        if r["runId"].endswith("135538Z-self-s2"):
            r["result"]["trainSeconds"] = 300.0
    try:
        phase0_minutes("\n".join(json.dumps(r) for r in runs), a.show("README.md"))
        out.append(("record-phase0", False, "one run's training time changed: passed"))
    except Refusal as e:
        out.append(("record-phase0", "the README says" in str(e), "one run's training time changed: %s" % e))

    live = [json.loads(x) for x in p.show(LIVE7).splitlines() if x.strip()]
    last5 = max(i for i, r in enumerate(live) if str(r["chamber_id"]) == "5")
    live[last5]["success"] = False
    tr = chambers("\n".join(json.dumps(r) for r in live))
    out.append(("record-live", sum(1 for _, ok in tr.values() if ok) == 6,
                "chamber 5's last step made a failure: %d of %d chambers end in success"
                % (sum(1 for _, ok in tr.values() if ok), len(tr))))
    return out
