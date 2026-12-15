import numpy as np
import json
from fractions import Fraction
from math import comb
from scipy import linalg as la
from shared import get
from common import intervals

def cases():
    for d,u,c,data in json.load(open('witness.json')):
        for n,*_ in data:
            for label,row in zip(('BD','U','C'),([2,-4,2] if d==2 else [1,-9,16,-8],u,c)):
                yield d,n,label,list(map(Fraction,row))
def retarded(d,n,row):
    P,R=get(d,n,0)
    k=intervals(R)
    e=.03
    w=list(map(float,row))
    tab=[e*sum(a*comb(j,i)*e**i*(1-e)**(j-i) for i,a in enumerate(w) if i<=j)
         for j in range(k.max()+1)]
    I=np.eye(n)
    B=R*np.array(tab)[k]-I
    G=la.solve_triangular(B,I)
    K=1j*(G-G.T)
    l,V=la.eigh(K)
    W=(V*np.maximum(0,l))@V.conj().T
    C=W*W
    U=np.triu(G,1)
    T=2*C.imag*R
    H=la.solve_triangular(I-T@U,I)
    J=H@T
    F=H@C@H.T+J@W@J.T
    return B,G,K,W,C,T,J,F,k,R
