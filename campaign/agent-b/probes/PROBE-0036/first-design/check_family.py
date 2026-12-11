#!/usr/bin/env python3
"""Agent B · draft check (no count, not a study): numerical integration over the flat causal diamond |t| + |x| <= 1 of the
within-diamond deformation a^2 = k^2 [1 + eps (1 - 6 x^2)].  Checks (i) the mean event count is unchanged for every eps,
(ii) the central (|x| < 1/2) share of events equals Agent A's registered 3/4 + 7 eps / 16, (iii) the centreline proper
interval grows by sqrt(1 + eps), and (iv) an efficiency rival (central events detected with efficiency eta) reproduces any
central share with eps = 0."""
import json, math
N = 20000; out = {}
def integ(f):   # integral over the diamond of f(x) dt dx; the t-extent at x is 2 (1 - |x|)
    h = 2.0 / N; return sum(2 * (1 - abs(-1 + (i + 0.5) * h)) * f(-1 + (i + 0.5) * h) for i in range(N)) * h
for eps in (0.0, 0.1, 0.3, -0.1):
    w = lambda x: 1 + eps * (1 - 6 * x * x)
    tot = integ(w); cen = integ(lambda x: w(x) if abs(x) < 0.5 else 0.0)
    out[str(eps)] = dict(total_over_flat=tot / 2.0, central_share=cen / tot, registered_3_4_plus_7eps_16=0.75 + 7 * eps / 16, centreline_interval_factor=math.sqrt(1 + eps))
# efficiency rival: share s = 3 eta / (3 eta + 1) for flat geometry; eta that mimics eps = 0.3
s = 0.75 + 7 * 0.3 / 16; out["efficiency_rival_eta_mimicking_eps_0.3"] = s / (3 * (1 - s))
print(json.dumps(out, indent=1))
