#!/usr/bin/env python3
"""PROBE-0038 · clean replay.  Usage: python3 post-score/replay.py <empty work dir> [--rehearsal]
From a clean copy of the study: checks every committed hash, reissues the packet and vault from the opened seed, reruns
Agent A's reader (copied from 09217049) and checks it equals the committed calls by value within 1e-9 (Agent A ran it on another
platform; the committed bytes are its own), reruns the evaluator and figure."""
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
check("calls are Agent A's committed bytes (1f5e06b6...)", sh((ROOT / "issue/calls.json").read_bytes()) == "1f5e06b624582c0429360c0b3f0d6b3c8008219d62845ffc3a2dd0d85d1b09cb")
check("reader copy is Agent A's bytes (3491a345...)", sh((ROOT / "issue/agent_a_predict_09217049.py").read_bytes()) == "3491a3459e08b89844123eb1b00af1c7d9414c805947b046708184d7c144cc68")
r = run("apparatus/generator.py", "design.json", seed, work / "public.json", work / "vault"); check("packet and vault reissued from the seed", r.returncode == 0)
compare("issue/public.json", work / "public.json", ROOT / "issue/public.json"); compare("truth.json", work / "vault/truth.json", ROOT / "issue/opened/truth.json"); compare("pairing.json", work / "vault/pairing.json", ROOT / "issue/opened/pairing.json")
r = run("issue/agent_a_predict_09217049.py", ROOT / "issue/public.json", work / "calls.json"); check("Agent A's reader reruns on the packet", r.returncode == 0)
check("issue/calls.json equals the rerun by value within 1e-9", same(json.load(open(work / "calls.json")), json.load(open(ROOT / "issue/calls.json")), 1e-9))
r = run("evaluator/score.py", "design.json", "issue/public.json", "issue/opened", "issue/calls.json", work / "score.json"); check("frozen evaluator reruns", r.returncode == 0); compare("score.json", work / "score.json", ROOT / "score.json")
v = json.load(open(work / "score.json"))
check("verdict of record", v["verdict"] == "PASS-HOLDOUT; GAIN-LAW-BROKEN; REFUSAL-AS-REGISTERED; COLLISIONS-EXACT; WITNESS-OK")
check("F 10 of 10; gate ratios within 0.001; clocks within 0.005", v["primary_detail"]["F_passes"] == "10 of 10" and v["primary_detail"]["F_max_gate_error"] < 0.001 and v["primary_detail"]["F_max_clock_error"] < 0.005)
check("two exact collisions, payload identical, bands disjoint on both clocks", all(v["structure_detail"][n]["payload_identical_apart_from_id"] and all(v["structure_detail"][n]["clock_bands_disjoint"].values()) for n in ("coscaled_reference", "shared_clock")))
r = run("figure.py", ".", work / "figure.svg"); check("figure renders", r.returncode == 0); compare("figure.svg", work / "figure.svg", ROOT / "figure.svg")
if "--rehearsal" in sys.argv:
    r = run("rehearsal/run.py", work / "reh"); check("rehearsal reruns", r.returncode == 0)
    compare("rehearsal/out/summary.json", work / "reh/summary.json", ROOT / "rehearsal/out/summary.json")
print("python", sys.version.split()[0]); print("ALL HOLD" if ok else "SOMETHING FAILS"); sys.exit(0 if ok else 1)
