"""Analytic check of the axial face continuation and density mismatch."""
from flint import arb as A,ctx
from csv import DictReader
from itertools import product
import sys
ctx.prec=160
def ticks(x):
    return '('+str(int((10**9*x.lower()).floor().unique_fmpz()))+','+str(int((10**9*x.upper()).ceil().unique_fmpz()))+')'
keys=set()
for row in DictReader(open(sys.argv[1])):
    W,k,l,s,t=key=tuple(map(int,list(row.values())[:5]))
    assert key not in keys
    keys.add(key)
    assert all((L*k)%W==(L*l)%W==0 for L in (384,512,768))
    a=2*A.pi()/W
    p,r=k*a,l*a
    x,y=(p/2).cos(),(r/2).cos()
    B,D=(1+2*x*x)/3,(1+2*y*y)/3
    E,F=((2+a.cosh())/B-2).acosh(),((2+a.cosh())/D-2).acosh()
    u,v=(E/2).cosh(),(F/2).cosh()
    n=(B*D*E.sinh()*F.sinh()).sqrt()
    J=((p+r)/4).sin()*(x+y+(x*u+y*v)*(u+v))/(3*n)
    rho=((s*E+t*F)/4).sinh()*(u+v+(x*u+y*v)*(x+y))/(3*n)
    for col,value in [('Jfine',J),('rhofine',rho)]:
        assert abs(10**18*value-int(row[col]))<A(1)/2
    de=t*F-s*E
    q=r-p
    assert abs((de/4).sinh()*rho-(q/4).sin()*J)<A('1e-32')
    Jc=J/(q/4).cos()
    rc=rho*(de/4).sinh()*4/de if k!=l and k!=-l or t!=s else rho
    assert abs(de*rc-2*(q/2).sin()*Jc)<A('1e-32')
    if s==t==1:
        old=(F-E)/(2*(q/2).sin()) if k!=l else p.sin()*(2+E.cosh())/((2+p.cos())*E.sinh())
        if k==l:assert abs(Jc-old)<A('1e-32') and abs(rc-1)<A('1e-32')
        elif k==-l:assert abs(Jc)+abs(old)<A('1e-32')
        else:
            assert abs(Jc/old-rc)<A('1e-32')
            assert rc>1
        if W==8 and (k,l)==(0,1): assert A("1.015")<rc<A("1.016")
        if W==8 and (k,l)==(1,2): assert A("1.025")<rc<A("1.026")
        print(W,k,l,'J old, fine, coarse, density',*[ticks(j) for j in (old,J,Jc,rc)])
    if s==-1 and t==1:
        if k==l:assert abs(rc)<A('1e-32') and Jc>0
        if k==-l:assert abs(rc)+abs(Jc)<A('1e-32')
        print(W,k,l,'pair J coarse, density',*[ticks(j) for j in (Jc,rc)])
assert keys=={(W,k,l,s,t) for W,(k,l),s,t in product([8,16],[(0,1),(0,2),(1,2),(1,3),(-1,1),(1,1),(2,2)],[-1,1],[-1,1])}
