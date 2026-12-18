"""Fixed-epoch conditional walk test. All dimensionful energies in GeV."""
from flint import arb as A,ctx
import z3 as z
ctx.prec=160
def out(label,*vals): print(label,*[x.str(10) for x in vals])
pi=A.pi()
L=A(10)**6
E=L*A('1e-5')
T=A('2.35e-13')
g=pi**2/15*T**4
b=900*g
nu=A(7)/8*(A(4)/11)**(A(4)/3)
r=(1+A('3.044')*nu)/900
a=A('1e-12')
cap=4/(6*pi**2) # four channels in one ball of radius 1 GeV
target=A('5.4')
out('common mass, pair threshold over E, radiation J, physical capacity',L*(A(3)/5).asin(),2*(A(3)/5).asin()*L/E,r/a,cap)
assert 2*(A(3)/5).asin()*L>E
tiny=A('1e-6')
infl=A('1.00001')
assert ((3*tiny)**2+(1+tiny)*tiny**2)/2 < 1-(10*tiny).cos()
assert ((1+tiny)/(1-(10*tiny)**2/12)).sqrt()<infl
assert (1+3*tiny/2)/(1-(3*tiny)**2/6)<infl
assert (1-tiny-tiny**2/4)*(3*tiny).cos()>A('.99999')**2
def test(m):
    R=cap*a**3*m/b
    f=target/R
    assert 0<f<1 and R>target
    upper=m+infl
    assert 2*upper<E
    out('mass, f=1 ratio, fitted f',m,R,f)
    pair=target*E/(2*m)
    Jlo=r/a+target
    Jhi=r/a+target*upper/m
    out('min parent J, inferred J bracket',pair,Jlo,Jhi)
    assert pair<Jlo or pair>Jhi
    out('required pair branch lower and upper',pair/Jhi,pair/Jlo)
    w=infl*(1091*a/m)**2/5
    excess0=A(3)*infl*a**2/(10*m*m)
    assert w<A('.01')
    out('w recombination upper, present relative excess upper',w,excess0)
    h=A('1e-8')
    factor=900*target*h/nu
    lo=factor*(A('.99999')*3*a/(4*h*m)-1)
    hi=factor*min(infl*a/(m*h),3*infl*(a/(h*m))**2/10)
    out('held-out eq radiation difference lower and upper',max(A(0),lo),hi)
    assert hi<A('.1') or lo>A('.1')
    return pair<Jlo, hi<A('.1')
assert test(A(3))==(True,True)
assert test(A('1e-8'))==(False,False)
x,d,p,y,q,M,E0=z.Reals('x d p y q M E0')
def check(tag,want,*facts):
    solver=z.SolverFor('QF_NRA')
    solver.add(*facts)
    status=solver.check()
    print(tag,status)
    assert status==want
check('common-closed',z.unsat,d>=M,p>=M,M>0,2*M>E0,d+p<=E0)
check('compact-factor',z.unsat,x*x<=1,y*y<=1,d*d<=(1-x*x)*(1-y*y)+x*x*y*y,d*d>1)
check('overbudget',z.unsat,q<=1,q>=0,d>0,p>d,q*d==p)
check('fixed-energy-yield-rival',z.sat,x>0,y>0,x<1,y<1,2*x==y,M>0,M*x==M/2*y)
assert test(A('2e-8'))==(True,False)
