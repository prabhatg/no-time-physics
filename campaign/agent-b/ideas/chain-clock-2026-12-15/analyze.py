"""Fit clock-noise and wander exponents from chain4d runs, with bootstrap errors."""
import glob, math, re, sys
import numpy as np
rng = np.random.default_rng(7)
data = {}
for f in glob.glob(sys.argv[1] + "/d*_N*_s*.txt"):
    d, N = map(int, re.findall(r"d(\d+)_N(\d+)", f)[0])
    a = np.loadtxt(f, ndmin=2)
    if len(a):
        data.setdefault((d, N), []).append(a)
for d in (2, 3, 4):
    keys = sorted(k for k in data if k[0] == d)
    if not keys:
        continue
    print(f"== d = {d} ==")
    Ts, sds, ws, sde, wse = [], [], [], [], []
    for k in keys:
        a = np.vstack(data[k]); L, w, T = a[:, 0], a[:, 1], a[0, 2]
        bs = [L[rng.integers(0, len(L), len(L))].std(ddof=1) for _ in range(400)]
        bw = [np.sqrt((w[rng.integers(0, len(w), len(w))] ** 2).mean()) for _ in range(400)]
        Ts.append(T); sds.append(L.std(ddof=1)); ws.append(np.sqrt((w**2).mean())); sde.append(np.std(bs)); wse.append(np.std(bw))
        extra = f"  sd/N^(1/6)={L.std(ddof=1)/k[1]**(1/6):.3f} (Tracy-Widom 0.902)" if d == 2 else ""
        print(f"  N={k[1]:6d} T={T:7.2f} n={len(L):5d} <L>/T={L.mean()/T:.4f} sd(L)={sds[-1]:.4f}±{sde[-1]:.4f} rms wander={ws[-1]:.3f}±{wse[-1]:.3f}{extra}")
    lT = np.log(Ts)
    for name, y, e in [("clock-noise chi", sds, sde), ("wander zeta", ws, wse)]:
        ly = np.log(y); w8 = (np.array(y) / np.array(e)) ** 2
        p, cov = np.polyfit(lT, ly, 1, w=np.sqrt(w8), cov="unscaled")
        last = math.log(y[-1] / y[-2]) / math.log(Ts[-1] / Ts[-2])
        lerr = math.hypot(e[-1] / y[-1], e[-2] / y[-2]) / math.log(Ts[-1] / Ts[-2])
        print(f"  {name}: weighted fit {p[0]:.3f} ± {math.sqrt(cov[0,0]):.3f}; last pair {last:.3f} ± {lerr:.3f}")
