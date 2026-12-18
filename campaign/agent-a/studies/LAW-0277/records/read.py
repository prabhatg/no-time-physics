from flint import arb as A, ctx
from z3 import SolverFor, Reals, RealVal
ctx.prec=180
N,Q=32,10**9
def f(x,dec=7):
    y=float(x)
    fmt=f'{y:.{dec}f}'
    assert abs(x-A(fmt)) < A('0.5')/10**dec
    return fmt

def line(X,q):
    X=A(X)
    w=(1+X/2).sqrt()
    M2=4+3*X
    d=X/M2
    r=(A(1)/4+(1-d)*q).sqrt()
    l,u=q+A(1)/2-r,q+A(1)/2+r
    assert 0<l<u and 0<d<A(1)/3
    x=N/M2.sqrt()
    y=1/(q*M2).sqrt()
    z=Q/(X*w*y*y*(2*A.pi())**3)
    A1,A2=N*l.sqrt(),N*u.sqrt()
    print('X, d, q, mT/2π, mLi/2π, lower, upper', *(f(j) for j in [X,d,q,x,y,y,z,A1,A2]))
    return l,A1,A2

qa=A(1)/4
l,a,b=line(1,qa)
db=A(1)/4
qb=l-db/2+(db*db+4*l*(1-db)).sqrt()/2
_,c,e=line(4,qb)
assert abs(c-a)<A('1e-40') and abs(e-b)>A('.01')
print('matched lower; upper gap',f(abs(e-b)))
print('shape rival transverse reading, other lengths to be rescaled at fixed charge')
qt=qa/4
t=N*(qt+A(1)/2-(A(1)/4+(1-A(1)/7)*qt).sqrt()).sqrt()
assert abs(a-t)>A('.01')
print('lower and gap', f(t),f(abs(a-t)))

err=A('0 +/- .002')
L,U=((t+err)/N for t in (a,b))
q=(L**2+U**2-1)/2
d=L**2*U**2/q-q
x=N*(1-3*d).sqrt()/2
y=x/(N*q.sqrt())
X=4*d/(1-3*d)
for key,v in [('q',q),('d',d),('mT/2π',x),('mL1/2π',y),('X',X)]:
    assert v>0
    lo,hi=int(float(v.lower()*10**6))-1,int(float(v.upper()*10**6))+1
    assert A(lo)/10**6 < v < A(hi)/10**6
    print('two-record enclosure',key,lo/10**6,hi/10**6)

s=SolverFor('QF_NRA')
def check(title,want,*args):
    s.reset()
    s.add(*args)
    res=str(s.check())
    print(title,res)
    assert res==want
q,d,u,l,b=Reals('q d u l b')
poly=[q>=0,d>0,3*d<1,l+u==2*q+1,l*u==q*(q+d),l<=u]
check('zero-mode control','unsat',*poly,q==0,l!=0)
check('reversed orientation','sat',*poly,q==b*b,b==-RealVal('1/2'),d==RealVal('1/7'))
check('nonzero physical branch','unsat',*poly,q>0,l<=0)
check('distinct d at fixed pair','unsat',*poly,q>0,l*u==q*(q+b),b!=d)
