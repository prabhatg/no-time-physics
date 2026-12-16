# Dirac representation and triangle panel adapted from LAW-0211/decay/tensor.py
from sympy import Matrix as M, eye, zeros, I, Rational as R, trace
from itertools import permutations,product
from math import prod
S=[M([[0,1],[1,0]]),M([[0,-I],[I,0]]),M([[1,0],[0,-1]])]
g=[eye(2).row_join(zeros(2)).col_join(zeros(2).row_join(-eye(2)))]
g+=[zeros(2).row_join(s).col_join((-s).row_join(zeros(2))) for s in S]
def slash(q):return q[0]*g[0]-sum((q[i]*g[i] for i in (1,2,3)),zeros(4))
p=M([1,0,0,0])
def panel(a,b,c):
    h=R(2,a+b+c)
    K=[h*M(v) for v in [[a,a,0,0],[b,0,b,0],[c,-a,-b,0]]]
    E=[[M([0,0,0,1]),M([0,k[2],-k[1],0])/k[0]] for k in K]
    x=[k[0] for k in K]
    W=0
    for V in product(*E):
        A=zeros(2)
        for i,j,k in permutations(range(3)):
            B=slash(V[k])*(eye(4)+slash(K[k]-p))*slash(V[j])*(eye(4)+slash(p-K[i]))*slash(V[i])
            A-=B[2:,:2]/(4*x[i]*x[k])
        T=M([trace(s*A)/2 for s in S]).applyfunc(lambda x:x.expand())
        E0=[v[1:,:] for v in V]
        B0=[k[1:,:].cross(e)/k[0] for k,e in zip(K,E0)]
        U=zeros(3,1); D=zeros(3,1)
        for i in range(3):
            j=(i+1)%3;k=(i+2)%3
            U+=E0[i]*(E0[j].dot(E0[k])-B0[j].dot(B0[k]))
            D+=B0[i]*(E0[j].dot(B0[k])+B0[j].dot(E0[k]))
        assert 2*T==U+D,(T,U,D)
        # Independently expand the quartic in the four mode amplitudes by
        # inclusion-exclusion. Retain signed incoming/outgoing frequencies.
        J=M([1,2,3])
        fields=[(2*J,zeros(3,1))]+[(-w*e,-w*b) for w,e,b in zip(x,E0,B0)]
        l=r=0
        for subset in product([0,1],repeat=4):
            e,b=[sum((u*f[i] for u,f in zip(subset,fields)),zeros(3,1)) for i in [0,1]]
            sign=(-1)**sum(subset)
            l+=sign*(e.dot(e)-b.dot(b))**2
            r+=sign*e.dot(b)**2
        assert l==-16*prod(x)*J.dot(U) and r==-4*prod(x)*J.dot(D)
        W+=T.dot(T)
    den=sum((1-u)**2*u**2 for u in x)/prod(x)**2
    print(tuple(x),W,den,W/den)
    assert W==8*den
for t in [(3,4,5),(5,12,13),(8,15,17)]:panel(*t)
