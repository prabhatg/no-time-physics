from z3 import Reals, SolverFor, unsat, sat, Or, Q
from fractions import Fraction as F
from flint import arb as A, ctx
from sympy import symbols, integrate, diff
ctx.prec=172

def check(name,*hyp,expected=unsat):
    s=SolverFor('QF_NRA')
    s.add(*hyp)
    assert s.check()==expected
    print(name,expected)
z,u,t,g,r,v,z0,x,beta,rate,rate2=Reals('z u t g r v z0 x beta rate rate2')
a2=Q(72,625)
check('cone',g>0,(g*g*z>0)!=(z>0))
for d in [2,4]:
    check('density'+str(d),g>0,v>0,r>0,g**d*r==1,g**d*r*v!=v)
check('duration positivity',u>=0,u<=1,8*u*(1-u)**3<0)
q=10*z**3-15*z**4+6*z**5
check('radar interpolation',z>=0,z<=1,Or(q<0,q>1))
check('moving mask range',2*beta**2==1,t>=-Q(12,25),t<=Q(12,25),x==t*beta,
    Or(x**2>a2,x>Q(17,50)))
check('radar arm range',x>=Q(37,50),x*x<=a2)
check('ambiguous rate',rate>0,rate2>0,g>=Q(5,4),rate2*g==rate,expected=sat)
check('matched rate excludes ambiguity',rate>0,rate2==rate,g>=Q(5,4),rate2*g==rate)
# Exact polynomial integration and matching jets
w=symbols('w')
f=8*w**2*(1-w**2)**3
h=10*w**3-15*w**4+6*w**5
for k in [0,1,2]:
    assert diff(f,w,k).subs(w,1)==diff(f,w,k).subs(w,-1)==0
    assert diff(h,w,k).subs(w,0)==diff(h-1,w,k).subs(w,1)==0
assert integrate(f,(w,0,1))==F(128,315)
for p,n in [(443,315),(4,3)]:
    assert F(p,n)>F(5,4)
    check('disjoint truth '+str(p),t>0,10*z<=11*t,10*z*n>=9*p*t)
print('T/dist factors',F(443,315),F(4,3))

def tick(x,n=10**12):
    return int((x*n).floor().unique_fmpz())
print('axis gap-x100 inverse-phase-cycle-bound flat-upper-tick shifted-comparison-tick decision-at-1e12 trials')
for label,base,factor in [('moving',A(24)/25/A(2).sqrt(),A(443)/315),('echo',A(12)/25,A(4)/3)]:
 for gap in (50,1):
    a=base*gap/100
    b=a*factor
    for k in (0,100000,10000,1000,100):
        e=2*A.pi()/k if k else A(0)
        assert a-e>-A.pi()/2 and b+e<A.pi()/2
        lo=(1+(a+e).sin())/2
        hi=(1+(b-e).sin()*98/100)/2
        if hi<lo:
            # If negative phase then minimum need not occur at visibility .98.
            # Equal visibility at one and opposite phase drift suffice in overlap.
            assert b-e<=a+e or b-e>0
            print(label,gap,k,tick(lo),tick(hi),'overlap')
            continue
        assert hi>lo and b-e>0
        cut=tick((lo+hi)/2)
        c=A(cut)/10**12
        margin=min(c-lo,hi-c)
        assert margin>0
        N=int((A(40).log()/(2*margin**2)).ceil().unique_fmpz())
        assert 2*(-2*N*margin**2).exp()<A(1)/20
        print(label,gap,k,tick(lo),tick(hi),cut,N)
