# Regular staggered lattice Schwinger model, Gauss law eliminated, open chain.
# Tests the Dempsey-Klebanov-Pufu-Sogaard mass shift m_lat = m - e^2 a/8 on fractional-charge tensions.
import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as sla, sys
def ground(N, a, m_lat, q, e=1.0):
    dim = 2**N
    states = np.arange(dim)
    bits = ((states[:, None] >> np.arange(N)) & 1)          # 1 = spin up
    sz = 2*bits - 1
    stag = (-1)**np.arange(N)
    Q = (sz + stag)/2
    L = q + np.cumsum(Q, axis=1)[:, :N-1]
    diag = (m_lat/2)*(sz*stag).sum(1) + (e*e*a/2)*(L**2).sum(1)
    rows, cols, vals = [], [], []
    for n in range(N-1):
        b0 = bits[:, n]; b1 = bits[:, n+1]
        sel = (b0 == 0) & (b1 == 1)                           # sigma+_n sigma-_{n+1}
        src = states[sel]; dst = src ^ (1 << n) ^ (1 << (n+1))
        rows += list(dst); cols += list(src); vals += [1/(2*a)]*len(src)
        rows += list(src); cols += list(dst); vals += [1/(2*a)]*len(src)
    H = sps.csr_matrix((vals, (rows, cols)), shape=(dim, dim)) + sps.diags(diag)
    return sla.eigsh(H, k=1, which='SA')[0][0]
a = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
m = 0.02; Sigma = np.exp(np.euler_gamma)/(2*np.pi**1.5)
for label, mlat in (("no shift", m), ("shift m - a/8", m - a/8), ("shift m + a/8", m + a/8)):
    out = []
    for q in (0.25, 0.5):
        dE = {}
        for N in (12, 14):
            dE[N] = ground(N, a, mlat, q) - ground(N, a, mlat, 0.0)
        out.append((dE[14] - dE[12])/(2*a))
    print(f"a={a} {label:>18}: tension q=1/4 {out[0]:.6f}, q=1/2 {out[1]:.6f}   (continuum targets {m*Sigma:.6f}, {2*m*Sigma:.6f})")
