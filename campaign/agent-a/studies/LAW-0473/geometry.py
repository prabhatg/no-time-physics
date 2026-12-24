"""Response geometry and finite design. All inputs are synthetic."""
from itertools import combinations,product
import numpy as np
from math import acos,sqrt,log
from scipy.stats import binom
from gate import lower
from counter import load,U
def rank2(columns):
    basis={}
    for w in columns:
        while w:
            i=w.bit_length()-1
            if i not in basis:
                basis[i]=w;break
            w^=basis[i]
    return len(basis)
def topology(Q):
    R=np.sqrt(np.unique(Q,axis=0))
    distances=np.arccos(np.clip(R@R.T,0,1))*2
    np.fill_diagonal(distances,0)
    print('distinct',len(R),'Fisher-Rao radians and Betti(0,1,2)')
    for d in sorted(set(distances.round(9).ravel())):
        faces=[[(j,) for j in range(len(R))]]
        ranks=[0]
        for n in (2,3,4):
            faces.append([v for v in combinations(range(len(R)),n) if all(distances[i,j]<d+1e-8 for i,j in combinations(v,2))])
            idx={v:i for i,v in enumerate(faces[-2])}
            cols=[sum(1<<idx[f] for f in combinations(v,n-1)) for v in faces[-1]]
            ranks.append(rank2(cols))
        print('%.9f'%d,*[len(faces[j])-ranks[j]-ranks[j+1] for j in range(3)])
def fisher(Q):
    for s in (0,.5,-.5):
        signs=1-2*np.array(U)
        p=np.prod(1+s*signs,axis=1)@Q/8
        J=np.array([(signs[:,j]*np.prod(1+s*np.delete(signs,j,axis=1),axis=1))@Q/8 for j in range(3)])
        G=(J/p)@J.T
        print('bias',s,'rank',np.linalg.matrix_rank(G,tol=1e-10),'eigenvalues',*['%.9f'%abs(t) for t in np.linalg.eigvalsh(G)])
for m,q in product(range(2,5),repeat=2):
    # d independent q-letter simplex blocks, offset is a permutation.
    J=np.kron(np.eye(m),np.vstack([np.eye(q-1),-np.ones(q-1)]))/m
    G=m*q*J.T@J
    A=np.kron(np.eye(m),np.eye(q-1)[:,0:1])
    assert np.linalg.matrix_rank(G)==np.linalg.matrix_rank(J)==m*(q-1)
    assert np.linalg.matrix_rank(A.T@G@A)==m
    print('partners',m,'alphabet',q,'full and restricted ranks',m*(q-1),m)
T=lower()/6
R=load().sum((1,2,4,5))/7680
M=np.zeros((8,4))
for row,u in enumerate(U):
    for i in range(3):M[row,i+1]=.25-7/60*(-1)**(u[i-1]+u[i-2])
    M[row,0]=1-M[row].sum()
for title,Q in [('primary',T),('alternate',R),('symmetric',M)]:
    print(title)
    topology(Q)
    fisher(Q)
p=2/3
q=11/15
n=1200
k=int(binom.isf(.001,n,p))+1
print('threshold eligible',k,n)
for rate in (p,q,q*.99):
    print('p %.9f rejection %.9g'%(rate,binom.sf(k-1,n,rate)))
print('point likelihood ratio at 880', '%.8g'%np.exp(880*log(q/p)+320*log((1-q)/(1-p))))
