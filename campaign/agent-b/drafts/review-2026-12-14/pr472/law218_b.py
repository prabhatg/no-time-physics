# Agent B independent checks for LAW-0218 (PR #472). Standalone; no imports from the study.
import numpy as np, mpmath as mp
from scipy import integrate
mp.mp.dps = 30
V = mp.mpf('0.07633046618143')          # [3,4,4] chamber volume (LAW-0217, checked in #471)
Z = mp.mpf(15)/4
C0 = 1/(8*mp.pi*V); F = 2*C0
print('C0 = 1/(8 pi V)            ', mp.nstr(C0,12), ' (A: .521269392989)')
print('F = 2C0 = 1/(4 pi V)       ', mp.nstr(F,12), mp.nstr(1/(4*mp.pi*V),12))
print('C2 = 1/(8V), 2C2/pi == F   ', mp.nstr(1/(8*V),12), mp.nstr(2/(8*V)/mp.pi - F,3))
# radial marginal of delta_+(X^2-m^2) d^4X : int d^3x delta(tau^2-|x|^2-m^2) = 2 pi sqrt(tau^2-m^2)
tau, m = mp.mpf(3), mp.sqrt(2)
num = mp.quad(lambda x: 4*mp.pi*x**2 * mp.npdf(tau**2-x**2-m**2, 0, mp.mpf('1e-4')), [0, mp.sqrt(tau**2-m**2)-0.01, mp.sqrt(tau**2-m**2), mp.sqrt(tau**2-m**2)+0.01, 4])
print('radial marginal numeric vs 2pi sqrt(tau^2-2)', mp.nstr(num,8), mp.nstr(2*mp.pi*mp.sqrt(tau**2-2),8))
# D2, D3 in the hard band by explicit delta elimination (my own route)
D2 = F/Z*mp.mpf(3)/2*mp.quad(lambda a: 4/a,[1,2])          # c=2/a, |d/dc|^-1 * ac = 4/a
D3 = 8*C0/Z*mp.quad(lambda a: a*(2/a)*(2/a)/3,[1,2])        # b=a, c=d=2/a, bcd/(ABC), A=B=1,C=3
print('D2 =', mp.nstr(D2,10), ' 6F ln2/Z =', mp.nstr(6*F*mp.log(2)/Z,10), '(A: 1.15621251)')
print('D3 =', mp.nstr(D3,10), ' 16F ln2/(3Z) =', mp.nstr(16*F*mp.log(2)/(3*Z),10), '(A: 1.02774446)')
# lambda closed form
lam = 16*mp.catalan/(mp.pi**3*mp.zeta(4))
print('lambda = 16G/(pi^3 zeta4) ', mp.nstr(lam,12), '(LAW-0217: .436709404069)')
# primitive count of (2,4) null points by common radius^2 <= R^2, via my own sieves + Mobius
R = 256; N = R*R
n = np.arange(N+1)
r2 = np.zeros(N+1, dtype=np.int64); r4 = np.zeros(N+1, dtype=np.int64)
for d in range(1, N+1):
    chi = 0 if d%2==0 else (1 if d%4==1 else -1)
    if chi: r2[d::d] += 4*chi
    if d%4: r4[d::d] += 8*d
r2[0]=1; r4[0]=1
A = np.cumsum(r2[1:]*r4[1:])           # A[x-1] = sum_{1<=n<=x} r2 r4  (nonzero null points)
mu = np.ones(R+1, dtype=np.int64); isp = np.ones(R+1,bool); isp[:2]=False
for p in range(2,R+1):
    if isp[p]:
        isp[2*p::p]=False; mu[p::p]*=-1; mu[p*p::p*p]=0
P = sum(int(mu[d])*int(A[N//(d*d)-1]) for d in range(1,R+1) if mu[d])
print('primitive null count R=256', P, '(A: 58142779840)  normalized', mp.nstr(mp.mpf(P)/(mp.pi**3*mp.mpf(N)**2),9), '(A: .43660259)')
# brute-force r2, r4 for small n
import itertools
bf2=[0]*65; bf4=[0]*65
for x in itertools.product(range(-8,9),repeat=2):
    s=x[0]**2+x[1]**2
    if s<=64: bf2[s]+=1
for x in itertools.product(range(-8,9),repeat=4):
    s=sum(t*t for t in x)
    if s<=64: bf4[s]+=1
print('Jacobi r2,r4 vs brute force n<=64:', all(bf2[k]==r2[k] and bf4[k]==r4[k] for k in range(1,65)))
# mixture constants, alpha=5/2
al = mp.mpf(5)/2; g=(al-1)/2
B = 1/(al+1)+mp.mpf(1)/9; H = 1/(al+4)+mp.mpf(1)/5
K = F*mp.mpf(3)/2*((2**(3+g)-1)/(3+g))**2/(4*Z*B*2**g)
print('K =', mp.nstr(K,10), '(A: 1.72305583)')
# D(A) by direct triple quadrature of the defining integral, not the closed form
def Dnum(Aval):
    f = lambda c,b,a: a*b*c * ( (np.sqrt(Aval*a*c/2))**float(al)/float(B) ) * (a*c/(4*np.sqrt(Aval*a*c/2))) \
        * (np.sqrt(Aval*a*c/2))**2 / (np.sqrt(Aval*a*c/2))**2     # p(r) h^2 r^-2 with h=r, times Jacobian ac/(4r*)
    v,_ = integrate.tplquad(f,1,2,1,2,1,2)
    return float(F/Z)*v
for Av in (0.05,0.2,0.5):
    print('  D(%.2f) quad %.9f  K A^g %.9f'%(Av, Dnum(Av), float(K*mp.mpf(Av)**g)))
print('E N_s coefficient pi^2 K/(1+g)', mp.nstr(mp.pi**2*K/(1+g),10), '(A: 9.71764537)')
print('sum of squared weights coeff 1/(16pi^2 K (1-g))', mp.nstr(1/(16*mp.pi**2*K*(1-g)),10), '(A: .0147007981)')
print('occupancy bound (2s)^(7/4)/(3.5B): 1/((al+1)B)=', mp.nstr(1/((al+1)*B),8), ' exponent (al+1)/2 =', (al+1)/2)
Elam = B/H; Elam2 = (2+mp.mpf(1)/13)/H
print('E lambda_r/lambda0', mp.nstr(Elam,10), ' * lambda0 =', mp.nstr(Elam*mp.mpf('1.63766026526'),10), '(A: 1.83657552)')
# E lambda^2 recomputed by quadrature of the ordinary law
f = lambda r: r**al if r<=1 else r**-10
h = lambda r: min(r,1)
El2q = mp.quad(lambda r: f(r)*r**4/(H*h(r))*(h(r)/r**4)**2,[0,1,mp.inf])
print('E lambda^2 quad vs closed', mp.nstr(El2q,10), mp.nstr(Elam2,10))
print('distant covariance Var/mean^2', mp.nstr(Elam2/Elam**2-1,10), '(A: 3.66698036)')
print('moment divergence q >= (al+4)/3 =', mp.nstr((al+4)/3,6), '= 13/6')
Cb = 96*mp.pi*C0*mp.zeta(2)**2*mp.mpf(3)/2/Z*(mp.mpf(7)/3)**2
print('packing constant C', mp.nstr(Cb,8), '< 927:', Cb<927)
# sharpness window: for q in [2,7/3), 3q-4 < alpha < 3 nonempty; finite-variance cost needs alpha<3
for q in (2, mp.mpf(13)/6, mp.mpf('2.3')):
    print('  q=%s  alpha window (%s, 3)'%(mp.nstr(q,4), mp.nstr(3*q-4,4)))
