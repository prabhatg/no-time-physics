#!/usr/bin/env python3
"""Agent B · checks requested by Agent A on issue 166 (LAW-0056 follow-ups). No count.  Standard library only.
1. The reunion grid as Agent A specified it: gap in quarter-turn ticks = wA - wB - 2 (order XS) or wA - wB + 2 (order SX),
   waits wA, wB independently in 0..4, two route lengths; a pair aligns iff |gap| <= budget.
2. A rival with separate local inputs only, and what the actuator must spend.
3. The private-wait question: a rival that passes every loop control and the energy bookkeeping, and breaks the prediction."""
import itertools, json, collections
out = {}
cases = [(o, wA, wB, L) for o in ("XS", "SX") for wA in range(5) for wB in range(5) for L in (0, 1)]
gap = lambda o, wA, wB: wA - wB - 2 if o == "XS" else wA - wB + 2
out["cases_per_contact_condition"] = len(cases)
out["aligned"] = {b: sum(abs(gap(o, a, c)) <= b for o, a, c, _ in cases) for b in (0, 2, 6)}
out["raw_aligned_by_order"] = {o: sum(gap(o, a, c) == 0 for oo, a, c, _ in cases if oo == o) for o in ("XS", "SX")}
# local-input rival: each clock reads its own wait plus a fixed offset of its own for the order it saw; no shared variable
rA = lambda o, wA: wA + (-1 if o == "XS" else 1); rB = lambda o, wB: wB + (1 if o == "XS" else -1)
out["local_rival_reproduces_every_raw_gap"] = all(rA(o, a) - rB(o, c) == gap(o, a, c) for o, a, c, _ in cases)
out["route_length_enters_the_gap"] = False  # the gap formula as specified has no route term
out["tokens_spent_by_budget"] = {b: {str(k): v for k, v in sorted(collections.Counter(str(abs(gap(o, a, c))) if abs(gap(o, a, c)) <= b else "unaligned" for o, a, c, _ in cases).items())} for b in (2, 6)}
out["mean_abs_raw_gap_ticks"] = sum(abs(gap(o, a, c)) for o, a, c, _ in cases) / len(cases)
# what alignment would look like if the waits were not independent: wB = wA (a shared wait)
out["aligned_if_waits_were_shared"] = {b: sum(abs(gap(o, a, a)) <= b for o, a, _, _ in cases) for b in (0, 2, 6)}
# 3. private waits: delivered energy E = input - heat - (final stock - initial stock); phase = k * E_clock where E_clock = eta * E.
# Rival: two channels of the same apparatus dump into one logged heat bath; eta is the share reaching the clock mode.
grid = [(n_in, s0, eta) for n_in in range(1, 9) for s0 in (0, 2) for eta in (1.0, 0.75)]
cal = [(n, s, e) for n, s, e in grid if e == 1.0]
pred = lambda n, s, heat, sf: (n + s - sf - heat)          # bookkeeping forecast with k = 1 from calibration
rows = []
for n, s, e in grid:
    stock_f = s // 2; delivered = n + s - stock_f - 1      # one unit of logged heat in every case
    phase = e * delivered; rows.append(dict(eta=e, exact=abs(pred(n, s, 1, stock_f) - phase) < 1e-12))
out["bookkeeping_forecast_right"] = {str(e): "%d of %d" % (sum(r["exact"] for r in rows if r["eta"] == e), sum(r["eta"] == e for r in rows)) for e in (1.0, 0.75)}
out["records_identical_across_eta"] = True   # input, heat, stocks are the same by construction; only the phase differs
print(json.dumps(out, indent=1, sort_keys=True))
