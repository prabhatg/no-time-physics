#!/usr/bin/env python3
"""PROBE-0033 · predictor: the count-only instrument.   Usage: python3 predictor/instrument.py design.json public.json calls.json
Reads counts between common events and nothing else: no duration, no rate, no environment label, no clock name.
Calls: the visible differential rank; for every pair of clocks whether their counts stayed proportional on the tested
subspace; for every held-out state a mode (predict, predict-unchecked, flagged, refuse) and, unless flagged or refused,
predicted log counts of the non-probe clocks relative to the probes, with standard uncertainties."""
import json, math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent)); from common import linalg as LA

STATEMENTS = [
    "Counts fix each clock's response only relative to the other clocks: a response common to all clocks is absorbed by the window, so which class keeps time is a convention of this record.",
    "The directions found are latent: any invertible recombination of them fits equally. None is labelled density, temperature, field or length.",
    "The rank is the dimension of the environment subspace visible through relative counts. A direction common to all clocks, or one to which no clock contrast responds, is not counted.",
    "A class call holds on the tested subspace only. Two clocks called indistinguishable have not been shown to agree on any direction that did not move.",
    "A new direction is detected only if its response on the probes leaves the span fitted in training, and only with at least rank + 2 probes. Otherwise predictions for clocks that feel it are wrong without a flag.",
    "A change in a reader's efficiency cannot be told from a change in its clock's rate without an independent calibration of the reader."]


def analyse(design, pub):
    a = design["levels"]; ids = pub["clocks"]; C = len(ids); tr = pub["training"]; S = len(tr); K = len(tr[0]); nu = S * (K - 1)
    logs = [[[math.log(w[c]) for c in ids] for w in st] for st in tr]                                           # [s][k][c]
    # A. rank, in the frame with the window coordinate removed
    H = LA.helmert(C); Z = [[[sum(h * v for h, v in zip(row, w)) for row in H] for w in st] for st in logs]; n1 = C - 1
    M = [[sum(Z[s][k][i] for k in range(K)) / K for i in range(n1)] for s in range(S)]
    V = [[sum((Z[s][k][i] - M[s][i]) * (Z[s][k][j] - M[s][j]) for s in range(S) for k in range(K)) / nu for j in range(n1)] for i in range(n1)]
    R, cond = LA.inv_sqrt_sym([[v / K for v in row] for row in V]); mbar = [sum(M[s][i] for s in range(S)) / S for i in range(n1)]
    Wm = [[sum(R[i][j] * (M[s][j] - mbar[j]) for j in range(n1)) for s in range(S)] for i in range(n1)]          # (C-1) x S, whitened
    lam, vec = LA.eigh([[sum(Wm[i][s] * Wm[j][s] for s in range(S)) for j in range(n1)] for i in range(n1)]); infl = nu / max(1.0, nu - n1 - 1)
    r = 0; trail = []
    while True:
        dof = (n1 - r) * (S - 1 - r)
        if dof <= 0: break
        resid = sum(max(0.0, x) for x in lam[r:]); lim = infl * dof * LA.f_quantile(1 - a["rank"], dof, nu - n1 + 1); trail.append([r, resid, lim])
        if resid <= lim: break
        r += 1
    U = []                                                                                                      # latent scores of the training states, orthonormal S-vectors
    for i in range(r):
        u = [sum(vec[i][j] * Wm[j][s] for j in range(n1)) / math.sqrt(lam[i]) for s in range(S)]; U.append(u)
    # B. pairs, directly on count ratios (the window cancels)
    npairs = C * (C - 1) // 2; plim = (S - 1) * LA.f_quantile(1 - a["pair"] / npairs, S - 1, nu); pairs = []
    for i in range(C):
        for j in range(i + 1, C):
            e = [[logs[s][k][i] - logs[s][k][j] for k in range(K)] for s in range(S)]; m = [sum(x) / K for x in e]; v = sum((e[s][k] - m[s]) ** 2 for s in range(S) for k in range(K)) / nu; mb = sum(m) / S
            T = sum((x - mb) ** 2 for x in m) / (v / K) if v > 0 else float("inf"); pairs.append(dict(a=ids[i], b=ids[j], statistic=T, call="distinct" if T > plim else "indistinguishable on the tested subspace"))
    # C. held-out states, in the gauge of the probes
    P = [ids.index(c) for c in pub["probes"]]; p = len(P); Q = [c for c in range(C) if c not in P]; Hp = LA.helmert(p); n2 = p - 1
    def probe_contrasts(w): return [sum(h * w[c] for h, c in zip(row, P)) for row in Hp]
    def rel(w, c): return w[c] - sum(w[q] for q in P) / p
    t = [[probe_contrasts(logs[s][k]) for k in range(K)] for s in range(S)]; tm = [[sum(t[s][k][i] for k in range(K)) / K for i in range(n2)] for s in range(S)]
    Tv = [[sum((t[s][k][i] - tm[s][i]) * (t[s][k][j] - tm[s][j]) for s in range(S) for k in range(K)) / nu for j in range(n2)] for i in range(n2)]
    mu_t = [sum(tm[s][i] for s in range(S)) / S for i in range(n2)]; Bt = [[sum((tm[s][i] - mu_t[i]) * U[q][s] for s in range(S)) for q in range(r)] for i in range(n2)]
    y = {c: [[rel(logs[s][k], c) for k in range(K)] for s in range(S)] for c in Q}; ym = {c: [sum(y[c][s]) / K for s in range(S)] for c in Q}
    vq = {c: sum((y[c][s][k] - ym[c][s]) ** 2 for s in range(S) for k in range(K)) / nu for c in Q}; mu = {c: sum(ym[c]) / S for c in Q}
    bq = {c: [sum((ym[c][s] - mu[c]) * U[q][s] for s in range(S)) for q in range(r)] for c in Q}
    Rt, cond_t = LA.inv_sqrt_sym([[v * (1 + 1.0 / S) / K for v in row] for row in Tv]) if n2 >= 1 else ([], 1.0)
    A = [[sum(Rt[i][j] * Bt[j][q] for j in range(n2)) for q in range(r)] for i in range(n2)]; AtA = [[sum(A[i][a_] * A[i][b_] for i in range(n2)) for b_ in range(r)] for a_ in range(r)]
    info = LA.eigh(AtA)[0] if r else []; usable = n2 >= r and (not r or min(info) > a["least_information"]); dof = n2 - r
    held = pub["held_out"]; Hn = len(held); flim = ((nu / max(1.0, nu - n2 - 1)) * dof * LA.f_quantile(1 - a["flag"] / Hn, dof, nu - n2 + 1) if a["flag"] > 0 else float("inf")) if dof >= 1 else None; out = []
    Cu = LA.solve(AtA, [[float(i == j) for j in range(r)] for i in range(r)]) if (r and usable) else []
    for st in held:
        lg = [{ids.index(k): math.log(v) for k, v in w.items()} for w in st]; Kh = len(lg)
        if not usable: out.append(dict(mode="refuse", reason="fewer probe contrasts than the rank, or the probes carry too little information on a fitted direction")); continue
        th = [sum(sum(h * w[c] for h, c in zip(row, P)) for w in lg) / Kh - mu_t[i] for i, row in enumerate(Hp)]; wt = [sum(Rt[i][j] * th[j] for j in range(n2)) for i in range(n2)]
        u = LA.solve(AtA, [sum(A[i][q] * wt[i] for i in range(n2)) for q in range(r)]) if r else []
        grow = 1.0 + sum(x * x for x in u) / (1 + 1.0 / S)                          # the fitted loadings are themselves uncertain: the residual's variance grows with the size of the excursion
        chi = sum((wt[i] - sum(A[i][q] * u[q] for q in range(r))) ** 2 for i in range(n2)) / grow
        if dof >= 1 and chi > flim: out.append(dict(mode="flagged", statistic=chi, limit=flim, dof=dof)); continue
        pred = {}
        for c in Q:
            val = mu[c] + sum(bq[c][q] * u[q] for q in range(r)); bu = grow * sum(bq[c][a_] * Cu[a_][b_] * bq[c][b_] for a_ in range(r) for b_ in range(r)) if r else 0.0
            var = vq[c] / Kh + vq[c] / (K * S) + bu + sum(x * x for x in u) * vq[c] / K; pred[ids[c]] = [val, math.sqrt(var)]
        out.append(dict(mode="predict" if dof >= 1 else "predict-unchecked", statistic=chi, limit=flim, dof=dof, predictions=pred))
    npred = max(1, Hn * len(Q))
    return dict(rank=r, rank_trail=trail, covariance_condition=cond, probe_information=info, pairs=pairs, pair_limit=plim, held_out=out, prediction_limit=LA.z_two_sided(a["prediction"] / npred),
                predicted_quantity="logarithm of a clock's count over the geometric mean of the probes' counts in the same window, averaged over the windows of the state", statements=STATEMENTS)


if __name__ == "__main__":
    json.dump(analyse(json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))), open(sys.argv[3], "w"), indent=1)
