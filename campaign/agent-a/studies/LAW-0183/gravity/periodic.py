"""Normalized compact bulk. Endpoints below verified by Arb. Round outward in README."""
from flint import arb as R,ctx
ctx.prec=160
def fmt(*vals):
    assert all(x.rad()<R('1e-35') for x in vals)
    return ' '.join('%.10f'%float(x) for x in vals)
d=R('4.1')
g=d.log()+(1-16/(d*d)).log()/16
def ring(s):
    x=R(s)
    A=8*(x/2).asinh()
    c=(2*A.sinh()).log()
    h=(2*(A.cosh()-1)).log()
    j=(2*(A.cosh()+1)).log()
    return x,A,c,h,j
for mass in ['.0668','.10652']:
    x,A,c,h,j=ring(mass)
    b=1/(A.cosh()-1)
    a=4/(x*(4+x*x).sqrt())
    lo=12*a*(A/2).tanh()
    hi=12*a/(A/2).tanh()
    print('x',mass,'b, quadratic, 6h, curvature per face min/max, total M^2 magnitude min/max',
          fmt(b,4*R.pi()*(b+R('.04229090343')),6*h,lo/12,hi/12,lo,hi))
    # Pure gauge upper bound on F using independent cube currents
    top=6*c-4*g+(3*A).tanh().log()/2
    base=3*(c+h)-2*(d*d+4).log()
    four=base+3*(2*A).tanh().log()/4
    therm=base+c-h+(3*A/2).tanh().log()
    print('4^4 lower, thermodynamic lower, upper',fmt(four,therm,top))
    assert four<base<therm<top<0
    if mass=='.0668':
        assert four>R('-16.355') and therm>R('-14.765') and top<R('-8.779')
    else:
        dl=h-ring('.0668')[3]
        dj=j-ring('.0668')[4]
        assert dl>dj>0
        print('new minus old free-energy bounds per face',fmt(-dl,-dj),'per cell',fmt(-6*dl,-6*dj))
# Verify cube checkerboard face packing on finite torus for a slice
from itertools import product
for L in [4,6,8]:
    triples=list(product(range(L),repeat=3))
    faces=[(i,tuple((a[k]+step*(i==k))%L for k in range(3)))
           for a in triples if sum(a)%2==0 for i in range(3) for step in range(2)]
    assert len(faces)==len(set(faces))==3*L**3
print('cube packing passed')
