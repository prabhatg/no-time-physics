"""One-particle mixer, lifted swaps, and explicit star histories."""
import numpy as np
from itertools import combinations
from math import sqrt,pi
from scipy.linalg import expm
from scipy.stats import binom
tol=1e-10
def check(x,y):
    assert np.max(abs(np.asarray(x)-y))<tol
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.])
Y=1j*X@Z
H=(X+Z)/sqrt(2)
I=np.eye(2)
check(H@Z@H,X)
check(X@Z@X@Z,-I)
# Orientation recovered by conjugation, not an ambient coordinate index.
for a in np.arange(33)*pi/8:
    u=expm(-.5j*a*Y)
    check(u@Z@u.conj().T,np.cos(a)*Z+np.sin(a)*X)
    check(u@X@u.conj().T,np.cos(a)*X-np.sin(a)*Z)
    if abs(a-2*pi)<tol:check(u,-I)
    if abs(a-4*pi)<tol:check(u,I)
print('33 angles; commutator and full turn -1, two turns +1')
for k in range(1,9):
    if k==1:
        print('K 1 exterior occupied-pair swap',round(np.linalg.det(X).real))
        continue
    gram=np.array([[2*(k-1),k-1],[k-1,k]],float)
    check(np.linalg.det(gram),k*k-1)
    assert np.linalg.eigvalsh(gram)[0]>0
    print('K %d det %d normalized overlap %.7f'%(k,k*k-1,sqrt((k-1)/(2*k))))

def exterior(u,n):
    states=list(combinations(range(len(u)),n))
    return np.array([[np.linalg.det(u[np.ix_(s,t)]) for t in states] for s in states])
a=np.array([[1,1j,2],[-1j,-2,1],[2,1,0]])
b=np.diag([1,0,-1])
u,w=expm(1j*a*.3),expm(1j*b*.61)
swap=np.eye(3)[[1,0,2]]
for n in range(4):
    check(exterior(u@w,n),exterior(u,n)@exterior(w,n))
    check(exterior(u,n).conj().T@exterior(u,n),np.eye(len(exterior(u,n))))
check(exterior(swap,2)[0,0],-1)
print('U(3) lift composition and unitarity every sector: pass')

# Eight modes. Basis states written in increasing site, then spin order.
# Sites 0=h,1=a,2=b,3=c. Restrict to each fixed total number.
def hops(n,fermionic):
    states=list(combinations(range(8),n))
    def op(dest,src):
        m=np.zeros((len(states),len(states)),complex)
        for i,s in enumerate(states):
            for spin in range(2):
                x,y=2*dest+spin,2*src+spin
                if y not in s or x in s:continue
                t=tuple(k for k in s if k!=y)
                cnt=lambda site:sum(j<site and (fermionic or j//2==site//2) for j in t)
                out=tuple(sorted(t+(x,)))
                m[states.index(out),i]=(-1)**(cnt(x)+cnt(y))
        return m
    return states,op
for ext in [True,False]:
    print('exterior' if ext else 'commuting sites')
    for n in [1,2]:
        states,T=hops(n,ext)
        A,B,C=T(2,0),T(0,1),T(2,1)
        D=A@B-B@A
        i=states.index((2,) if n==1 else (0,2))
        j=states.index((4,) if n==1 else (0,4))
        ratio=(D[j,i]/C[j,i]).real
        check(ratio,1 if ext or n==1 else -1)
        if ext:check(D,C)
        print('middle occupied',n-1,'commutator/direct',int(ratio))
    # Exact pi/2 transfers. Both branches use each directed edge once.
    phases={(2,0):.31,(0,1):-.43,(3,0):.87}
    def transfer(t):
        f=np.exp(1j*phases[t])*T(*t)
        return expm(-.5j*pi*(f+f.conj().T))
    p,m,q=map(transfer,phases)
    direct=q@m@p
    crossed=p@m@q
    def pair(i,j):
        return [states.index((2*i+s,2*j+t)) for s in (0,1) for t in (0,1)]
    sub=np.ix_(pair(2,3),pair(0,1))
    D,C=direct[sub],crossed[sub]
    check(D.conj().T@D,np.eye(4))
    check(C.conj().T@C,np.eye(4))
    R=D.conj().T@C
    check(R,(-1 if ext else 1)*np.eye(4)[[0,2,1,3]])
    for state,name in [(np.array([1,0,0,0]),'polarized'),
                       (np.array([0,1,-1,0])/sqrt(2),'singlet')]:
        print(name,'raw sign',round((state@R@state).real))
    twist=np.kron(X@Z@X@Z,I)
    check(twist,-np.eye(4))
    check(twist@twist,np.eye(4))
    print('one endpoint commutator -1')
# Illustrative worst case Ramsey test with known conditional visibility,
# unbiased erasures, residual phase bound and known readout error.
eff,vis,eps,bias=.6,.6,.05,.20
contrast=eff*vis*(1-2*eps)*np.cos(bias)
prob=(1+contrast)/2
for n in range(1,2001):
    k=int(binom.isf(.01,n,1-prob))+1
    power=binom.sf(k-1,n,prob)
    if power>=.99:
        print('p %.6f launches %d threshold %d size %.7f power %.7f'%(
            prob,n,k,binom.sf(k-1,n,1-prob),power))
        break
# Weyl clock and shift; double exchange is not single exchange.
for p,q in [(1,3),(2,5),(3,7)]:
    m=next(k for k in range(q) if k*p%q==1)
    M=np.exp(2j*pi*m/q)
    clk=np.diag(M**np.arange(q))
    sh=np.roll(np.eye(q),1,axis=0)
    check(clk@sh@clk.conj().T@sh.T,M*np.eye(q))
    r=-M**((q+1)//2)
    check(r*r,M)
    check(r**(q*q),-1)
    check(M**p,np.exp(2j*pi/q))
    K=np.eye(p)+2*np.ones((p,p))
    check(np.linalg.inv(K)[0,0],m/q)
    print('filling %d/%d winding %.7f exchange %.7f cycles'%(p,q,np.angle(M)/(2*pi),np.angle(r)/(2*pi)))
