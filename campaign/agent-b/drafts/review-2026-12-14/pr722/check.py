import mpmath as mp, sympy as sp
mp.mp.dps=30
print("== 1. Fluctuation obstruction: relative SD >= 0.07 l^2 L^3/k^5 (A's lower constant)")
l=mp.mpf('5.387516667e-36')  # l_P/3
for L in [1e-18,1e-15,1e-12,1e-6,1]:
    k=(0.07*l**2*mp.mpf(L)**3/0.05)**(mp.mpf(1)/5)
    print(" L=%-6g m: necessary k for 5%% = %s m" % (L, mp.nstr(k,4)))
print(" LHC-type bound k <= ~1e-19 to 5e-19 m; necessary k exceeds it once L >~ %s m" %
      mp.nstr((0.05*mp.mpf('5e-19')**5/(0.07*l**2))**(mp.mpf(1)/3),3))
print(" exponent check: rho=l^-4, eps=(l/k)^4, |Z|~L^2k^2 -> SD F ~ l^2 L/k^3, Bf=k^-2 F -> L^2 SD ~ l^2 L^3/k^5")

print("== 2. Unique linear readout: density (1-lam t) q'(t/2), q'(a)=a^2(3-a)e^-a")
t,lam=sp.symbols('t lam',positive=True)
dens=(1-lam*t)*(3-t/2)
print(" lam=1/6:", sp.factor(dens.subs(lam,sp.Rational(1,6))), "(double zero at t=6, never negative)")
for lv in [sp.Rational(1,5),sp.Rational(1,7)]:
    roots=sorted([3*2,1/lv]); print(" lam=%s: sign change between t=%s and t=%s"%(lv,roots[0],roots[1]))
# numeric: Stieltjes check of R_{1/6} at complex points via H
def H(z): return mp.quad(lambda a:(a**2*(3-a)*mp.e**(-a))/(z+a),[0,3,mp.inf])
for M in [0,1]:
    A=1+M
    for s in [mp.mpc(-2,1),mp.mpc(-10,0.5),mp.mpc(5,3)]:
        z=s/2; R=1/(A-H(z))-1/A; R16=(1+s/6)*R
        print(" M=%d s=%s Im R_{1/6} sign %s (Stieltjes needs opposite sign to Im s)"%(M,mp.nstr(s,3),'+' if mp.im(R16)>0 else '-'))
print(" large s: z^2 H(z) at z=2000 =", mp.nstr(H(mp.mpf(2000))*2000**2,6),"(-> 6 since int q = 6, so H ~ 6/z^2 = 24/s^2)")

print("== 3. Rough averaging estimate (B's, heuristic): detector of extent a decorrelates near-cone shells of width k^2/L")
for a in [1e-19,1e-10,1]:
    k=(l**2/(0.05*mp.mpf(a)**0.5))**(mp.mpf(1)/4.5) if False else None
    # relative SD ~ l^2 L^3/k^5 * sqrt(k^2/(a L)) = l^2 L^(5/2)/(k^4 sqrt(a)); L=1
    k=(l**2/(0.05*mp.sqrt(a)))**(mp.mpf(1)/4)
    print(" a=%-6g m, L=1 m: necessary k ~ %s m"%(a,mp.nstr(k,3)))
print(" still above ~5e-19 m in every case; heuristic only, needs A's derivation")
