"""Local algebra in a random coordinate chart. Seeded tests, no metric evolution."""
import numpy as np
import itertools as it
from math import sqrt,log
from scipy.special import ndtr
pairs=list(it.combinations(range(4),2))
trip=list(it.combinations(range(4),3))
eta=np.diag([-1.,1,1,1])
def wedge(e):
    return np.array([[e[i,a]*e[j,b]-e[i,b]*e[j,a] for a,b in pairs] for i,j in pairs])
def boundary(e,t):
    # T wedge e, evaluated on antisymmetric triples. t[i,a,b] is a two-form.
    def form(i,j,a,b,c):
        return t[i,a,b]*e[j,c]+t[i,b,c]*e[j,a]+t[i,c,a]*e[j,b]
    return np.array([form(i,j,*p)-form(j,i,*p) for i,j in pairs for p in trip])
def two(y):
    x=np.zeros((4,4,4))
    for (a,b),v in zip(pairs,y.reshape(4,6).T):
        x[:,a,b]=v
        x[:,b,a]=-v
    return x
def de(w,e):
    # w[a,i,j] lower internal indices
    v=np.einsum('ij,ajk,kb->iab',eta,w,e)
    return v-v.swapaxes(1,2)
def run():
    rng=np.random.default_rng(452)
    I=np.eye(24)
    for n in range(64):
        e=np.eye(4)+rng.normal(0,.1,(4,4))
        assert np.linalg.det(e)>.1
        w=two(rng.normal(size=24))
        raw=-de(w,e)
        B=wedge(e)
        # Complementary volumes including orientation
        P=np.fliplr(np.diag([1,-1,1,1,-1,1]))
        assert np.max(abs(B@P@B.T-np.linalg.det(e)*P))<1e-9
        A=np.column_stack([boundary(e,two(u)) for u in I])
        D=np.column_stack([boundary(e,de(two(u),e)) for u in I])
        assert np.linalg.matrix_rank(A)==np.linalg.matrix_rank(D)==24
        obs=boundary(e,raw)
        rec=two(np.linalg.solve(D,-obs))
        assert abs(rec-w).max()<1e-9 and abs(raw+de(rec,e)).max()<1e-9
        # Exterior-square reconstruction up to a global sign by cofactors of 3x3 submatrices.
        # Recover upper-left 3x3 block from its second minors. Use other triples for the rest.
        out=np.zeros((4,4))
        for ids in trip:
            rows=[pairs.index(j) for j in it.combinations(ids,2)][::-1]
            C=B[np.ix_(rows,rows)]*np.outer([1,-1,1],[1,-1,1])
            part=np.sqrt(np.linalg.det(C))*np.linalg.inv(C).T
            assert np.trace(part)>0
            out[np.ix_(ids,ids)]=part
        assert np.max(abs(out-e))<1e-9
    print('64 coframes rebuilt, both maps rank 24, torsion and transport passed 1e-9')
    # lambda=2 clock-vs-space rescaling, three temporal areas unchanged.
    for diag in [[1,1,1,1],[2,.5,.5,.5]]:
        print('clock and edges',*diag,'areas',*np.diag(wedge(np.diag(diag))))
    x=np.array([2,2,2,1,4,2])
    print('closed nonmetric integer example',*x,'products',*(x[:3]*x[::-1][:3]))
    # Sector intervention
    for q,n in [(1,2),(2,1),(1,-2),(2,-1)]:
        s=q*q+n*n
        print('Q N S a b',q,n,s,(n*n-q*q)/s,2*q*n/s)
    # Gravity Probe B west-east
    y,s,gr=-37.2,7.2,-39.2
    r=y/gr
    sigma=abs(s/gr)
    z=(y-gr)/s
    ll=.5*((y/s)**2-z*z)
    # normalized uniform alternative [-2,2]
    logfree=-z*z/2-log(sqrt(2*np.pi)*sigma*(ndtr((2-r)/sigma)-ndtr((-2-r)/sigma))/4)
    print('GPB scale SD residual logBF_vs_zero logBF_vs_free Fisher',*(f'{v:.10g}' for v in (r,sigma,z,ll,logfree,1/sigma**2)))
if __name__=='__main__':run()
