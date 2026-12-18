"""Exact finite order census, independent path filter and passive bounds."""
from orders import *
from fractions import Fraction as F
import numpy as np
from sympy import Matrix,eye
from flint import arb as A,ctx
ctx.prec=160
def incidence(r):
    n=len(r);C=np.zeros((n,n),int);D=C.copy()
    for i,s in enumerate(r):
        for j in range(i):
            if s>>j&1:
                k=sum((s>>l&1)*(r[l]>>j&1) for l in range(j+1,i))
                if k==0:C[i,j]=1
                if k==1:D[i,j]=1
    return C,D
def routes(r):
    n=len(r)
    E=np.zeros((n,n),int)
    for i,s in enumerate(r):
        for x in range(i):
            if s>>x&1:s&=~r[x]
        for j in range(i):E[i,j]=s>>j&1
    # receiver rejects the route if an alternative path survives deleting the middle
    B=3*E
    for i,k in zip(*np.nonzero(E)):
        for j in np.nonzero(E[k])[0]:
            seen={j}
            for u in range(j+1,i+1):
                if u!=k and any(E[u,v] for v in seen):seen.add(u)
            if i not in seen:B[i,j]-=4
    return B
def cap(d):return d*(3+4*d)
def positive(M):
    # rational symmetric elimination with zero-pivot test
    while M.rows:
        a=M[0,0]
        if a<0 or (a==0 and any(M[0,1:])):return False
        M=M[1:,1:]-M[1:,0]*M[0,1:]/a if a else M[1:,1:]
    return True
def fmt(x):return '%.9g'%x
for n in range(1,7):
    fails=bad=shortcut=0;largest=0
    for r,m in multiplicity[n].items():
        C,D=incidence(r);B=3*C-4*D
        assert np.array_equal(B,routes(r))
        d=int(max(C.sum(0).max(),C.sum(1).max()))
        assert max(abs(B).sum(0).max(),abs(B).sum(1).max())<=cap(d)
        assert (D<=C@C).all()
        wrong=bool(((C@C==1)&(D==0)).any())
        shortcut+=wrong
        gram=Matrix(B.T@B)
        good=positive(49*eye(n)-gram)
        assert positive(cap(d)**2*eye(n)-gram)
        h=np.linalg.norm(B,2)
        assert (h<7+1e-10)==good
        largest=max(largest,h);fails+=not good;bad+=m*(not good)
        print('order',r,m,d,fmt(h),int(good),int(wrong))
    print('census n orders chainFailures labelledFailures wrongShortcut max',n,len(multiplicity[n]),fails,bad,shortcut,fmt(largest))
C,D=incidence((0,1,3,3));B=3*C-4*D
assert list(B@np.array([1,-1,0,0]))==[0,3,-7,-7]
print('fork quantum noise',((A(2833).sqrt()-39)/98).str(12))
# common prefix lab contrast from a unit input at first suffix event (index 0)
for m in [0,1,4,20,100]:
    for P in [(0,0,1,2),(0,0,1,7)]:
        r=tuple((1<<i)-1 for i in range(m))+tuple(((i+1)<<m)-1 for i in P)
        C,D=incidence(r)
        print('pulse',m,P,*(3*C-4*D)[m:,m]) # first input
# Equal-prior single probe on first input and photon counts restricted to last event.
# Covers 0->2 in both, additional -4 response at 3 in second order.
for d in [1,2,4,8]:
    for N in [3,8,32,128]:
        t=3*d;u=4*d*d
        # alternating layer signs in the input
        ratio=F(t*t+(N-2)*(t+u)**2,N*cap(d)**2)
        print('layer lower power',d,N,str(ratio),fmt(float(ratio)))
for m in [1,2,6,64,1024]:
    print('twins at 3/7',m,'pump',max(F(0),F(9*m,49)-1),'common overlap floor',max(F(0),F(9*m-49,49*(m-1))) if m>1 else 0)
if __name__=='__main__':
    for d in [2,3]:
        L=6;W=d*d;r=[]
        for i in range(L):
            for q in range(W):
                s=0
                if i:
                    for k in range(W):
                        if (k//d==q//d if i%2 else k%d==q%d):
                            j=(i-1)*W+k;s|=r[j]|1<<j
                r.append(s)
        C,D=incidence(r);assert np.array_equal(C@C,D)
        assert np.array_equal(routes(r),3*C-4*D)
        print('witness d depth row sums',d,L,*(int(np.sum(v[-1])) for v in [C,D]))
