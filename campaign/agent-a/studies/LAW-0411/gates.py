"""Exact rational domain and Z3 scalar consequences. No numerical 6x6 inference."""
import z3 as z
from fractions import Fraction as F
from physbound411 import rows
from data import raw,err,units
def check(label,*facts):
    q=z.Solver()
    q.add(*facts)
    result=q.check()
    print(label,result)
    assert result==z.unsat

# Cross-check all hand-copied corners against data.py with decimal inputs.
def val(i,j,k):
    return (F(str(raw[i,j]))+k*F(str(err[i,j])))*F(format(units[i],".0e"))
assert 13**20<10**23
for j,row in enumerate(rows):
    assert row==[val(i,j,k)*10**8 for i,k in zip([0,1,2,3,4,5,12],[-5,5,5,-5,5,-5,5])]
    for i,h in zip([6,7,8],['.23117','.0488','.00456']):
        assert val(i,j,5)<=F(h)
assert F('.0488')**2+F('.00456')**2<F('.05')**2
assert F('3.002')*208*F('.05')<32
assert all(a>=b for l,r in zip(rows,rows[1:]) for a,b in zip(l,r))
X=F('.022')
assert 4*X/(1-X**2)<F('.089') and (3+X**2)/(1-X**2)<F('3.002')
def low(i):
    return min(val(i,0,-5),val(i,1,-5), (19*val(i,1,-5)+val(i,2,-5))/20)
c,t=low(3),low(5)
b,l=val(4,0,5),val(12,0,5)
v=F('174.1')
print('d1 d2 floor and upper norm',*[float(v*k) for k in
      (t-X*(l+b),c-X*(l+b),val(5,0,5)+X*(l+b))])
assert v*(t-X*(l+b))>96 and v*(c-X*(l+b))>F('.229')
assert v*(val(5,0,5)+X*(l+b))<117
assert v*3*X*(l+b)/4<F('.06')

def Q(a):
    a=F(a)
    return z.Q(a.numerator,a.denominator)
a,b,e,r=z.Reals('a b e r')
d1,d2,d3=map(F,['96','.229','34.82e-6'])
h=F('6.42e-11')
for cutoff,bound in [(h,124000),(2*h,62000),(F('1e-9'),7970)]:
    # Triangular determinant at epsilon. Both diagonals are larger than e.
    check('small second Majorana '+str(bound),e>0,e<=Q(cutoff),r>=0,r<=bound,
          (Q(d2**2)-e**2)*(Q(d3**2)-e**2)<=e**2*r**2)
    print('r2 floor GeV at eV',float(cutoff*10**9),
          '>',bound,' approx',float(((d2**2-cutoff**2)*(d3**2-cutoff**2))**.5/cutoff))
for da,db,bound in [(d2,d2,816000000),(d3,d3,18)]:
    check('other heavy '+str(bound),r>=0,r<=bound,Q((da**2-h**2)*(db**2-h**2))<=Q(h**2)*r**2)
check('weak active amplitude',a>=Q('.99'),a*Q(d2)<=Q(h))
print('weak combination max',float((h/d2)**2))
# ||D-P|| < .06, P real diagonal mass, max P >95, ||DD^T|| >=95²−.06² using max P >95.94.
check('independent identity even 1eV',a>=Q('.99'),r>=0,r<=2600000000,
      (95**2-Q('.06')**2)*a<=(117+r)*Q('1e-9'))
# Top entry of D is at least 95 in modulus. Orthogonal row components have squared sum < .06².
for label,I,U in [('box',F('1.3e9'),F('1.3e16')),('doublet central',F(173641923),F('2.56079503e16')),
                  ('gauge envelope incl spill',F('4.85e8'),F('1.23e16'))]:
    g=F('.57') if 'central' in label else F('.5')
    w2=F(2,9)*(I/g)**2
    print(label,'w^2/Planck, w^2/MU GeV, max cutoff r2 lock',*[float(w2/t) for t in (F('2.435e18'),U,124000)])
    assert w2/U<116 and w2/F('2.435e18')<F('.62')
    check(label+' exclusion',r>=124000,r<=Q(w2/U))
# Arbitrary spinor share of charged-vector mass, even at 1 eV.
assert 2*(F('1.3e9')/F('.5'))**2/F('1.3e16')<7970
# Number of nonzero light masses for a rank-one inverse spurion
i,j,k=z.Reals('s1 s2 s3')
check('both splittings with two zeros',i==0,j==0,k>=0,
      z.Or(z.And(j-i>=Q('7.154e-5'),k-i>=Q('.002434')),
           z.And(k-j>=Q('7.154e-5'),j-i>=Q('.002407'))))
check('singlet upper even for full rank',a>=Q('6e-6'),a*Q('2.435e18')<=117**2*10**9+2600000000*a)
print('singlet mass upper eV',117**2*1e9/(2.435e18-2.6e9))
print('indices and b0',[(n,str(F(152-n,6))) for n in [80,84,150]])
check('neutral charge',2*(3*a-3*b)==0,a!=b)
print('no conditional measure, no score')
for limit,r2 in [('6.8e-8',116),('1.2e-5',F('.62')),('3.4e-5',0)]:
    u=F(limit)
    assert u<d3 and (d2**2-u**2)*(d3**2-u**2)>u**2*r2**2
    print('third-lightest mass >',float(u*10**9),'eV for r2 <=',float(r2),'GeV')
# Full right-handed block must be nonsingular even for arbitrary independent orientation.
assert F('2.6e9')*h < F(95)**2
