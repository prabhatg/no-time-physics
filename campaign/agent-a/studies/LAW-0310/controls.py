from color import *
from scipy.special import iv
from scipy.optimize import brentq
from itertools import permutations
from fractions import Fraction as F
from loops import paths
# Independent closure test by enumeration of length-two chains on the induced poset.
for n in [2,3]:
    for p in permutations(range(1,n+1)):
        z=np.array((0,)+p+(n+1,))
        o=np.triu(z[None,:]>z[:,None],1).astype(int)
        l=o*(o@o==0)
        hi,lo=paths(list(p))
        f=lambda w:[0]+[i+1 for i in w]+[n+1]
        def form(w):
            a=np.zeros_like(l)
            for i,j in zip(f(w),f(w)[1:]):
                assert l[i,j]
                a[i,j]=1
            return a
        cycle=form(hi)-form(lo)
        d=l@l
        print('geometry',*p,'cycle edges',abs(cycle).sum(),'faces',((d*(d-1))//2).sum())
        if (abs(cycle).sum()==5): assert d.max()==1
# Match n=2 averaged result, then check n=3
q=.95;u=2*q**2-1
beta=brentq(lambda b:iv(1,b)/iv(0,b)-u,0,20)
t=np.arange(512)*2*np.pi/512
w=np.cos(t[:,None]-t)
s=np.average(w,weights=np.exp(beta*(w+np.cos(t[:,None])+np.cos(t))))
log('U1 q beta r triangle n3 target',q,beta,u,s,(1+2*u+s)/6,q**3)
assert q**3>2/3
# Noncommuting example. A common exterior rotation cannot just be deleted.
B=I.copy();B[:2,:2]=[[0,1j],[1j,0]]
C=I.copy();C[:2,:2]=[[0,1],[-1,0]]
D=dag(B)
log('exterior vs deleted',characters(D@C@B@dag(C))[0],characters(D@B)[0])
assert abs(characters(D@C@B@dag(C))[0]+1/3)<1e-12
# Two SU(3) routes. Block order a,b,c,d. Occupancy half in quotient CAR.
r=np.random.default_rng(3106580)
for law in ['identity','center','offaxis','marked','slack']:
    P,Q=Haar(r,2)
    if law=='identity':Q=P
    if law=='center':Q=np.exp(2j*np.pi/3)*P
    h=1/np.sqrt(2)
    A=np.zeros((12,12),complex)
    A[3:6,:3]=A[6:9,:3]=h*I
    A[9:,3:6]=h*P;A[9:,6:9]=h*Q
    if law=='slack':A*=.5/h
    if law not in ['marked','slack']:A[9:,:3]=(P+Q)/2
    E=A+dag(A)+np.eye(12)
    z=np.linalg.eigvalsh(E)
    v=np.linalg.norm(A[9:,:3])**2/3
    y=characters(dag(P)@Q)[0]
    if law=='marked':assert z.min()<-1e-6
    else:assert z.min()>-1e-9
    if law not in ['marked','slack']:assert abs(v-(1+y)/2)<1e-9
    log('arm minimum intensity contrast',law,z.min(),v,y)
# Binary diagnostic for the contact and the loss witnesses
assert 2*31*10-2*31**2*F(1,3)<0
assert F(9,32)/(F(9,32)+F(7,16))==F(9,23)
# Strictly positive density tilt for Haar marks, exchange-even marginals.
print('two-loop ordered moment at epsilon=1/2 p=1/2', F(1,2)*F(1,2)**2/18/64)
