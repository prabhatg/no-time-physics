import z3 as Z
from itertools import product
import numpy as np
from common import sample,intervals
from estimate import score,scale
def test(name,*p,goal=Z.unsat):
    s=Z.SolverFor('QF_NRA');s.add(*p);s.set(timeout=5000)
    q=s.check();print(name,q);assert q==goal
a,b,c,d,e,n,w,l,k,p,x=Z.Reals('a b c d e n w l k p x')
test('two series',2+4*n+n*(n-1)!=(n+1)*(n+2))
test('four series',6+54*n+48*n*(n-1)+8*n*(n-1)*(n-2)!=(2*n+1)*(2*n+2)*(2*n+3))
test('slope first',4*l>27,72-36*l+171>=0)
test('slope second',l>5,x<1,18>=Z.RealVal(158)/3+18*(l-x))
test('scale ambiguity',n>0,p>0,l>0,n*l**4==p,n*(2*l)**4!=16*p)
test('coefficient rival',k>0,l>0,a>0,b>0,a*l*l==k,b*l*l==2*k,a!=b,goal=Z.sat)
test('matching',k>0,l>0,p>0,a*l*l==k,b*l*l*24*p==w,b==a,w!=24*p*k)
test('minimal field',p>3,p<4,w==1,w>=24*p)
test('negative sign',p>3,l>0,w==-2,b*l*l*24*p==w,b>0)
test('no integer unit match',p>Z.RealVal('3.14159'),p<Z.RealVal('3.14160'),Z.Or(w<=75,w>=76),w==24*p)
test('two channel phase',2*(n-w)+2*w!=2*n)
test('thinning',4*w*((1-e)*a+e*b-a)!=4*e*w*(b-a))
test('thinning variance identity',p>=0,p<=1,(p*a*a+(1-p)*b*b-(p*a+(1-p)*b)**2)<0)
for d in [2,4]:
    X,R=sample(d,9,444,'fixed')
    w=(X[:,0]-1)**2
    k=intervals(R)[R]
    i,j=np.nonzero(R)
    C,E,I=(np.bincount(k,v,minlength=9) for v in (None,w[i]+w[j],((R*w)@R)[R]))
    for e0 in [.125,.5]:
        a=score(d,9,e0,9,sum(w),np.arange(9),C,E,I)
        v=np.zeros(3)
        for bits in product([False,True],repeat=9):
            take=np.array(bits)
            B=R[take][:,take]
            freq=np.bincount(intervals(B)[B],minlength=9)
            f=[2,-4,2] if d==2 else [1,-9,16,-8]
            val=sum(bits)-freq[:len(f)]@f
            grad=4*(take-e0)/(1-e0)
            v+=np.prod(np.where(take,e0,1-e0))*val*np.array([1,grad@w,grad.sum()])
        assert max(abs(v*scale(d,9,e0)-a))<1e-9
        print('exhaustive thinning',d,e0,'512 subsets verified')
