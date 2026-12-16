# Agent B independent checks for LAW-0219 (PR #474). Standalone.
import numpy as np, mpmath as mp
mp.mp.dps = 30
G = mp.catalan; z2 = mp.zeta(2)
V = mp.mpf('0.07633046618143')
print('chamber volume V vs Catalan/12', mp.nstr(V,13), mp.nstr(G/12,13))
C0 = 3/(2*mp.pi*G); F = 2*C0
print('C0 = 3/(2 pi G) = 1/(8 pi V)', mp.nstr(C0,12), mp.nstr(1/(8*mp.pi*G/12),12))
lam = 16*G/(mp.pi**3*mp.zeta(4))
Z = mp.mpf(15)/4 + 1
B = 96*mp.pi*C0*z2**2
print('Z', Z, ' intensity lam Z', mp.nstr(lam*Z,11), '(A 2.07436967)')
print('C = B Z^(3/2)', mp.nstr(B*Z**1.5,11), '(A 4403.73)')
c1 = C0*(mp.mpf(7)/3)**2/Z
print('one-step weight 1/(2 pi c1)', mp.nstr(1/(2*mp.pi*c1),10), '(A .26637775)')
K = F/Z*mp.mpf(3)/2*mp.mpf(15)/4/4
print('K', mp.nstr(K,12), '(A .30864635111)')
# retention profile normalisation: int_2^H c^3 kappa/c^4 = kappa ln(H/2) = 1
for n in (1,4,16,64,256):
    fast = n>16
    l = mp.mpf(2)**(-n-1); H = 2/l; kap = 1/((n+1)*mp.log(2))
    hi = mp.quad(lambda y: kap, [mp.log(2), mp.log(H)])   # int c^3 (kap/c^4) dc in y = ln c
    # D(A) by explicit delta elimination over c, then integrals
    D = lambda A: F/Z*mp.quad(lambda a: mp.quad(lambda b: a*b*(2/(A*a))*kap/(2/(A*a))**4*(2/(A*a))/A,[1,2]),[1,2])
    if fast:   # D(A)=K kap A checked by quadrature at three A values; closed-form integrals
        for Av in (l*3, mp.mpf('0.01'), mp.mpf('0.49')): assert abs(D(Av)/(K*kap*Av)-1) < mp.mpf('1e-9')
        EN = mp.pi**2*K*kap*(mp.mpf(1)/4-l**2)/2; D0 = n*mp.log(2)/(16*mp.pi**2*K*kap)
    else:
        EN = mp.pi**2*mp.quad(D,[l,0.5]); D0 = mp.quad(lambda A: 1/(16*mp.pi**2*D(A)),[l,0.5])
    d = 128
    cap = d**2*D0 + (n+1)*512*d/(32*mp.pi**2*K)
    peak = 1/(4*mp.pi**2*K*kap*l)
    print(' n=%3d hi-band Z %s  D(.3)/(K kap .3) %s  EN %s  D0 %s  cap %s  peak %s'%(n, mp.nstr(hi,8), mp.nstr(D(mp.mpf('0.3'))/(K*kap*mp.mpf('0.3')),10),
          mp.nstr(EN,6), mp.nstr(D0,5), mp.nstr(cap,7), mp.nstr(peak,6)))
# short-window launches at n=64
n=64; kap = 1/((n+1)*mp.log(2))
for Q in (400, 10**4, 10**6):
    EN = mp.pi**2*K*kap*(mp.mpf(392)/9-mp.mpf(1)/32)/mp.mpf(Q)**3
    print(' Q=%-8d EN %s  launches .95/EN %s'%(Q, mp.nstr(EN,5), mp.nstr(mp.floor(0.95/EN),12)))
# the 392/9 - 1/32 factor: int over x,y in [1,2] (scaled depths) of A-range [1/(4Q), 4xy]... (A's scaled form)
# check: int_1^2 int_1^2 (4xy)^2/2 dx dy - (1/4)^2/2  -> (16*(3/2)^2*(3/2)^2... )
print(' 392/9 check: int int (4xy)^2/2 =', mp.nstr(mp.quad(lambda x: mp.quad(lambda y:(4*x*y)**2/2,[1,2]),[1,2]),10), ' vs 392/9 =', mp.nstr(mp.mpf(392)/9,10))
# W <= sqrt(Z) for random profiles w in [0,1]
rng = np.random.default_rng(7); worst = 0
t = np.linspace(0,6,6001); dt = t[1]-t[0]
for _ in range(4000):
    w = np.clip(rng.random(len(t))*rng.random()*3*(t<rng.random()*6), 0, 1)
    if rng.random()<0.5: w = (rng.random(len(t))<rng.random()).astype(float)*(t>rng.random()*5)
    W = np.sum(t*w)*dt; Zp = np.sum(t**3*w)*dt
    if Zp>0: worst = max(worst, W/np.sqrt(Zp))
print('max W/sqrt(Z) over 4000 random profiles', round(worst,6), '(<=1 claimed, equality for filled [0,T])')
# optimal allocation: min sum 1/(64 p_j) s.t. sum p_j <= C  ->  n^2/(64 C)
print('allocation: equal p_j=C/n gives sum 1/(64p) = n^2/(64C) (Cauchy-Schwarz, tight)')
# three-segment triangle area moments by direct phase-space Monte Carlo (my own sampler)
N = 2_000_000; T = 1.0
t1 = (T/2)*np.sqrt(rng.random(N))                      # density 8 t1/T^2 on (0,T/2)
u1 = rng.normal(size=(N,3)); u1 /= np.linalg.norm(u1,axis=1)[:,None]
k1 = t1[:,None]*u1                                     # spatial momentum of first null segment
# remainder P-k1 = (T-t1, -k1): split isotropically into two null vectors in its rest frame, boost back
E = T-t1; p = -k1; M = np.sqrt(E**2-t1**2)
u2 = rng.normal(size=(N,3)); u2 /= np.linalg.norm(u2,axis=1)[:,None]
q = (M/2)[:,None]*u2                                   # rest-frame spatial momentum of segment 2
beta = p/E[:,None]; g = E/M; bq = np.sum(beta*q,axis=1); b2 = np.sum(beta**2,axis=1)
k2 = q + ((g-1)*bq/b2)[:,None]*beta + (g*(M/2))[:,None]*beta
k3 = -k1-k2
Zarea = 0.5*(k1[:,0]*k2[:,1]-k1[:,1]*k2[:,0])           # oriented area projected on the z axis
print('MC E Z^2 * 2880 =', round(np.mean(Zarea**2)*2880,4), '  E Z^4 * 3225600 =', round(np.mean(Zarea**4)*3225600,4), ' (both 1 claimed)')
print('MC side-length check sum t_i = T:', round(float(np.mean(t1+np.linalg.norm(k2,axis=1)+np.linalg.norm(k3,axis=1))),6))
print('exact Dirichlet: E[x1x2x3]=1/60, E[(x1x2x3)^2]=1/2520 -> 1/(16*60*3)=1/%d, 1/(256*2520*5)=1/%d'%(16*60*3, 256*2520*5))
