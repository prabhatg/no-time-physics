#!/usr/bin/env python3
"""PROBE-0033 · clean replay.  Usage: python3 post-score/replay.py <empty work dir>
Run from the study directory of a clean copy.  Remakes the issue from the opened seeds, reruns the frozen predictor and
evaluator, the post-score description, the figure and the rehearsal.  Outputs are compared byte for byte, and otherwise
value by value (relative and absolute tolerance 1e-7: floating-point logarithms differ in the last digits between interpreters)."""
import hashlib, json, math, os, pathlib, shutil, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; work = pathlib.Path(sys.argv[1]); work.mkdir(parents=True, exist_ok=True)
if any(work.iterdir()): sys.exit("work dir must be empty")
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1"); ok = True
def run(*a, out=None):
    r = subprocess.run([sys.executable, *map(str, a)], cwd=ROOT, env=env, capture_output=True, text=True)
    if out is not None: open(out, "w").write(r.stdout)
    return r
def same(a, b, tol=1e-7):
    if isinstance(a, dict) and isinstance(b, dict): return a.keys() == b.keys() and all(same(a[k], b[k], tol) for k in a)
    if isinstance(a, list) and isinstance(b, list): return len(a) == len(b) and all(same(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, bool) or isinstance(b, bool) or a is None or b is None or isinstance(a, str) or isinstance(b, str): return a == b
    return a == b or math.isclose(a, b, rel_tol=tol, abs_tol=tol)
def check(name, cond, note=""):
    global ok; ok = ok and bool(cond); print("%-78s %s %s" % (name, "HOLDS" if cond else "FAILS", note))
def compare_dir(name, new, old, pattern):
    files = sorted(old.glob(pattern)); ident = sum((new / f.name).read_bytes() == f.read_bytes() for f in files); val = all(same(json.load(open(new / f.name)), json.load(open(f))) for f in files)
    check("%s (%d files)" % (name, len(files)), len(files) > 0 and val, "(%d byte-identical; the rest value-identical within 1e-7)" % ident if ident < len(files) else "(all byte-identical)")
def compare(name, new, old):
    if new.read_bytes() == old.read_bytes(): check(name, True, "(byte-identical)")
    elif new.suffix == ".json": check(name, same(json.load(open(new)), json.load(open(old))), "(value-identical within 1e-7)")
    else: check(name, False)
S = json.load(open(ROOT / "sealing/seeds-opened.json")); sc = json.load(open(ROOT / "sealing/seed-commitment.json")); vc = json.load(open(ROOT / "sealing/vault-commitments.json")); sha = lambda b: hashlib.sha256(b).hexdigest()
check("Agent B's opened seed matches the hash committed at the freeze", sha(S["agent_b_seed"].encode()) == sc["sha256_of_the_seed_text"])
check("joint seed = SHA-256 of Agent B's seed followed by Agent A's", sha((S["agent_b_seed"] + S["agent_a_seed"]).encode()) == S["joint_seed"] and sha(S["joint_seed"].encode()) == vc["sha256_of_the_joint_seed_text"])
check("Agent A's seed is the one recorded before the issue was made", S["agent_a_seed"] in vc["agent_a_seed_as_posted"])
check("144 opened vault files match the hashes committed before the calls", all(sha((ROOT / "issue/opened" / n).read_bytes()) == h for n, h in vc["vault"].items()) and len(vc["vault"]) == 144)
check("48 public records match the hashes committed with them", all(sha((ROOT / "issue/public" / n).read_bytes()) == h for n, h in vc["public"].items()) and len(vc["public"]) == 48)
r = run("hidden/make_issue.py", "design.json", S["joint_seed"], work / "public", work / "vault", out=work / "commitments.json"); check("issue remade from the joint seed", r.returncode == 0)
compare_dir("public records", work / "public", ROOT / "issue/public", "public-*.json"); check("public records byte-identical on this interpreter", all((work / "public" / f.name).read_bytes() == f.read_bytes() for f in (ROOT / "issue/public").glob("*.json")))
compare_dir("sealed counts", work / "vault", ROOT / "issue/opened", "sealed-*.json"); check("sealed counts byte-identical on this interpreter", all((work / "vault" / f.name).read_bytes() == f.read_bytes() for f in (ROOT / "issue/opened").glob("sealed-*.json")))
compare_dir("hidden worlds", work / "vault", ROOT / "issue/opened", "hidden-*.json"); compare_dir("truth files", work / "vault", ROOT / "issue/opened", "truth-*.json")
r = run("predictor/run.py", "design.json", work / "public", work / "calls"); check("frozen predictor reruns on the public records alone", r.returncode == 0); compare_dir("calls", work / "calls", ROOT / "issue/calls", "calls-*.json")
(work / "all").mkdir()
for d in (work / "public", work / "vault", work / "calls"):
    for f in d.glob("*.json"): shutil.copy(f, work / "all" / f.name)
r = run("evaluator/score.py", "design.json", work / "all", work / "score.json"); check("frozen evaluator reruns", r.returncode == 0); compare("score.json", work / "score.json", ROOT / "score.json")
v = json.load(open(work / "score.json")); t = v["totals"]
check("verdict of record: PASS", v["verdict"] == "PASS: 48 worlds graded; 496 of 496 clean predictions covered; 32 of 32 visible new directions flagged; 128 blind failures, none flagged, all on clocks moved by a direction the probes could not see")
check("no failure in any world; rank inside the determinate range in all 48", all(w["failures"] == [] and w["truth"]["rank_required"] <= w["rank_called"] <= w["truth"]["rank_allowed"] for w in v["per_world"]))
check("279 proportional pairs, none called distinct; 1,719 distinct pairs all called distinct", t["pairs_same"] == 279 and t["pairs_same_called_distinct"] == 0 and t["pairs_distinct"] == 1719)
check("112 in-span states, no false flag; 200 states refused; 40 predicted without a check", t["states_in_span"] == 112 and t["false_flags"] == 0 and t["must_refuse"] == 200 and t["unchecked_states"] == 40)
check("128 blind failures, none right, none absorbed", t["blind_failures"] == 128 and t["blind_right"] == 0 and t["absorbed_by_a_wide_interval"] == 0)
r = run("post-score/extras.py", ".", work / "extras.json"); check("post-score description reruns", r.returncode == 0); compare("post-score/extras.json", work / "extras.json", ROOT / "post-score/extras.json")
e = json.load(open(work / "extras.json"))
check("exact re-descriptions of the 48 issued worlds: 144 of 144 identical", e["exact_redescriptions_of_the_issued_worlds"] == {"basis: identical": 48, "common: identical": 48, "reader: identical": 48})
check("called rank above the number of quantities moved in 17 worlds, never below", e["rank"]["called_above_number_moved"] == 17 and e["rank"]["called_below_number_moved"] == 0)
check("smallest blind failure beyond 7 stated uncertainties; largest clean error below 3.1", e["blind_failures"]["smallest_abs_z"] > 7 and e["clean_predictions"]["largest_abs_z"] < 3.1)
r = run("figure.py", ".", work / "figure.svg"); check("figure renders", r.returncode == 0); compare("figure.svg", work / "figure.svg", ROOT / "figure.svg")
r = run("rehearsal/make_rehearsal.py", work / "reh"); check("rehearsal reruns", r.returncode == 0); compare("rehearsal/out/summary.json", work / "reh" / "summary.json", ROOT / "rehearsal/out/summary.json")
print("python", sys.version.split()[0]); print("ALL HOLD" if ok else "SOMETHING FAILS"); sys.exit(0 if ok else 1)
