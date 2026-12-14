"""Forecast from disjoint rational stars. No evaluator import or data access."""
from fractions import Fraction as R
import sys
import numpy as np

prime=1000003
def mod(x):
    return x.numerator*pow(x.denominator,-1,prime)%prime

def star(c,pitch):
    # K[0,i]=c[i-1]. K^3 = -||c||² K
    n=len(c)+1
    K=np.full((n,n),R(0),dtype=object)
    K[0,1:]=c
    K[1:,0]=-K[0,1:]
    I=np.eye(n,dtype=int)
    Q=I+(pitch*K+pitch**2*(K@K)/2)/(1+pitch**2*sum(x*x for x in c)/4)
    assert np.array_equal(Q.T@Q,I)
    assert np.array_equal((2*I-pitch*K)@Q,2*I+pitch*K)
    return K,Q

def lattice(nx,ny,h,den):
    edges=[(x,y,a) for a in range(2) for y in range(ny+1-a)
           for x in range(nx+a)]
    faces=[(x,y) for y in range(ny) for x in range(nx)]
    m,n=len(edges),len(faces)
    size=3*m+n
    D=np.zeros(((nx+1)*(ny+1),m),int)
    weights=[]
    for k,(x,y,a) in enumerate(edges):
        tail=y*(nx+1)+x
        D[tail,k]=1
        D[tail+(nx+1 if a else 1),k]=-1
        weights.append([(R(1),R(1)),(R(1,2),R(3,2)),
                        (R(2+k%3,4),R(4+(2*k+1)%5,4))][h])
    G=np.full((D.shape[0],size),R(0),dtype=object)
    G[:,:m]=D
    G[:,m+n:2*m+n]=D*np.array([g/v for g,v in weights],object)
    layers=[[],[],[]]
    for k,(g,v) in enumerate(weights):
        layers[0].append(([2*m+n+k,k,m+n+k],[g,-v]))
    for b,(x,y) in enumerate(faces):
        cycle=[(x,y,0),(x+1,y,1),(x,y+1,0),(x,y,1)]
        layers[1+(x+y)%2].append(([m+b]+[edges.index(e) for e in cycle],
                                  list(map(R,[-1,-1,1,1]))))
    A=np.zeros((size,size))
    S=np.eye(size)
    Am=np.zeros_like(A,dtype=np.int64)
    Sm=np.eye(size,dtype=np.int64)
    for step,l in enumerate([0,1,2,1,0]):
        seen=set()
        for ids,c in layers[l]:
            assert seen.isdisjoint(ids)
            seen.update(ids)
            K,Q=star(c,R(1,den if l==2 else 2*den))
            assert not (G[:,ids]@K).any()
            assert np.array_equal(G[:,ids]@Q,G[:,ids])
            if step<3:
                A[np.ix_(ids,ids)]+=K.astype(float)
                Am[np.ix_(ids,ids)]+=np.vectorize(mod)(K)
            S[ids]=Q.astype(float)@S[ids]
            Sm[ids]=(np.vectorize(mod)(Q)@Sm[ids])%prime
    M=(Sm@Am-Am@Sm)%prime
    i,j=np.unravel_index(np.argmax(M),M.shape)
    return A,S,G.astype(float),D,m,n,np.array([i,j,M[i,j]])
