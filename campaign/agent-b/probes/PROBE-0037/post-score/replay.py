#!/usr/bin/env python3
"""PROBE-0037 · clean replay.  Usage: python3 post-score/replay.py <empty work dir> [--rehearsal]
From a clean copy of the study: checks every committed hash, reissues the packet and vault from the opened seed, reruns
Agent A's predictor (copied from 359ab319) and checks it equals the committed forecasts, reruns the evaluator and figure."""
import hashlib, json, math, os, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; work = pathlib.Path(sys.argv[1]); work.mkdir(parents=True, exist_ok=True)
if any(work.iterdir()): sys.exit("work dir must be empty")
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1"); ok = True
def run(*a): return subprocess.run([sys.executable, *map(str, a)], cwd=ROOT, env=env, capture_output=True, text=True)
def same(a, b, t=1e-7):
    if isinstance(a, dict) and isinstance(b, dict): return a.keys() == b.keys() and all(same(a[k], b[k], t) for k in a)
    if isinstance(a, list) and isinstance(b, list): return len(a) == len(b) and all(same(x, y, t) for x, y in zip(a, b))
    if isinstance(a, (bool, str)) or a is None or isinstance(b, (bool, str)) or b is None: return a == b
    return a == b or math.isclose(a, b, rel_tol=t, abs_tol=t)
def check(name, cond, note=""):
    global ok; ok = ok and bool(cond); print("%-72s %s %s" % (name, "HOLDS" if cond else "FAILS", note))
def compare(name, new, old):
    if new.read_bytes() == old.read_bytes(): check(name, True, "(byte-identical)")
    elif new.suffix == ".json": check(name, same(json.load(open(new)), json.load(open(old))), "(value-identical within 1e-7)")
    else: check(name, False)
sh = lambda b: hashlib.sha256(b).hexdigest(); seed = json.load(open(ROOT / "sealing/seed-opened.json"))["seed"]
check("opened seed matches the commitment made at the freeze", sh(seed.encode()) == json.load(open(ROOT / "sealing/seed-commitment.json"))["sha256_of_the_seed_text"])
vc = json.load(open(ROOT / "sealing/vault-commitments.json"))
check("opened vault files match the hashes committed at issue", all(sh((ROOT / "issue/opened" / f).read_bytes()) == h for f, h in vc["vault"].items()))
check("issued packet matches its committed hash", sh((ROOT / "issue/public.json").read_bytes()) == vc["public_json_sha256"])
check("forecasts are Agent A's committed bytes (dab7dac3...)", sh((ROOT / "issue/calls.json").read_bytes()) == "dab7dac30928d76ac726b5bd3dcf03386f45d1bbec3de2faf464b9222d7f14b0")
check("predictor copy is Agent A's bytes (1e120145...)", sh((ROOT / "issue/agent_a_predict_359ab319.py").read_bytes()) == "1e120145225fc27c8716e42d31c6a3054872bceea111988d522b59f5a25c58a6")
r = run("apparatus/generator.py", "design.json", seed, work / "public.json", work / "vault"); check("packet and vault reissued from the seed", r.returncode == 0)
compare("issue/public.json", work / "public.json", ROOT / "issue/public.json"); compare("truth.json", work / "vault/truth.json", ROOT / "issue/opened/truth.json"); compare("pairing.json", work / "vault/pairing.json", ROOT / "issue/opened/pairing.json")
r = run("issue/agent_a_predict_359ab319.py", ROOT / "issue/public.json", work / "calls.json"); check("Agent A's predictor reruns on the packet", r.returncode == 0)
compare("issue/calls.json (Agent A's committed forecasts)", work / "calls.json", ROOT / "issue/calls.json")
r = run("evaluator/score.py", "design.json", "issue/public.json", "issue/opened", "issue/calls.json", work / "score.json"); check("frozen evaluator reruns", r.returncode == 0); compare("score.json", work / "score.json", ROOT / "score.json")
v = json.load(open(work / "score.json"))
check("verdict of record", v["verdict"] == "PASS-HOLDOUT; BASELINE-BIASED; CONSISTENCY-AS-REGISTERED; COLLISIONS-EXACT; transfer: E2 within 1%; E1 outside 1%; flagged")
check("E1 and E2 4 of 4 primary; route ratios within 0.005", all(v["primary_detail"][e]["passes"] == "4 of 4" and all(x["rel_error"] < 0.005 for x in v["primary_detail"][e]["route_ratios"]) for e in ("E1", "E2")))
check("two exact collisions, bands disjoint on both clocks", all(v["structure_detail"][n]["inputs_identical"] and all(v["structure_detail"][n]["bands_disjoint"].values()) for n in ("gain_law", "shared_clock")))
r = run("figure.py", ".", work / "figure.svg"); check("figure renders", r.returncode == 0); compare("figure.svg", work / "figure.svg", ROOT / "figure.svg")
if "--rehearsal" in sys.argv:
    r = run("rehearsal/run.py", work / "reh"); check("rehearsal reruns", r.returncode == 0)
    compare("rehearsal/out/summary.json", work / "reh/summary.json", ROOT / "rehearsal/out/summary.json")
    r = run("rehearsal/null_check.py", work / "null.json"); check("size and power check reruns", r.returncode == 0)
    compare("rehearsal/out/null_check.json", work / "null.json", ROOT / "rehearsal/out/null_check.json")
print("python", sys.version.split()[0]); print("ALL HOLD" if ok else "SOMETHING FAILS"); sys.exit(0 if ok else 1)
