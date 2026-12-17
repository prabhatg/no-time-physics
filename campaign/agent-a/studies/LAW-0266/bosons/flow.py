import gauge as g
from fractions import Fraction as F
from math import log
base=g.delta
def paired(rep):
    b,B=base(rep)
    c,t=g.indices(rep)
    return [u*F(3,2) for u in b],[[u+t[i]*(8*c[j]+(F(4,3)*[0,2,3][i] if i==j else 0)) for j,u in enumerate(row)] for i,row in enumerate(B)]
def run(q,u,d=None,tol=1e-10,order=2):
    return g.run('DUUQQL',[d or q,u,u,q,q,1100],order=order,tol=tol)
import interval as v
A=v.A
def showrow(name,*x):
    print(name,*['%.11g'%w for w in x])
def certify(q,u,pa,limits):
    g.delta=paired if pa else base
    g.exact.cache_clear();g.terms.cache_clear();v.coeff.cache_clear()
    for n in [1,2]:
        mu,gap,x,top=run(q,u,order=n)
        showrow('gauge q u paired order mu gap x',q,u,pa,n,mu,gap,x)
    Q,U=A(q),A(u)
    if limits:
        # Monotonicity of the first two inverse coupling difference along the flow.
        raw=v.rhs
        def derivative(tag,X):
            r=raw(tag,X)
            if isinstance(r[0],A):assert r[0]<r[1]
            return r
        v.rhs=derivative
        for n in [6,8]:
            y=v.calc('DUUQQL',[Q,U,U,Q,Q,A(1100)],limits,d=n)
            assert y.contains(A(str(gap))) and abs(y)<A('.25')
        v.rhs=raw
    else:
        path=g.run('DUUQQL',[q,u,u,q,q,1100],full=True)
        t=path[-1][1]; values=path[-1][2](t)
        showrow('endScale x1 x2 x3',g.MZ*g.exp(t),*values[:3])
        assert mu==0
if __name__=='__main__':
    certify(45000,300000,False,('1.4752e16','1.4754e16'))
    certify(45000,300000,True,None)
    certify(575000,30000,True,('6.6394e16','6.6399e16'))
    for q in [500000,550000,600000,625000,650000]:
        showrow('neighbor Q mu gap x',q,*run(q,30000)[:3])
