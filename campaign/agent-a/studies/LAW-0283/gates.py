from fractions import Fraction as F
from flint import arb as A,ctx
import z3
from pathlib import Path
from ensemble import *
ctx.prec=175
def num(t):return A(t.numerator)/int(t.denominator)
def show(*args):print(*(v.str(11) if isinstance(v,A) else v for v in args))
def check(name,*expr,want=z3.unsat):
    s=z3.Solver();s.add(*expr)
    assert s.check()==want
    print(name,want)
# Exact polarization combinations fixing the six linear defects.
long=[i+j for i,j in combinations([*I,*(-I)],2) if (i+j).any()]
def row(n,h):
    norm=int((h*h).sum());q=int(n@n)
    t=int(np.trace(h));l=int(n@h@n);u=int(n@h@h@n)
    harmonic=sum(int(r@n)**2*int(r@h@r)**2 for r in long)-q*(t*t+2*norm)-4*t*l-8*u
    return np.array([norm*q,t*t*q,u,l*t,harmonic])
H=[row(x,S(x,y)),row(x,P(x)),row(x,P(x)+P(y))-row(x,P(x))-row(x,P(y)),row(x+y,S(x+y,z))//4]
assert np.array_equal(H,[[2,0,1,0,4],[1,1,1,1,-3],[0,2,0,1,2],[2,0,1,0,-4]])
u,v,a,b,c,d,g,r=z3.Reals('u v a b c d e r')
defects=z3.Or(u!=0,v!=0,b+a!=0,c+2*a!=0,d-2*a!=0,g!=0)
check('six gauge constraints',u==0,u+v==0,*[sum(int(x)*y for x,y in zip(w,[a,b,c,d,g]))==0 for w in H],defects)
check('coordinate independence compatible with shear mass',u==1,v==0,a==1,b==-a,c==-2*a,d==2*a,g==0,defects,want=z3.sat)
check('one varying parameter can cross',r==2,u==r-2,v==u,a==1,b==-1+u,c==-2+2*u,d==2-u,g==u,z3.Not(defects),want=z3.sat)
check('two marks with curvature',a>=0,b>=0,c>=0,b+c>=2,3*a+4*b+5*c+4<=8)
check('old pair root unavailable',a>=2,4-a>=4)
check('clock alias',a==3,b==10,c==6,d==5,a*b==c*d,want=z3.sat)
check('ruler alias',a==2,b==6,c==1,d==12,a*b==c*d,want=z3.sat)
# Calibrate against independent line presence, including temporal and spatial aliases.
for size,p in [(4,F(1,3)),(8,F(220614071145824,447793568740719)*F(3,4))]:
    for w in [p,p**4]:
        se=(num(w*(1-w))/10000).sqrt()
        show('old, event probability and SE',size,num(w),se)
    assert p-p**4>F(3,10)
# Exact transfer log, fit a single exponential with unknown amplitude.
rows=[list(map(int,v.split())) for v in Path('loops/strip.log').read_text().splitlines() if len(v.split())==6 and v.split()[0].isdigit()]
assert sum(row[1]+2*sum(row[2:]) for row in rows)==1296
def twist(n):
    w=[sum(row[0]**n*row[k] for row in rows) for k in range(1,6)]
    return F(8*sum(i*i*z for i,z in enumerate(w)),2*sum(w)-w[0])
xi=1/(A(76)/55).log()
show('strip limit xi',xi)
for n in [4,8,16,32,64,128]:
    w=num(twist(n));v=num(twist(2*n))
    fit=n/(w/v).log()
    show('N, response, xi fit, xi bias, amplitude',n,w,fit,fit-xi,w*w/v)
assert abs(fit-xi)<A('0.0001')
# Signed diagnostic only. A shared positive Stieltjes pole cannot yield these signs.
for u0,u1 in [(F(-412250174393080000,1343380706222157),F(-103062543598270000,1343380706222157)),(F(-150446359289113600,447793568740719),F(-357081472430310400,1343380706222157))]:
    ell2=(u0/u1-1)/4
    show('naive xi, signed pole numerator',num(ell2).sqrt(),num(u0/ell2))
    assert ell2>0 and u0/ell2<0
# Old classes are antipodal odd parity corners of the doubled cell.
for m in [4,8]:
    stars=0
    for c in range(3*m):
        rays=[(i,r) for d,i,b,r in geometry(m) if d==c]
        opposite=defaultdict(list)
        for i,r in rays:opposite[max(tuple(r),tuple(-r))].append(i)
        assert len(opposite)==4 and all(len(ids)==2 for ids in opposite.values())
        for leaves in product(*opposite.values()):
            assert sorted(i%4 for i in leaves)==list(range(4))
            stars+=1
    assert stars==48*m
    print('old, all facets verified, mixed fourth average',m,stars,8**4*75*m//stars)
check('four slots same class',a>=1,b==a-1,4*b+4==4*a,b+4==a)
check('classical moments',a==6400,4*a<=b,b==0)
