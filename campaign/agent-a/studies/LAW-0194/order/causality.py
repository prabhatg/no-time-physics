"""Rigorous Arb enclosure independent of probe.py. No numerical eigenvectors trusted."""
import json,math,csv
from fractions import Fraction as F
import numpy as np
from flint import arb,arb_mat,ctx,acb_mat,acb
from shared import get
from common import intervals

ctx.prec=112
def check(d,n,label,w):
    _,R=get(d,n,0)
    k=intervals(R)
    e=F(3,100)
    def weight(j):
        x=e*sum(F(a)*math.comb(j,i)*e**i*(1-e)**(j-i) for i,a in enumerate(w) if i<=j)
        return arb(x.numerator)/x.denominator
    t=[weight(j) for j in range(k.max()+1)]
    inds=range(n)
    def make(f):
        return arb_mat([[f(i,j) for j in inds] for i in inds])
    B=make(lambda i,j:t[k[i,j]] if R[i,j] else -int(i==j))
    G=B.inv()
    A=(G-G.transpose())/2
    # S=sqrt(-A²). Propose any dyadic Q. Only the enclosed residual is trusted.
    a=np.array(A.tolist(),float)
    l,u=np.linalg.eigh(1j*a)
    q=((u*np.sqrt(abs(l)))@u.conj().T).real
    Q=arb_mat(q.tolist())
    P=Q*Q.transpose()
    err=P*P+A*A
    delta=sum(x*x for x in err.entries()).sqrt().sqrt().upper()
    assert 0<delta<arb('1e-6')
    S=make(lambda i,j:P[i,j]+arb(0,delta))
    X=make(lambda i,j:S[i,j]*S[i,j]-A[i,j]*A[i,j])
    Y=make(lambda i,j:2*S[i,j]*A[i,j])
    T=X*S*Y
    M=T-T.transpose()
    x,i,j=max((float(abs(M[i,j]).lower()),i,j)
              for i in inds for j in range(i+1,n) if not R[i,j])
    cut=arb('3e-5' if d==2 else '8e-8')
    assert not R[j,i] and abs(M[i,j])>cut
    with open("probe.csv") as stream:
        g=next(row['coupling'] for row in csv.DictReader(stream) if
               int(row['d'])==d and int(row['N'])==n and row['label']==label)
    C=acb_mat([[acb(X[a,b],Y[a,b]) for b in inds] for a in inds])
    GCS=arb(g)*(C*acb_mat(S))
    Z=GCS*GCS
    Z=Z*Z
    Z=Z*Z
    assert Z.trace().real<1
    I=acb_mat([[int(a==b) for b in inds] for a in inds])
    L=(I-GCS).inv()*C
    assert abs(L[i,j].imag)>arb("7e-4" if d==2 else "7e-5")
    print(d,n,label,i,j,g,'slope and ladder leak',flush=True)

for d,u,c,_ in json.load(open('witness.json')):
    for label,w in zip(('BD','U','C'),([2,-4,2] if d==2 else [1,-9,16,-8],u,c)):
        check(d,128,label,w)
