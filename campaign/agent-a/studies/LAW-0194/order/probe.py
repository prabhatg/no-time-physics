"""Finite-window diagnostics only. No time generator is assigned to the diamond."""
import csv,json,sys
from fractions import Fraction
from math import comb,sqrt
import numpy as np
from scipy import linalg as la
from shared import get
from common import intervals

def noise(J,X,Y):
    # X X† = W and Y Y† = V
    return la.norm(X.conj().T@J@Y)**2

def report(d,n,label,weights):
    points,R=get(d,n,0)
    points=np.rint(points*10**7)/10**7
    k=intervals(R)
    e=.03
    w=list(map(float,map(Fraction,weights)))
    tab=[e*sum(a*comb(j,i)*e**i*(1-e)**(j-i) for i,a in enumerate(w) if i<=j)
         for j in range(k.max()+1)]
    I=np.eye(n)
    B=R*np.array(tab)[k]-I
    center=np.abs(points[:,0]-1)+la.norm(points[:,1:],axis=1)<=.6
    smooth=np.mean(B.sum(axis=0)[center]**2)**.5
    G=la.solve_triangular(B,I)
    D=(B+B.T)/2
    K=1j*(G-G.T)
    l,U=la.eigh(K)
    X=U[:,l>0]*np.sqrt(l[l>0])
    Y=U[:,l<0]*np.sqrt(-l[l<0])
    W=X@X.conj().T
    V=Y@Y.conj().T
    S=(W+V)/2
    F=W-1j*G
    checks=[la.norm(B@G-I)/la.norm(G),la.norm(F-S+.5j*(G+G.T))/la.norm(F),
            la.norm(W-V-K)/la.norm(K)]
    C=W*V.conj()
    Q=U*np.sqrt(abs(l)/2)
    rho=la.eigvalsh(Q.conj().T@C@Q,subset_by_index=[n-1,n-1])[0]
    g=.5/rho
    M=I-g*(C@S)
    L=la.solve(M,C)
    checks+=[la.norm(L-L.conj().T)/la.norm(L),la.norm(M@L-C)/la.norm(C)]
    floor=la.eigvalsh(L,subset_by_index=[0,0])[0]/la.norm(L)
    space=~(R|R.T|np.eye(n,dtype=bool))
    leaks=[np.max(np.abs(A.imag[space])) for A in (C,C@S@C,L)]
    if d==4:
        E=R&(k==0)
        paths=la.solve_triangular(I-E,I)
        y=points[:,2]
        dy=E*(y-y[:,None])
    for omega in (0.,2.,2.5,sqrt(8)):
        f=np.exp(1j*(omega*points[:,0]-2*points[:,1]))
        J=1j*D*(f[:,None]-f)
        grad=noise(J,X,Y)
        trans=[]
        if d==4:
            # First variation of mean transporter over all saturated paths.
            a=dy*(f+f[:,None])/2
            Z=paths@a@paths
            Z[R]/=paths[R]
            Z[~R]=0
            T=.5j*B*Z
            T=T-T.T
            trans=[noise(T,X,Y),la.norm(T)**2]
        else:
            trans=['','']
        yield [d,n,label,omega,smooth,la.norm(B)*la.norm(G),max(checks),
               floor,g,la.norm(S)*la.norm(C)*g,(f.conj()@C@f).real,
               (f.conj()@L@f).real,grad,la.norm(J)**2,*trans,*leaks]

writer=csv.writer(sys.stdout,lineterminator='\n')
writer.writerow('d N label omega smooth condF error ladderMin coupling stepBound wick ladder grad gradNorm2 trans transNorm2 bareLeak slopeLeak ladderLeak'.split())
for d,u,c,rows in json.load(open('witness.json')):
    bd=[2,-4,2] if d==2 else [1,-9,16,-8]
    for n,*_ in rows:
        for label,weights in [('BD',bd),('U',u),('C',c)]:
            for row in report(d,n,label,weights):
                writer.writerow([format(x,'.10g') if isinstance(x,float) else x for x in row])
            sys.stdout.flush()
