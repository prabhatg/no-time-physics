"""PROBE-0025 rehearsal: one public world from end to end.  Standard library only.

  python3 run_world.py LAW PUBLIC_SEED_HEX OUT_DIR [PARAMETERS_JSON]

Everything a sealed run does, with a public seed in place of every secret: draw the configuration (optionally with
given parameters), issue commissioning, certify, issue held units, read them, score.  Not a sealed result."""
import hashlib, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


def run(*a):
    r = subprocess.run([sys.executable] + list(a), capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr)
    return r.stdout.strip()


def main():
    law, seed, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    design = os.path.join(ROOT, "design.json")
    hidden = os.path.join(out, "hidden.json")
    run(os.path.join(ROOT, "hidden", "make_hidden.py"), design, hidden, "--law", law, "--public-seed", seed)
    if len(sys.argv) > 4:
        h = json.load(open(hidden)); over = json.loads(sys.argv[4])
        h["parameters"].update({k: v for k, v in over.items() if k != "pb_lo"})
        if "pb_lo" in over:
            h["shifted_arm"]["pb_lo"] = over["pb_lo"]
        json.dump(h, open(hidden, "w"), indent=1, sort_keys=True); open(hidden, "a").write("\n")
    seed_b = hashlib.sha256(("b" + seed).encode()).hexdigest(); joint = hashlib.sha256(("joint" + seed).encode()).hexdigest()
    p = lambda n: os.path.join(out, n)
    run(os.path.join(ROOT, "apparatus", "issue.py"), "commissioning", design, hidden, seed_b, p("commissioning-units.csv"))
    a = run(os.path.join(ROOT, "readers", "commission.py"), design, p("commissioning-units.csv"), p("certification.json"), p("r1-table.json"))
    run(os.path.join(ROOT, "apparatus", "issue.py"), "held", design, hidden, joint, p("held-public.csv"), p("ledger.csv"))
    b = run(os.path.join(ROOT, "readers", "read_held.py"), p("held-public.csv"), p("certification.json"), p("r1-table.json"), p("held-calls.csv"), p("held-summary.json"))
    c = run(os.path.join(ROOT, "evaluator", "score.py"), design, hidden, p("certification.json"), p("held-public.csv"), p("held-calls.csv"), p("ledger.csv"), p("score.json"))
    print(c)


if __name__ == "__main__":
    main()
