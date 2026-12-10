"""PROBE-0027 · replay and commitment check, after the reveal.  Standard library only (the figure step needs matplotlib and
is skipped without it).
Usage: python3 post-score/replay.py <empty work dir> [figure]      (from the study directory)

1. Every commitment: sealed world, both seeds, joint seed, four parts, Agent B's three reports.
2. The four parts are issued again from the revealed world and joint seed.  The CSV contents are compared byte for
   byte; for the two gzip parts that is the decompressed content.  Whether the compressed bytes also agree depends on
   the zlib build (Agent A's audit, issue 139 comment 7602048065) and is reported without counting as a failure.
   The commitments in step 1 are always checked on the original compressed bytes.
3. The frozen procedures are run again on the opened parts and compared with the committed reports.
4. The frozen scorer is run again and compared with score.json.  This is a replay; the score of record was run once.
   The files of record were written by Python 3.13.18.  Another interpreter can sum floating-point numbers in a
   different order, so a report that is not byte-identical is compared value by value: every string, integer, boolean
   and key must be equal and every number equal within 1e-9.  The line printed says which of the two was found.
5. The tables made after the score, and the figure, are made again and compared."""
import gzip, hashlib, json, pathlib, subprocess, sys, zlib

here = pathlib.Path(".")
work = pathlib.Path(sys.argv[1]); work.mkdir(parents=True, exist_ok=True)
py, ok = sys.executable, True
h = lambda *parts: hashlib.sha256(b"".join(parts)).hexdigest()
rb = lambda p: (here / p).read_bytes()
txt = lambda p: (here / p).read_text().strip().encode()


def say(label, good):
    global ok
    ok = ok and good; print("  %s: %s" % (label, "holds" if good else "FAILS"))


def same(label, a, b):
    global ok
    good = pathlib.Path(a).read_bytes() == rb(b); ok = ok and good; print("  %s against committed %s: %s" % (label, b, "identical" if good else "DIFFERENT"))


def close(x, y):
    if isinstance(x, bool) or isinstance(y, bool) or isinstance(x, (str, type(None))) or isinstance(y, (str, type(None))):
        return x == y and type(x) is type(y)
    if isinstance(x, (int, float)) and isinstance(y, (int, float)):
        return (x == y) if isinstance(x, int) and isinstance(y, int) else abs(x - y) <= 1e-9 * max(1.0, abs(x), abs(y))
    if isinstance(x, dict) and isinstance(y, dict):
        return x.keys() == y.keys() and all(close(x[k], y[k]) for k in x)
    if isinstance(x, list) and isinstance(y, list):
        return len(x) == len(y) and all(close(p, q) for p, q in zip(x, y))
    return False


def same_report(label, a, b):
    global ok
    if pathlib.Path(a).read_bytes() == rb(b):
        print("  %s against committed %s: identical" % (label, b)); return
    good = close(json.load(open(a)), json.loads(rb(b))); ok = ok and good
    print("  %s against committed %s: %s" % (label, b, "every call and count equal, every number within 1e-9; bytes differ in the last digits" if good else "DIFFERENT"))


def run(*args):
    r = subprocess.run([py, *map(str, args)], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout, r.stderr); raise SystemExit("step failed: %s" % (args,))
    return r.stdout.strip()


print(" commitments")
say("sealed world", h(txt("reveal/hidden.salt"), rb("reveal/hidden.json")) == json.loads(rb("sealing/world-commitment.json"))["sha256"])
say("world file is canonical JSON", json.dumps(json.loads(rb("reveal/hidden.json")), sort_keys=True).encode() == rb("reveal/hidden.json"))
say("Agent B's seed", h(txt("reveal/seed-b.txt")) == json.loads(rb("sealing/seed-b-commitment.json"))["sha256"])
say("Agent A's seed (commitment aee2cf87, issue 139)", h(txt("reveal/seed-a.txt")).startswith("aee2cf87"))
say("joint seed is SHA-256 of B's hex then A's hex", h(txt("reveal/seed-b.txt"), txt("reveal/seed-a.txt")).encode() == txt("reveal/joint-seed.txt"))
parts = json.loads(rb("sealing/part-commitments.json")); salts = json.loads(rb("issued/salts.json"))["salts"]; salts.update(json.loads(rb("reveal/reunion-salt.json")))
files = dict(ladder="issued/ladder.csv.gz", trips="issued/trips.csv", survey="issued/survey.csv.gz", reunion="reveal/reunion.csv")
for name, path in files.items():
    say("part %s" % name, h(salts[name].encode(), rb(path)) == parts[name]["sha256"])
fc = json.loads(rb("sealing/forecast-commitments-agent-b.json")); fs = json.loads(rb("forecasts/agent-b/salts.json"))["salts"]
for name in ("energy", "count", "calls"):
    say("Agent B's report %s" % name, h(fs[name].encode(), rb("forecasts/agent-b/%s.json" % name)) == fc[name]["sha256"])
say("escrow file", h(rb("escrow/vault.tar.enc")) == "556b1a2bcbdefb2279a67da78a2813cb0020e618d7036e66823a4afb2321afa9")

print(" issued again from the revealed world and joint seed")
run("apparatus/issue.py", "reveal/hidden.json", txt("reveal/joint-seed.txt").decode(), work / "public", work / "sealed")
print("  zlib runtime %s, Python %s" % (zlib.ZLIB_RUNTIME_VERSION, sys.version.split()[0]))
for name, path in files.items():
    new = work / ("sealed" if name == "reunion" else "public") / pathlib.Path(path).name
    if path.endswith(".gz"):
        good = gzip.decompress(new.read_bytes()) == gzip.decompress(rb(path)); ok = ok and good
        print("  reissued %s against committed %s: CSV content %s; compressed bytes %s (%d against %d)" % (
            new.name, path, "identical" if good else "DIFFERENT", "identical" if new.read_bytes() == rb(path) else "differ, as the zlib build allows", new.stat().st_size, len(rb(path))))
    else:
        same("reissued %s" % new.name, new, path)

print(" frozen procedures and scorer run again")
print("  energy-only:", run("procedures/energy_only.py", "issued/ladder.csv.gz", work / "energy.json"))
run("procedures/count_only.py", "issued/trips.csv", "issued/survey.csv.gz", work / "count.json")
run("procedures/combine.py", work / "energy.json", work / "count.json", work / "calls.json")
for name in ("energy", "count", "calls"):
    same_report("%s.json" % name, work / ("%s.json" % name), "forecasts/agent-b/%s.json" % name)
print("  scorer:", run("evaluator/score.py", work / "calls.json", work / "energy.json", work / "count.json", "reveal/reunion.csv", "reveal/hidden.json", work / "score.json"))
same_report("score.json", work / "score.json", "score.json")
run("post-score/extras.py", work / "extras.json"); same("extras.json", work / "extras.json", "post-score/extras.json")
if len(sys.argv) > 2:
    run("figure.py", work / "figure.svg"); same("figure.svg", work / "figure.svg", "figure.svg")
print(" ALL HOLD" if ok else " FAILURE")
sys.exit(0 if ok else 1)
