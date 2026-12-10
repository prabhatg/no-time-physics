"""Audit the packet ledger and observational degeneracies without running the predictor."""
import csv
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Run the audit with assertions enabled.")


def indexed(name, key="id"):
    rows = {}
    with open(name + ".csv", newline="") as src:
        for row in csv.DictReader(src):
            assert row[key] and row[key] not in rows and None not in row.values(), name
            rows[row[key]] = row
    return rows


cases, records, truth, results = map(indexed, ("cases", "records", "truth", "results"))
assert len(cases) == 315 and cases.keys() == records.keys() == truth.keys() == results.keys()
settings = indexed("settings", "kind")
drives = [(5000, 3000, 4000), (4871, 2789, 4123), (5107, 3167, 3829)]
zeros = [(-30, -30), (0, 0), (30, 30), (-30, 30), (30, -30)]
links = [(a, b, "none") for a, b in zeros] + [(0, 0, "heat"), (0, 0, "split")]
pairs = {}
for key, c in cases.items():
    rec, out = records[key], results[key]
    t = {k: int(v) for k, v in truth[key].items() if k != "id"}
    kind, lost = c["kind"], c["lost"]
    assert all(c[k] == v for k, v in settings[kind].items()), key
    drive = x, n, home = tuple(int(c[k]) for k in ("nx", "ny", "nh"))
    z0, z1 = int(c["zero0"]), int(c["zero1"])
    e = z1 - z0
    pairs[drive, (z0, z1, lost), kind] = key
    a, b, u, v, d, r, p, h, m = (int(c[k]) for k in
        "returned exported initial final dump reverse parasitic bypass misroute".split())
    peak = n + u + a + h
    assert 0 <= m <= d and 0 <= max(u, v) <= 100 and b + v + d + r + p <= peak <= 4096
    assert min(a, b, u, v, r, p, h) >= 0 and abs(e) <= 60

    # Reconstruct counts and both sides of the ledger independently of the routing code.
    f = peak - b - v - d - r
    y = f - r
    assert (t["forward"], t["backward"], t["shunted"], t["y"]) == (f, r, d, y)
    assert (t["preload"], t["drain"], t["hidden"], t["reset"]) == (20*u, 20*v, 20*h, 10)
    other = 12*x + 15*home
    assert t["work"] == other + 20*(f-p) + 16*(r+p)
    assert t["friction"] == 4*(r+p) + 20*m and t["disposal"] == 20*(d-m)
    assert t["total"] == int(rec["q"]) + int(rec["inlet"]) + t["preload"] + t["hidden"] + 10
    assert t["total"] == sum(t[k] for k in ("work", "friction", "disposal", "drain", "reset")) + int(rec["outlet"])
    expected = dict(q=other+20*n, x=x, h=home, inlet=20*a, outlet=20*b, k0=20*u+z0, k1=20*v+z1,
                    b="" if lost == "heat" else 20*d+4*(r+p), j="" if lost != "none" else 20*(d-m))
    assert set(rec) == set(expected) | {"id"}
    assert all(out[k] == rec[k] == str(value) for k, value in expected.items()), key
    assert (out["kind"], out["lost"], int(out["y"])) == (kind, lost, y)

    # Signed errors in twentieths of a tick. Missing readings require abstention.
    residuals = dict(old=20*(a-b+h-d-2*r)+e, gross=20*h+e-36*r+4*p, split=20*h+e+40*p+180*m)
    for name, residual in residuals.items():
        est, err, hit = (out[name + suffix] for suffix in ("", "_err", "_in"))
        if (name == "gross" and lost == "heat") or (name == "split" and lost != "none"):
            assert est == err == hit == "", key
        else:
            assert 20*(y-Fraction(est)) == 20*Fraction(err) == residual, key
            assert int(hit) == (abs(residual) <= 60), key
    assert int(out["conditional"]) == (h == p == m == 0)
    if lost == "none":
        lo, hi = Fraction(out["lo"]), Fraction(out["hi"])
        assert lo == Fraction(out["split"]) - 3 and hi == lo + 6 + 2*(r+p+5*m)
        assert int(out["interval_in"]) == (lo <= y <= hi)
        if h == p == m == 0:
            assert out["split_in"] == "1"
    else:
        assert out["lo"] == out["hi"] == out["interval_in"] == ""

assert set(pairs) == set(product(drives, links, settings)) and len(pairs) == 315
for drive, link in product(drives, links):
    batch = {k: pairs[drive, link, k] for k in settings}
    delta = {k: int(truth[i]["y"]) - drive[1] for k, i in batch.items()}
    assert delta == dict(quiet=0, inlet=15, shunt=-3, combined=12, store_release=12, export=-13,
                         one_dump=-1, five_back=-10, five_warm=0, wrong_bath=-1, mixed_back=3,
                         mixed_warm=13, hidden_inlet=12, cancel=-1, weak_back=-1)
    for first, second, gap in [("one_dump", "five_back", 9), ("wrong_bath", "five_back", 9),
                               ("five_warm", "five_back", 10), ("mixed_warm", "mixed_back", 10),
                               ("hidden_inlet", "shunt", 15)]:
        i, j = batch[first], batch[second]
        differences = {k for k in records[i] if k != "id" and records[i][k] != records[j][k]}
        assert differences == ({"j"} if first == "one_dump" and link[2] == "none" else set())
        assert int(truth[i]["y"]) - int(truth[j]["y"]) == gap
        assert int(truth[i]["work"]) - int(truth[j]["work"]) == (300 if first == "hidden_inlet" else 0)
    if link[2] == "none":
        q, c = (results[batch[k]] for k in ("quiet", "combined"))
        assert Fraction(c["split"]) - Fraction(q["split"]) == 12
        assert Fraction(c["lo"]) - Fraction(q["hi"]) == 6

# Opposing extreme drifts reduce the point gap to six. Adding the full uncertainty
# band to each shifted point then gives one shared endpoint.
for drive in drives:
    for col, lower, upper, gap in [("split", "split", "split", 6), ("bands", "lo", "hi", 0)]:
        low = min(Fraction(results[pairs[drive, l, "combined"]][lower]) for l in links if l[2] == "none")
        high = max(Fraction(results[pairs[drive, l, "quiet"]][upper]) for l in links if l[2] == "none")
        assert low - high == gap, col

print("315 balanced ledgers and residual checks. All 21 matched groups reproduce the signed gaps.")
print("Quiet versus combined minimum point gap 6. Opposite extreme drifts let the bands touch.")
