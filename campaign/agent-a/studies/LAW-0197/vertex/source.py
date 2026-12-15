"""Symbolic reduced-face evaluator using the two-link parallel transports."""
from sympy import Matrix,I,Rational as Q,eye,zeros,conjugate
from itertools import product,permutations
from json import dumps
nodes=list(product(range(0,6,2),repeat=2))
links=[((0,0),0),((1,0),0)]
def step(x,i,s):
    y=list(x);y[i]=(y[i]+s)%6
    return tuple(y)
def word(x,acts,A):
    z=1;n=0
    for j,t in acts:
        y=step(x,j,t)
        key=(x if t>0 else y,j)
        if key==links[0]:z*=A if t>0 else conjugate(A)
        if key==links[1]:n+=t
        x=y
    return nodes.index(x),z,n
def matrix(U):
    H=Q(5,2)*eye(9);J=zeros(9);D=zeros(9)
    for i,x in enumerate(nodes):
        j,z,_=word(x,[(0,1),(0,1)],U)
        D[i,j]+=z/2 if z!=1 else Q(1,2)
    D=D-D.H
    for x in product(range(6),repeat=2):
        axes=[j for j,u in enumerate(x) if u%2]
        L=zeros(1,9);R=zeros(1,9);N=0
        for order in permutations(axes):
            for signs in product((-1,1),repeat=len(order)):
                k,z,n=word(x,zip(order,signs),U)
                L[k]+=z;R[k]+=I*n*z;N+=1
        w=Q(3*2**len(axes),18*N*N)
        H-=w*L.H*L
        J-=w*(R.H*L+L.H*R)
    return H.expand(),J.expand(),D.expand()
def comm(A,B):return A*B-B*A
def entries(A):
    return [[[int(x.p),int(x.q)] for x in z.as_real_imag()] for z in A]
def row(U):
    H,J,D=matrix(U)
    assert H==H.H and J==J.H
    F=zeros(9);F[0,0]=1
    k=I*F
    Y=comm(H,k);C=comm(J,k)
    G=H.inv().expand()
    AB=G*J*G*Y*G
    BA=G*Y*G*J*G
    contact=-G*C*G
    force=F*comm(H,D)
    div=comm(H,F)*D-comm(D,F)*H
    assert (div+force-H*F*D+D*F*H).expand()==zeros(9)
    assert (AB+BA+contact-comm(k,G*J*G)).expand()==zeros(9)
    return [entries(A) for A in (H,J,D,G)]
print(dumps([row(1),row(I)],separators=(',',':')))
