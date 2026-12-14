"""Agent B independent check of the LAW-0141 finite-string gap with the disk.
F(r)=2+4 int_0^inf x e^-x theta4(0|ix/(2r))^4 dx, evaluated with mpmath theta functions
(modular transform theta4(0|i tau)=tau^-1/2 theta2(0|i/tau) for small tau).
Gap = DD probe response minus the largest eigenvalue of the full (N+1)x(N+1) ND matrix
8v*(star Laplacian) + D on the probe, D = 4 pi r^2/g_s. Root by bisection on the full matrix.
Also: two-loop size near the root, using g^2 = 2 pi g_s and delta = -32(1+2ln2)(N+1) g^2/(3 pi^2).
"""
import mpmath as mp
mp.mp.dps=30
def th4_4(tau):
    if tau>0.5: return mp.jtheta(4,0,mp.exp(-mp.pi*tau))**4
    return (mp.jtheta(2,0,mp.exp(-mp.pi/tau))**4)/tau**2
def F(r):
    f=lambda x: x*mp.exp(-x)*th4_4(x/(2*r))
    return 2+4*mp.quad(f,[0,2*r,10*r+1,mp.inf])
def gap(N,r,gs,v=1,shift=0):
    D=4*mp.pi*r**2/gs
    M=mp.zeros(N+1,N+1)
    for j in range(1,N+1):
        M[0,0]+=8*v;M[j,j]+=8*v;M[0,j]-=8*v;M[j,0]-=8*v
    M[0,0]+=D
    E,_=mp.eigsy(M); lam=max(E[i] for i in range(N+1))
    return D+8*N*v+F(r)+shift-lam
def root(N,gs,shift=0,lo=0.005,hi=1.5):
    a,b=mp.mpf(lo),mp.mpf(hi)
    fa=gap(N,a,gs,shift=shift)
    for _ in range(60):
        m=(a+b)/2;fm=gap(N,m,gs,shift=shift)
        if (fm>0)==(fa>0):a,fa=m,fm
        else:b=m
    return (a+b)/2
print('F(0.01), F(1), F(10):',[mp.nstr(F(r),10) for r in (0.01,1,10)])
print('(6-F(r))/r^2 for r=.02,.01,.005:',[mp.nstr((6-F(r))/r**2,8) for r in (0.02,0.01,0.005)])
print('gap N=1 gs=.01 at r=.01,1,10 (Agent A table -1.938142, +3.975841, +2.001575):',
      [mp.nstr(gap(1,r,0.01),8) for r in (0.01,1,10)])
for N in (1,2,4,16):
    for gs in (0.01,0.001):
        r0=root(N,gs)
        print('N=%d gs=%g root r*=%s  scaling sqrt(gs(3+4N)/(6pi))=%s'%(N,gs,mp.nstr(r0,12),mp.nstr(mp.sqrt(gs*(3+4*N)/(6*mp.pi)),8)))
# size of the two-loop field term at the N=1, gs=.01 root
N=1;gs=0.01;g2=2*mp.pi*gs
delta=-32*(1+2*mp.log(2))*(N+1)*g2/(3*mp.pi**2)
r0=root(N,gs);r1=root(N,gs,shift=delta/2)
D0=4*mp.pi*r0**2/gs
print('N=1 gs=.01: g^2=%s delta=%s delta/2=%s  D at root=%s'%(mp.nstr(g2,6),mp.nstr(delta,6),mp.nstr(delta/2,6),mp.nstr(D0,6)))
print('root without / with delta/2 added to the gap:',mp.nstr(r0,10),mp.nstr(r1,10),' relative move %s'%mp.nstr((r1-r0)/r0,4))
print('6-F at root (string correction to F):',mp.nstr(6-F(r0),6))
