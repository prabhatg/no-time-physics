"""Agent B checks for LAW-0392 (#829). Independent code; numpy, mpmath."""
import numpy as np, mpmath as mp
# 1. boundary inertia: same tree, springs and source, different band weight
def G(z,d,g2=4/3,N=600,a=0.5):
    Q=np.zeros((N-1,N))
    for j in range(N-1): Q[j,j+1]=1; Q[j,j]=-a
    K=np.eye(N); K[0,0]=d[0]; K[1,1]=d[1]
    e=np.zeros(N); e[0]=1
    return g2*np.linalg.solve(Q.T@Q+z*K,e)[0]
for d,lab in (((1,1),'uniform'),((15/16,5/4),'(15/16, 5/4)')):
    D=d[0]+d[1]/4+sum(0.25**j for j in range(2,200))
    print('1 %s: D = %.6f, residue g2/D = %.6f, band weight D/d0-1 = %.6f, G(2) = %.8f, small-z z*G = %.6f'%(lab,D,(4/3)/D,D/d[0]-1,G(2,d),1e-6*G(1e-6,d)))
print('1 19/45 = %.6f'%(19/45))
# 2. ripple response R(pi) = E[sinc(pi v)] with E[v^2] = 1/3 (p = rho/9), v in [0,1]
f=lambda u: mp.sin(mp.pi*mp.sqrt(u))/(mp.pi*mp.sqrt(u)) if u>0 else mp.mpf(1)
convex=all(mp.diff(f,u,2)>0 for u in [mp.mpf(k)/100 for k in range(1,101)])
print('2 f(u) = sinc(pi sqrt u) convex on (0,1]: %s'%convex)
print('2 Jensen lower f(1/3) = %s; chord upper (2/3)f(0)+(1/3)f(1) = %s'%(mp.nstr(f(mp.mpf(1)/3),10),mp.nstr(mp.mpf(2)/3+f(1)/3,10)))
# 3. Leo T with the erg unit
erg=624.151
for C in (7e-30,14.6e-30):
    print('3 cooling %.3g erg/cm^3/s: f k_H <= %.3e GeV^3 (was %.3e with GeV)'%(C,C*erg*0.938*6.582e-25/(3*0.07),C*0.938*6.582e-25/(3*0.07)))
