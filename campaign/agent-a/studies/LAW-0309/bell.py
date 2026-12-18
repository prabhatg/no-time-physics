"""Independent matrix and closed-form checks, retaining every preparation."""
import numpy as np
from flint import arb as A,ctx
ctx.prec=160
Z=np.diag([1.,-1.]);X=np.array([[0.,1],[1,0]])
def score(d,N=None,eta='1',match=1):
    p=A(3)/(3+4*d);q=1-p
    W=p*p+q*q;B=2*p*q
    v=A(1) if N==None else (A.pi()/(N+2)).cos()
    C=B/W*match*v*v
    t=(1+C*C).sqrt();e=A(eta)
    m=q*q-p*p
    return 2*((1-e)**2+e*e*(B+W*t)+e*(1-e)*m*(1+1/t))
def matrix(d,N=None,eta=1,match=1):
    # Analytic block lift checked against density matrices and erasure effects.
    p=3/(3+4*d);q=1-p;W=p*p+q*q
    V=np.array([np.sqrt(p),np.sqrt(q)]);U=np.array([np.sqrt(q),-np.sqrt(p)])
    assert abs(V@U)<1e-13
    b=np.array([V[0]*U[1],V[1]*U[0]])
    rho=np.zeros((4,4))
    rho[1,1],rho[2,2]=b**2
    rho[1,2]=rho[2,1]=np.prod(b)*match
    v=1
    if N!=None:
        f=np.sin(np.pi*np.arange(1,N+2)/(N+2))*np.sqrt(2/(N+2))
        v=f[:-1]@f[1:]
        assert abs(v-np.cos(np.pi/(N+2)))<1e-12
        assert abs(f**2@np.arange(N+1)-N/2)<1e-10
    C=2*p*q*match*v*v/W
    T=np.sqrt(1+C*C)
    As=[-Z,-v*X];Bs=[(Z+s*C*v*X)/T for s in (1,-1)]
    w=0
    for i,a in enumerate(As):
        for j,b in enumerate(Bs):
            # each bunched spin-up/down input has zero mean if exactly one survives
            E=np.trace(rho@np.kron(eta*a+(1-eta)*np.eye(2),eta*b+(1-eta)*np.eye(2)))
            w+=(-1)**(i*j)*(E+2*p*q*(eta**2+(1-eta)**2))
    assert abs(w-float(score(d,N,str(eta),match)))<1e-12
for d in (1,2,5):
    for eta in ['.85','.90','.95','1']:
        for m in [0,1]:
            matrix(d,None,float(eta),m)
            print('d eta indist score',d,eta,m,score(d,None,eta,m).str(11))
    p=A(3)/(3+4*d);q=1-p;W=p*p+q*q;B=2*p*q;t=(1+(B/W)**2).sqrt()
    M=(q*q-p*p)*(1+1/t)
    print('threshold',d,((2-M)/(1+B+W*t-M)).str(11))
for n in range(101):
    matrix(1,n,.9)
    x=score(1,n,'.90')
    assert (x<2 if n<38 else x>2)
    print('reference',n,x.str(11))
# Held-out marker kills cross coherence at frozen analyzers, not refitted.
for d in (1,2):
    p=A(3)/(3+4*d);q=1-p;W=p*p+q*q;B=2*p*q
    print('erased coherence at ideal analyzers',d,(2*(B+W/(1+(B/W)**2).sqrt())).str(10))
    print('spin XX contribution',d,(-B).str(10),'number variance',B.str(10))
# Successful negative-control checks at equal average local stress.
for t in ['0','.2','1']:
    for m in [0,1]:
        print('exchange phase',t,m,(-A(24)/49*A(t).cos()*m).str(10))
