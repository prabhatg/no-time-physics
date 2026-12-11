#!/usr/bin/env python3
"""Agent B · draft check (no count, not a study) for the two- and three-channel extension of T627.
Channels per unit diamond, each with gain g_j and calibrated exposure b_j (from the reference diamond, a = 1):
  n_V ~ Poisson(g_V b_V V/2)   volume-born,    V = integral of a^2 over the diamond   (exponent 2)
  n_L ~ Poisson(g_L b_L tau/2)  worldline-born, tau = integral of a along the centreline (exponent 1)
  n_0 ~ Poisson(g_0 b_0)        order-only crossings                                    (exponent 0)
Estimators: E1 = (n_V/b_V)/(n_L/b_L) -> a for constant a when g_V = g_L;  E2 = (n_L/b_L)/(n_0/b_0) -> tau/2 when g_L = g_0.
Checks, in expectation (noise-free): which nuisances cancel, which mimic a scale change, and the inhomogeneous case."""
import json, math
def gate(a_of, K=4000):
    h = 2.0 / K; tau = sum(a_of(-1 + (i + .5) * h, 0.0) for i in range(K)) * h; vol = 0.0
    for i in range(K):
        x = -1 + (i + .5) * h; half = 1 - abs(x); n = 40; ht = 2 * half / n
        vol += sum(a_of(-half + (j + .5) * ht, x) ** 2 for j in range(n)) * ht * h
    return tau, vol
def means(tau, vol, g=(1, 1, 1)): return dict(V=g[0] * vol / 2, L=g[1] * tau / 2, Z=g[2] * 1.0)
out = {}
for name, a_of, g in [("constant a = 1.25, common gain 0.8", lambda t, x: 1.25, (0.8, 0.8, 0.8)),
                      ("constant a = 1.25, volume gain alone 0.8", lambda t, x: 1.25, (0.8, 1, 1)),
                      ("constant a = 1.0, gains (1, r, r^2) with r = 1.25, ordered (Z, L, V)", lambda t, x: 1.0, (1.25 ** 2, 1.25, 1)),
                      ("constant a = 1.25, no nuisance", lambda t, x: 1.25, (1, 1, 1)),
                      ("inhomogeneous a = 1.1 (1 + 0.7 t), common gain 0.8", lambda t, x: 1.1 * (1 + 0.7 * t), (0.8, 0.8, 0.8))]:
    tau, vol = gate(a_of); m = means(tau, vol, g)
    e1 = m["V"] / m["L"]; e2 = m["L"] / m["Z"]; consistent = abs(e1 - e2) / e2
    out[name] = dict(true_tau_over_2=tau / 2, E1_volume_over_worldline=e1, E2_worldline_over_zero=e2, volume_alone_sqrt=math.sqrt(m["V"]), E1_E2_disagreement=consistent)
print(json.dumps(out, indent=1))
