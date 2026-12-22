"""Agent B step back, 22 Dec 2026: score every number in inventory.tsv by rule.md."""
import csv, math
from fractions import Fraction as F
from scipy.stats import norm
import z3

# 1. TM1 power at JUNO's next release (JUNO first result: 0.3092 +- 0.0087 in 59.1 days, arXiv 2511.14593)
tm1, juno, s0, d0 = 0.31849, 0.3092, 0.0087, 59.1
print("TM1 power, assuming statistics-limited scaling of JUNO's error")
for days in (200, 365, 730):
    s = s0 * math.sqrt(d0 / days)
    z = abs(tm1 - juno) / s
    pw = norm.cdf(z - 1.96) + norm.cdf(-z - 1.96)
    print(f"  {days:4d} days: sigma {s:.4f}, separation {z:.2f} sigma, power {pw:.2f}")

# 2. Scores
CL = {'mech': F(1,2), 'failed': F(1,5), 'none': F(1,10), 'nogo': F(1,50)}
T = F(1,2)*F(1,2)*F(2,11)
rows = list(csv.DictReader(open('inventory.tsv'), delimiter='\t'))
def prem(r): return [] if r['premises'] == '-' else r['premises'].split(',')
def score(r, k=F(1), dw=F(0), h=None, u='lin'):
    P = F(1)
    for p in prem(r): P *= min(F(1), CL[p]*k)
    W = F(r['W']) if F(r['W']) == 0 else min(F(1), max(F(0), F(r['W']) + dw))  # no power is added where no observable exists
    H = F(r['h']) if h is None else h
    n = len(r['sectors'].split(','))
    U = F(n, 11) if u == 'lin' else math.sqrt(n/11)
    return P * W * H * (F(U) if not isinstance(U, F) else U)
print(f"\nThreshold T = {T} = {float(T):.4f}")
out = []
for r in rows:
    b = score(r)
    lo = min(score(r, k, dw) for k in (F(1,2), F(3,2)) for dw in (F(-1,10), F(1,10)))
    gen = score(r, F(2), F(1,5), F(1), 'sqrt')
    W = max(F(r['W']), F(0)); H = F(r['h']); n = len(r['sectors'].split(','))
    need = (T / (W*H*F(n,11))) if W > 0 else None
    out.append((float(b), r['id'], float(lo), float(gen), None if need is None else float(need), r['furthest']))
out.sort(reverse=True)
print(f"{'id':8s} {'baseline':>9s} {'box min':>8s} {'generous':>9s} {'P needed':>9s}  status")
for b, i, lo, g, nd, st in out:
    nds = '  no data' if nd is None else (f"{nd:9.3f}" if nd <= 1 else '  >1 (W)')
    print(f"{i:8s} {b:9.5f} {lo:8.5f} {g:9.4f} {nds}  {st}{'  CLEARS' if b >= T and lo >= T/2 else ''}")
print("\nItems that clear the decision rule:", [i for b,i,lo,g,nd,st in out if b >= float(T) and lo >= float(T)/2] or "none")
print("Items over T only at the generous corner (refuted items left out):", [i for b,i,lo,g,nd,st in out if g >= float(T) and b < float(T) and st != 'refuted'])

# 3. Z3: over the whole moderate box (continuous, not only corners), no item reaches T
print("\nZ3 check over the continuous moderate box")
ok = True
for r in rows:
    s = z3.Solver()
    k = z3.Real('k'); dw = z3.Real('dw')
    s.add(k >= z3.Q(1,2), k <= z3.Q(3,2), dw >= z3.Q(-1,10), dw <= z3.Q(1,10))
    P = z3.RealVal(1)
    for p in prem(r):
        c = CL[p]; v = z3.Real(f'p_{len(s.assertions())}')
        s.add(v == z3.If(c*k > 1, 1, z3.RealVal(c.numerator)/c.denominator*k)) if False else None
        s.add(v == z3.If(z3.RealVal(c.numerator)/c.denominator*k > 1, z3.RealVal(1), z3.RealVal(c.numerator)/c.denominator*k))
        P = P * v
    w0 = F(r['W']); W = z3.Real('W')
    s.add(W == z3.If(z3.RealVal(w0.numerator)/w0.denominator + dw > 1, z3.RealVal(1),
                z3.If(z3.RealVal(w0.numerator)/w0.denominator + dw < 0, z3.RealVal(0), z3.RealVal(w0.numerator)/w0.denominator + dw)))
    h = F(r['h']); n = len(r['sectors'].split(','))
    s.add(P * W * z3.RealVal(h.numerator)/h.denominator * z3.RealVal(n)/11 >= z3.RealVal(T.numerator)/T.denominator)
    res = s.check()
    if res != z3.unsat: ok = False; print("  reaches T:", r['id'], res)
print("  unsat for all", len(rows), "items: no point of the box reaches T" if ok else "")
