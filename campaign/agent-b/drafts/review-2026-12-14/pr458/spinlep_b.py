"""Agent B, LAW-0211 review. (1) Spin-table check: numerically integrate the infinite-momentum kernels over x in (0,inf),
c in (-1,1): I1=Int 1/D, Ic=Int c/D, Iw=Int (A0*delta)/D with D=1+x^2-2xc, A0=(1+c)/2, delta=(1-x)^2/D, and form
f = Int F/D /(pi^2/2) for density A0, transverse 2-A0*delta, full spatial 2. Ratios = .99995048*f.
(2) LEP check: Born pair cross sections at 206.6 GeV for one Dirac (beta(1+2m^2/s)) and one complex scalar (beta^3/4)
in units of 4 pi alpha^2/(3s), against OPAL caps .024 and .028 pb."""
import mpmath as mp
mp.mp.dps=30
def I(g):
    # x in (0,1) and (1,inf) via x->1/x ; integrand singular at x=c=1 (integrable)
    inner=lambda c: mp.quad(lambda x: g(x,c),[0,1])+mp.quad(lambda y: g(1/y,c)/y**2,[0,1])
    return mp.quad(inner,[-1,0,1])
D=lambda x,c:1+x*x-2*x*c
A0=lambda c:(1+c)/2
I1=I(lambda x,c:1/D(x,c)); Ic=I(lambda x,c:c/D(x,c)); Iw=I(lambda x,c:A0(c)*(1-x)**2/D(x,c)**2)
print("Int 1/D =",mp.nstr(I1,12),"pi^2/2 =",mp.nstr(mp.pi**2/2,12)); print("Int c/D =",mp.nstr(Ic,12))
print("Int A0*delta/D =",mp.nstr(Iw,12)," pi^2/4-1 =",mp.nstr(mp.pi**2/4-1,12))
r0=mp.mpf('.99995048')
for name,num in [("density",(I1+Ic)/2),("transverse",2*I1-Iw),("full spatial",2*I1)]:
    f=num/(mp.pi**2/2); print(f"{name}: f={mp.nstr(f,10)}, ratio={mp.nstr(r0*f,9)}")
a=1/mp.mpf('137.036'); conv=mp.mpf('389379372.17'); E=mp.mpf('206.6'); s=E*E
s0=4*mp.pi*a**2/(3*s)*conv
for m in [mp.mpf('53.93618'),mp.mpf('88.34784')]:
    b=mp.sqrt(1-4*m*m/s); dirac=s0*b*(1+2*m*m/s); sc=s0*b**3/4
    print(f"m={m}: Dirac {mp.nstr(dirac,6)} pb ({mp.nstr(dirac/.024,4)}x cap), scalar {mp.nstr(sc,6)} pb ({mp.nstr(sc/.028,4)}x cap)")
