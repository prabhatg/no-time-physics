"""B check of LAW-0178 pulse-and-reversal energies, from my own derivation.
Unit square loop in the 0,1 plane on the cubic contact order, matched rule I=B.
Mode t = (1/4) sum_i s_i, s_i = sin^2(k_i/2); |j_k|^2 = 4 s_x + 4 s_y; cos w = 1-2t; Omega = sin w / 2.
Excess energy after pulse and reversal at delay n: Delta H_n = sum |j|^2 (1 - cos n w) (e=1).
Infinite-volume averages over k uniform: E[s^m] = C(2m,m)/4^m."""
import sympy as sp, numpy as np
sx,sy,sz=sp.symbols('sx sy sz')
def E(expr):
    p=sp.Poly(sp.expand(expr),sx,sy,sz);tot=0
    for (a,b,c),co in p.terms():
        tot+=co*sp.Mul(*[sp.binomial(2*m,m)/sp.Integer(4)**m for m in (a,b,c)])
    return sp.nsimplify(tot)
t=(sx+sy+sz)/4;j2=4*sx+4*sy
nrm=E(j2);m=[E(j2*t**k)/nrm for k in (1,2,3)]
print('sum |j|^2 =',nrm,'; t-moments weighted by |j|^2:',m,'(A: 7/16, 27/128, 447/4096)')
c=1-2*t
dH1=E(j2*(1-c));dH2=E(j2*(1-(2*c**2-1)));dH4=E(j2*(1-sp.chebyshevt(4,c)))
print('Delta H_1 =',dH1,' Delta H_2 =',dH2,' Delta H_4 =',dH4,'(A: 3.5, 7.25, 2.234375)')
w=1+t*(t-sp.Rational(27,56))
print('rival w: weighted mean',E(j2*w)/nrm,'; static w(0)=1; n=1 prediction 8<t w> =',8*E(j2*t*w)/nrm,'(A: 12757/3584 =',sp.Rational(12757,3584),')')
print('gap =',8*E(j2*t*w)/nrm-sp.Rational(7,2),'= 8(m3 - m2^2/m1) =',8*(m[2]-m[1]**2/m[0]),'>=0 by Cauchy-Schwarz')
# Floquet generator of one return: energy per quantum = w (phase per return) instead of 2*Omega = sin w
rng=np.random.default_rng(1783);K=rng.uniform(-np.pi,np.pi,(20_000_000,3))
s=np.sin(K/2)**2;tt=s.sum(1)/4;jj=4*s[:,0]+4*s[:,1];ww=np.arccos(1-2*tt)
occ=jj*(1-np.cos(ww))/(np.sin(ww)/2+1e-300)   # 2 mu (1-cos n w), n=1
E2H=np.mean(occ*np.sin(ww));EF=np.mean(occ*ww)
se=np.std(occ*ww)/np.sqrt(len(ww))
print(f'n=1: 2H energy {E2H:.5f} (exact 7); Floquet generator energy {EF:.5f} +- {se:.5f} (A principal log: 11.12302)')
print('ratio Floquet/2H =',EF/E2H)
