"""Rational witnesses using the exact IEEE coordinates in each 3+1 sample."""
from weyl import *
from sympy import Matrix,Rational as rat
print('N r later-index past-size floor(1000*minimum)')
for n in shared.Ns:
    for r in shared.reps:
        P,R=shared.get(4,n,r)
        for j in np.argsort(R.sum(0),kind='stable'):
            ids=np.flatnonzero(R[:,j])
            if len(ids)<10:continue
            A=np.column_stack([np.ones(len(ids)),P[ids]-P[j]])
            # Numerical values are only a search accelerator.
            def quad(G):
                return (G[1,1]+G[2,2]+G[3,3]+G[4,4]+2*G[1,4],
                        -G[0,1]-G[0,4],G[0,0])
            a,b,c=quad(np.linalg.inv(A.T@A))
            if c-min(b,0)**2/a<1.001:continue
            # Reconstruct all predecessors by exact Minkowski inequalities.
            q=[rat(float(v)) for v in P[j]]
            coords=[]
            verified=[]
            for i,p in enumerate(P):
                delta=[rat(float(x))-y for x,y in zip(p,q)]
                if delta[0]<0 and delta[0]**2>sum(t*t for t in delta[1:]):
                    coords.append([1,*delta]);verified.append(i)
            assert np.array_equal(ids,verified)
            B=Matrix(coords)
            G=(B.T*B).inv()
            a,b,c=quad(G)
            assert a>0 and c-min(b,0)**2/a>1
            print(n,r,j,len(ids),int(1000*(c-min(b,0)**2/a)))
            break
        else:raise AssertionError((n,r))
