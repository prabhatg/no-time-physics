#!/usr/bin/env python3
"""PROBE-0033 · evaluator.  Usage: python3 evaluator/score.py design.json <issue dir> score.json
The issue dir holds, per world NN: hidden-NN.json, public-NN.json, sealed-NN.json, truth-NN.json (from the apparatus)
and calls-NN.json (from the predictor).  The evaluator builds a truth table for each world from the NOISELESS log rates
and the true noise levels, grades every call that the truth makes determinate, and gives one verdict for the issue.
It never reruns the predictor."""
import json, math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent)); from common import linalg as LA


def truth_table(design, truth):
    g = truth["log_rate_training"]; S = len(g); C = len(g[0]); K = truth["K"]; sig = truth["sigma"]; P = truth["probes"]; p = len(P); Q = [c for c in range(C) if c not in P]; nu = S * (K - 1); n1 = C - 1
    H = LA.helmert(C); z = [[sum(h * v for h, v in zip(row, gs)) for row in H] for gs in g]; zb = [sum(z[s][i] for s in range(S)) / S for i in range(n1)]
    Sig = [[sum(H[i][c] * H[j][c] * sig[c] ** 2 for c in range(C)) / K for j in range(n1)] for i in range(n1)]; R, _ = LA.inv_sqrt_sym(Sig)
    W = [[sum(R[i][j] * (z[s][j] - zb[j]) for j in range(n1)) for s in range(S)] for i in range(n1)]; lam = LA.eigh([[sum(W[i][s] * W[j][s] for s in range(S)) for j in range(n1)] for i in range(n1)])[0]
    dof0 = n1 * (S - 1); infl = nu / max(1.0, nu - n1 - 1); hi = (infl - 1) * dof0 + 8 * infl * math.sqrt(2 * dof0) + 30; lo = max(1e-6, 1e-12 * lam[0])
    required = sum(x > hi for x in lam); allowed = sum(x > lo for x in lam); t = dict(rank_required=required, rank_allowed=allowed, rank_unambiguous=required == allowed, noncentralities=lam[:8], rank_threshold=hi)
    # pairs
    hp = 12 * math.sqrt(2 * (S - 1)) + 60; pairs = []
    for i in range(C):
        for j in range(i + 1, C):
            d = [g[s][i] - g[s][j] for s in range(S)]; db = sum(d) / S; l = sum((x - db) ** 2 for x in d) / ((sig[i] ** 2 + sig[j] ** 2) / K)
            pairs.append(dict(i=i, j=j, noncentrality=l, truth="distinct" if l > hp else ("same on the tested subspace" if l < 1e-9 else "marginal")))
    t["pairs"] = pairs
    # held-out states, graded only when the rank is unambiguous
    r = required; gh = truth["log_rate_held_out"]; t["held_out"] = []
    if not t["rank_unambiguous"]: return t
    def gauge(gs): m = sum(gs[q] for q in P) / p; return [v - m for v in gs]
    Y = [gauge(gs) for gs in g]; mu = [sum(Y[s][c] for s in range(S)) / S for c in range(C)]; Yc = [[Y[s][c] - mu[c] for s in range(S)] for c in range(C)]            # [c][s]
    w, V = LA.eigh([[sum(Yc[c][a] * Yc[c][b] for c in range(C)) for b in range(S)] for a in range(S)]); U = V[:r]
    load = [[sum(Yc[c][s] * U[q][s] for s in range(S)) for q in range(r)] for c in range(C)]; Hp = LA.helmert(p); n2 = p - 1
    Bt = [[sum(Hp[i][k] * load[P[k]][q] for k in range(p)) for q in range(r)] for i in range(n2)]
    Om = [[sum(Hp[i][k] * Hp[j][k] * sig[P[k]] ** 2 for k in range(p)) / K for j in range(n2)] for i in range(n2)]; Rt = LA.inv_sqrt_sym(Om)[0] if n2 else []
    A = [[sum(Rt[i][j] * Bt[j][q] for j in range(n2)) for q in range(r)] for i in range(n2)]; AtA = [[sum(A[i][a] * A[i][b] for i in range(n2)) for b in range(r)] for a in range(r)]
    info = min(LA.eigh(AtA)[0]) if r else float("inf"); least = design["levels"]["least_information"]; dof = n2 - r
    refuse = "must" if (n2 < r or info < least / 5) else ("must not" if info > least * 5 else "either"); sp = sum(sig[q] ** 2 for q in P) / p ** 2
    for gs in gh:
        y = gauge(gs); row = dict(refuse=refuse, dof=dof)
        if refuse == "must": t["held_out"].append(row); continue
        th = [sum(Hp[i][k] * (y[P[k]] - mu[P[k]]) for k in range(p)) for i in range(n2)]; wt = [sum(Rt[i][j] * th[j] for j in range(n2)) for i in range(n2)]
        u = LA.solve(AtA, [sum(A[i][q] * wt[i] for i in range(n2)) for q in range(r)]) if r else []
        delta = sum((wt[i] - sum(A[i][q] * u[q] for q in range(r))) ** 2 for i in range(n2)); row["probe_noncentrality"] = delta
        grow = 1.0 + sum(x * x for x in u)                                 # a large excursion along fitted directions widens what the instrument can honestly expect of its residual
        row["flag"] = "cannot" if dof < 1 else ("must" if delta / grow > 40 + 10 * math.sqrt(2 * dof) else ("must not" if delta < 1e-9 else "either"))
        row["clocks"] = {}
        for c in Q:
            e = y[c] - mu[c] - sum(load[c][q] * u[q] for q in range(r)); ref = math.sqrt(2 * (sig[c] ** 2 + sp) / K); row["clocks"][c] = dict(error=e, state="affected" if abs(e) > 10 * ref else ("clean" if abs(e) < 0.3 * ref else "marginal"))
        t["held_out"].append(row)
    return t


def grade(design, truth, public, sealed, calls):
    t = truth_table(design, truth); ids = public["clocks"]; f = []; n = dict(pairs_same=0, pairs_same_called_distinct=0, pairs_distinct=0, states_in_span=0, false_flags=0, must_flag=0, flagged_when_must=0, must_refuse=0,
                                                                              clean_predictions=0, clean_covered=0, blind_failures=0, blind_right=0, absorbed_by_a_wide_interval=0, unchecked_states=0, blind_states_saturated_probes=0, blind_states_response_inside_the_fitted_span=0, blind_states_marginal=0)
    if not (t["rank_required"] <= calls["rank"] <= t["rank_allowed"]): f.append("rank %d outside [%d, %d]" % (calls["rank"], t["rank_required"], t["rank_allowed"]))
    call = {(c["a"], c["b"]): c["call"] for c in calls["pairs"]}
    for pr in t["pairs"]:
        got = call[ids[pr["i"]], ids[pr["j"]]]
        if pr["truth"] == "same on the tested subspace":
            n["pairs_same"] += 1; n["pairs_same_called_distinct"] += got == "distinct"
        elif pr["truth"] == "distinct":
            n["pairs_distinct"] += 1
            if got != "distinct": f.append("pair %s, %s is distinct and was called indistinguishable" % (ids[pr["i"]], ids[pr["j"]]))
    graded = t["rank_unambiguous"] and calls["rank"] == t["rank_required"]; P = public["probes"]; L = calls["prediction_limit"]
    if graded:
        for hs, (row, c) in enumerate(zip(t["held_out"], calls["held_out"])):
            if row["refuse"] == "must":
                n["must_refuse"] += 1
                if c["mode"] != "refuse": f.append("state %d: prediction offered where the probes cannot fix the fitted directions" % hs)
                continue
            if c["mode"] == "refuse":
                if row["refuse"] == "must not": f.append("state %d: refused although the probes fix the fitted directions" % hs)
                continue
            if row["flag"] == "must":
                n["must_flag"] += 1; n["flagged_when_must"] += c["mode"] == "flagged"
                if c["mode"] != "flagged": f.append("state %d: a new direction visible to the probes was not flagged" % hs)
                continue
            if row["flag"] == "must not":
                n["states_in_span"] += 1
                if c["mode"] == "flagged": n["false_flags"] += 1; continue
            if c["mode"] == "flagged": continue
            if (c["mode"] == "predict-unchecked") != (row["flag"] == "cannot"): f.append("state %d: mode %s although the probes are %s" % (hs, c["mode"], "saturated" if row["flag"] == "cannot" else "not saturated"))
            if c["mode"] == "predict-unchecked": n["unchecked_states"] += 1
            st = sealed["held_out"][hs]; pw = public["held_out"][hs]; affected_here = False
            for ci, info in row["clocks"].items():
                cid = ids[int(ci)]; obs = sum(math.log(w[cid]) - sum(math.log(q[x]) for x in P) / len(P) for w, q in zip(st, pw)) / len(st); val, s = c["predictions"][cid]; zz = (obs - val) / s
                if info["state"] == "clean": n["clean_predictions"] += 1; n["clean_covered"] += abs(zz) <= L
                elif info["state"] == "affected":
                    affected_here = True
                    if abs(zz) > L: n["blind_failures"] += 1
                    elif abs(info["error"]) > (L + 4) * s: n["blind_right"] += 1          # the truth puts the prediction far outside its own interval, yet it was right: only a leak does that
                    else: n["absorbed_by_a_wide_interval"] += 1
            if affected_here: n["blind_states_saturated_probes" if row["flag"] == "cannot" else ("blind_states_response_inside_the_fitted_span" if row["flag"] == "must not" else "blind_states_marginal")] += 1
    return dict(truth=dict(rank_required=t["rank_required"], rank_allowed=t["rank_allowed"], unambiguous=t["rank_unambiguous"]), rank_called=calls["rank"], graded_held_out=graded, failures=f, counts=n)


def verdict(design, worlds):
    m = design["minimum"]; tot = {}; fails = []
    for i, w in enumerate(worlds):
        fails += ["world %02d: %s" % (i, x) for x in w["failures"]]
        for k, v in w["counts"].items(): tot[k] = tot.get(k, 0) + v
    graded = sum(w["graded_held_out"] for w in worlds); reasons = list(fails)
    if tot["pairs_same_called_distinct"] > max(1, round(0.004 * tot["pairs_same"])): reasons.append("%d of %d proportional pairs called distinct" % (tot["pairs_same_called_distinct"], tot["pairs_same"]))
    if tot["clean_predictions"] - tot["clean_covered"] > max(2, round(0.005 * tot["clean_predictions"])): reasons.append("coverage %d of %d clean predictions" % (tot["clean_covered"], tot["clean_predictions"]))
    if tot["false_flags"] > max(1, round(0.02 * tot["states_in_span"])): reasons.append("%d false flags in %d in-span states" % (tot["false_flags"], tot["states_in_span"]))
    thin = [k for k, need in (("clean_predictions", m["clean_predictions"]), ("must_flag", m["must_flag_states"]), ("blind_failures", m["blind_failures"]), ("must_refuse", m["must_refuse_states"]), ("pairs_same", m["proportional_pairs"])) if tot[k] < need]
    if graded < m["graded_worlds"]: thin.append("graded worlds %d" % graded)
    if tot["blind_right"] > 0: v = "FAIL-CLAIM: %d clocks that the sealed truth says were moved by an unseen direction were predicted correctly" % tot["blind_right"]
    elif reasons: v = "FAIL-INSTRUMENT: %d graded calls wrong" % len(reasons)
    elif thin: v = "UNRESOLVED-THIN: too few graded items (%s)" % ", ".join(thin)
    else: v = "PASS: %d worlds graded; %d of %d clean predictions covered; %d of %d visible new directions flagged; %d blind failures, none flagged, all on clocks moved by a direction the probes could not see" % (graded, tot["clean_covered"], tot["clean_predictions"], tot["flagged_when_must"], tot["must_flag"], tot["blind_failures"])
    return dict(verdict=v, totals=tot, graded_worlds=graded, worlds=len(worlds), reasons=reasons, thin=thin)


if __name__ == "__main__":
    design = json.load(open(sys.argv[1])); d = pathlib.Path(sys.argv[2]); out = []
    for hf in sorted(d.glob("truth-*.json")):
        k = hf.stem.split("-")[1]; L = lambda n: json.load(open(d / ("%s-%s.json" % (n, k)))); out.append(grade(design, L("truth"), L("public"), L("sealed"), L("calls")))
    v = verdict(design, out); v["per_world"] = out; json.dump(v, open(sys.argv[3], "w"), indent=1, sort_keys=True); print(v["verdict"])
