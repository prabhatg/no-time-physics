import sys, mpmath as mp
mp.mp.dps = 18
a = mp.pi/24; D = mp.sqrt(6)/4; c = mp.sqrt(6)/(2*mp.pi); U = mp.mpf('0.344043410837')
def x1(w):
    rw = mp.sqrt(mp.mpc(w))
    f = lambda t: t**2*mp.besselk(1, t*rw)*mp.exp(-a*t**4)*(3-4*a*t**4)
    return 2/mp.sqrt(6*mp.mpc(w))*mp.quad(f, [0, 0.5, 1, 1.5, 2, 3, 4, 6])
F = lambda x: D + x + c*mp.log(1+U*x)
mode = sys.argv[1]
if mode == 'band':
    r = mp.mpf(sys.argv[2])
    val = lambda k: (k*r**2*(F(x1(k)/r**2)-D)).real   # k = z/r^2
    ks = [0.05,0.1,0.25,0.5,1,2,4,8,16]; vs = [val(k) for k in ks]
    print("r", r, [(k, mp.nstr(v,5)) for k, v in zip(ks, vs)])
    lo = hi = None
    for k0, v0, k1, v1 in zip(ks, vs, ks[1:], vs[1:]):
        if v0 < 1 <= v1 and lo is None: lo = (k0, k1)
        if v0 >= 1 > v1: hi = (k0, k1)
    def bis(b, up):
        x0, x1_ = map(mp.mpf, b)
        for _ in range(18):
            m = (x0+x1_)/2
            if (val(m) >= 1) == up: x1_ = m
            else: x0 = m
        return (x0+x1_)/2
    if hi:
        kh = bis(hi, False)
        print(f"r={r}: positivity z(F-D)>=1 fails above z = {mp.nstr(kh*r**2,5)} (= {mp.nstr(kh,4)} r^2), |k| = {mp.nstr(mp.sqrt(kh)*r,4)}/l_k = {mp.nstr(mp.sqrt(kh)*r**2,4)}/l")
    if lo:
        kl = bis(lo, True)
        print(f"r={r}: and fails below z = {mp.nstr(kl*r**2,5)} (= {mp.nstr(kl,4)} r^2)")
    if not hi and not lo: print(f"r={r}: no crossing on grid")
else:
    r = 4; neg = []
    for s in mp.linspace(0.25, 64, 64):
        G = F(x1(mp.mpc(-s, mp.mpf('1e-20'))/r**2)/r**2)
        if -G.imag < 0: neg.append(float(s))
    print(f"timelike r=4: rho<0 on {len(neg)}/64 points" + (f", s from {neg[0]:.2f} to {neg[-1]:.2f} (l_k^-2)" if neg else ""))
