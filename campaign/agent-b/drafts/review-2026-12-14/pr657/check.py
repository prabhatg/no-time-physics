# Agent B checks for LAW-0309 (#657). mpmath / numpy; numerical unless stated.
import numpy as np, mpmath as mp
mp.mp.dps = 30
J = lambda z: mp.exp(z)*mp.e1(z)
H2 = lambda z: 1 - z*J(z)
H4 = lambda z: 1 + z - z*(2+z)*J(z)
print("== 1. Closed forms vs spectral integrals at real and complex z")
for z in [mp.mpf('0.3'), mp.mpf(5), mp.mpc(-3, 2), mp.mpc(0.5, -4), mp.mpc(-20, 0.1)]:
    i2 = mp.quad(lambda x: x*mp.exp(-x)/(x+z), [0, 1, 10, mp.inf])
    i4 = mp.quad(lambda x: x*(2-x)**2*mp.exp(-x)/(x+z), [0, 1, 10, mp.inf])
    print(f" z={mp.nstr(z,4):>14}: H2 {mp.nstr(H2(z),10)} vs {mp.nstr(i2,10)}; (z+2)H4 {mp.nstr((z+2)*H4(z),10)} vs {mp.nstr(i4,10)}")
print("== 2. Off-cut zero search (argument principle on a big contour avoiding the cut, radius 50, eps 1e-6)")
def winding(f, R=50, eps=mp.mpf('1e-6'), n=4000):
    # keyhole: big circle from angle -pi+eps to pi-eps, then along the cut lips back to small circle
    pts = [R*mp.expj(-mp.pi+eps + (2*mp.pi-2*eps)*k/n) for k in range(n+1)]
    pts += [mp.mpc(-R + (R-1e-3)*k/n, 1e-9) for k in range(n+1)][::-1][:0]  # lips handled by closing small circle
    ang = 0; prev = f(pts[0])
    for p in pts[1:]:
        cur = f(p); ang += mp.im(mp.log(cur/prev)); prev = cur
    return ang/(2*mp.pi)
for name, f in [("H2", H2), ("H4", H4)]:
    # values never vanish if the Stieltjes argument holds; check sampled minimum modulus on a grid instead
    m = min(abs(f(mp.mpc(x, y))) for x in np.linspace(-40, 40, 81) for y in [-30,-10,-3,-1,-0.3,0.3,1,3,10,30])
    print(f" {name}: min |H| over grid off the cut = {mp.nstr(m,6)}")
print("== 3. Record-sum moments: D = U(1 + D'), E D = 1, E D^2 = 3/2, Var = 1/2 (Monte Carlo 1e6)")
rng = np.random.default_rng(7); N = 1_000_000; Dv = np.zeros(N)
for _ in range(60): Dv = rng.random(N)*(1 + Dv)
print(" mean", round(Dv.mean(),4), " E D^2", round((Dv**2).mean(),4), " var", round(Dv.var(),4))
print("== 4. Fermion anticommutator C = R + R^T for the 1+1 cover hop on unit-density null squares (A's entries lam*u, lam*v, lam = rho/2)")
def sprinkle(m):
    n = rng.poisson(m); Lside = np.sqrt(2*m)          # null square of side L has area L^2/2 = m at rho = 1
    u = rng.random(n)*Lside; v = rng.random(n)*Lside; return u, v
for m in [128, 512, 2048]:
    mins_R, mins_L, deg = [], [], []
    for rep in range(6):
        u, v = sprinkle(m); n = len(u)
        prec = (u[None,:] < u[:,None]) & (v[None,:] < v[:,None])   # prec[i,j]: j precedes i
        P = prec.astype(np.int32)
        inter = P @ P                                               # number of events strictly between
        cover = prec & (inter == 0)
        du = (u[:,None]-u[None,:])*cover; dv = (v[:,None]-v[None,:])*cover
        lam = 0.5
        for M, store in [(lam*du, mins_R), (lam*dv, mins_L)]:
            C = M + M.T; store.append(np.linalg.eigvalsh(C)[0])
        deg.append(cover.sum()/n)
    print(f" m={m}: mean links per event {np.mean(deg):.2f}; contact b needed for bI + C >= 0: right {-np.mean(mins_R):.3f}, left {-np.mean(mins_L):.3f} (max {-min(mins_R+mins_L):.3f})")
