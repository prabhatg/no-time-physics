# Agent B independent checks of LAW-0225 (#485) and dark-matter cross-sector numbers.
import mpmath as mp
mp.mp.dps = 25
print("== Interference bound S <= sin[g chi (1+B/E)/2] at chi = pi/3 ==")
chi = mp.pi/3
for g, b in [(1,0),(0.5,0),(0.5,0.5),(0.5,1)]:
    print("g=%.1f B/E=%.1f  S_max=%s" % (g, b, mp.nstr(mp.sin(g*chi*(1+b)/2), 6)))
print("== Vector kernel N_v(t) ==")
a = lambda y: (1-y**2)/4
gfun = lambda u: 3 - 4*mp.e**(-u/4) + mp.e**(-u)
hfun = lambda u: mp.e**(-u/4) - mp.e**(-u)
f = lambda tau: mp.quad(lambda y: (y**2-2)*gfun(tau*a(y)) + tau*hfun(tau*a(y))/2, [0,1])
fmin = min((f(mp.mpf(tau)), tau) for tau in [1,1.5,2,3,4,6,8,12,16,20,24,30,40,60,100,200,1000])
print("min f(tau) on sampled tau:", mp.nstr(fmin[0],8), "at tau =", fmin[1], "; f(1e4) =", mp.nstr(f(mp.mpf(10)**4),8))
def Nv(t):
    return mp.quad(lambda tau: mp.e**(-t*tau)*f(tau)/tau**2, [1, 4, 24, 200, mp.inf])
for t in [0, 0.001, 0.1, 1, 10]:
    v = Nv(mp.mpf(t)); print("t=%g  N_v=%s  N_v/(.037 e^-24t)=%s" % (t, mp.nstr(v,10), mp.nstr(v/(mp.mpf('0.037')*mp.e**(-24*t)),6)))
Bstar, pstar = 8*mp.log(2)/3, mp.mpf('0.44392331348')
print("B* =", mp.nstr(Bstar,10), " joint N target B*p* =", mp.nstr(Bstar*pstar,10), " with 1.01^2 slack:", mp.nstr(Bstar*pstar*mp.mpf('1.01')**2,10))
print("4 massless vectors N =", mp.nstr(4*Nv(0),10), "; 3 vectors N =", mp.nstr(3*Nv(0),10))
print("== Flux bias 6(1+k)/(6+k) ==")
for k in [0, 0.5, 1, 2]: print("k=%g finite %s short-width %s" % (k, mp.nstr(6*(1+k)/(6+k),8), 1+k))
print("== Duration and diameter at t=.8, F=(4-t)/(4-2t) ==")
t = mp.mpf('0.8'); F = (4-t)/(4-2*t)
print("F =", F, " naive duration overstates by", mp.nstr(F**0.25-1,6), " flat distance understates by", mp.nstr(1-F**0.25/mp.sqrt(2*F-1),6))
print("== Projection variance at zero curvature ==")
print("zeta1 = 2/105 + 2/2100 - 1/100 =", mp.mpf(2)/105 + mp.mpf(2)/2100 - mp.mpf(1)/100)
print("== Dark matter cross-sector numbers ==")
Och2, Obh2 = mp.mpf('0.1200'), mp.mpf('0.02237')
print("Planck 2018 Omega_c/Omega_b =", mp.nstr(Och2/Obh2,5), "; gravitating/visible =", mp.nstr(1+Och2/Obh2,5))
c, Mpc = mp.mpf(299792458), mp.mpf('3.0856775814913673e22')
H0 = mp.mpf('67.4')*1000/Mpc
a0 = mp.mpf('1.2e-10')
print("c H0 =", mp.nstr(c*H0,4), "m/s^2; c H0/(2 pi) =", mp.nstr(c*H0/(2*mp.pi),4), "; a0/(c H0/2pi) =", mp.nstr(a0/(c*H0/(2*mp.pi)),4))
OL = mp.mpf('0.685'); cL = c*H0*mp.sqrt(OL/3)
print("c sqrt(Lambda/3) =", mp.nstr(cL,4), "; /(2 pi) =", mp.nstr(cL/(2*mp.pi),4), "; a0 ratio =", mp.nstr(a0/(cL/(2*mp.pi)),4))
print("LAW-0224 profile records lower K_max: 1.186185 (one pulse) -> 1.119403 (every subinterval); excess removed:", mp.nstr((mp.mpf('1.186185')-mp.mpf(75)/67)/(mp.mpf('1.186185')-1),4))
print("== Which zero-mass contents meet both targets B* and p*? (continuous counts) ==")
Ns, Nd, Nv0 = mp.mpf('0.0444841849498'), mp.mpf('0.130117750764'), Nv(0)
for nv in [0, 0.5, 1, 1.5, 2]:
    # n_s + n_d = 3B* + 2 nv ; Ns n_s + Nd n_d = B* p* - Nv0 nv
    S = 3*Bstar + 2*nv; R = Bstar*pstar - Nv0*nv
    nd = (R - Ns*S)/(Nd - Ns); ns = S - nd
    print("n_v=%.1f  n_s=%s  n_d=%s  %s" % (nv, mp.nstr(ns,5), mp.nstr(nd,5), "allowed" if ns >= 0 and nd >= 0 else "needs negative count"))
