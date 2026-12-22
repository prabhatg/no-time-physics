"""Independent endpoint certificates and direction of the determinant gate."""
from fractions import Fraction as F
import z3 as z
from flint import arb as A,ctx
from statistics import NormalDist
ctx.prec=170
def certify(name,*constraints):
    q=z.SolverFor('QF_NRA')
    q.add(*constraints)
    a=q.check()
    print(name,a)
    assert a==z.unsat
def Q(x):
    v=F(x)
    return z.Q(v.numerator,v.denominator)
def ab(x):
    v=F(x)
    return A(v.numerator)/v.denominator
def n(x):return x.str(9,radius=False)
x,y,u,p,q=z.Reals("x y u p q")
certify('Gram half',p>=0,q>=0,u>=0,2*(u*(p+q)-p*p-q*q)>u*u)
certify('AMGM2',x>=0,y>=0,x+y<=u,4*x*y>u*u)
certify('AMGM3',x>=0,y>=0,u>=0,27*x*y*u>(x+y+u)**3)
D2=(96*F('.229')*F('.00003482'))**2
L=A(5200000000).log()
coef=4/(16*A.pi()**2)**2
V=2600000000
print('det floor GeV6',float(D2),'L upper',n(L))
for k,mass,t,cap,floor in [('unit',V,0,'.005403','.497'),
                 ('combined',9217000000,2,'.005888','.1325')]:
    assert mass>=V
    if t:assert ab(mass)**2>4*A.pi()*V**2
    b=coef*(L+t)
    w=3*((2*b).exp()-1)/4
    assert w<ab(cap)
    maxprod=(mass+117)*(F(cap)*mass/2+117)**2
    assert maxprod*(F(floor)/3000000000)**3<D2
    certify(k+' sum',x>=0,y>=0,u>=0,x+y<=Q(cap)*mass,u<=Q(floor)/3000000000,
            (mass+117)*(x+117)*(y+117)*u**3>=Q(D2))
    # Reverse the gate at the original sum. Upper bound on growth cannot reach required tail.
    needed=2*((ab(D2)/(ab('.0642e-9')/3)**3/(mass+117)).sqrt()-117)/mass
    budget=((1+4*needed/3).log()/2/b)**(A(1)/4)
    print(k,'tail ceiling',n(w),'required ratio',n(needed),
          'required sqrt(S) at same spread and length',n(budget))
    print('required extra tail GeV',n((needed-w)*mass),
          'sum floor eV',n((ab(D2)/ab(maxprod)).root(3)*3000000000))
    # Present exact status of the deliberately looser screen
    print('rotating product test alone rules out 1 eV each',maxprod*F('1e-27')<D2)
# Fixed leading term itself, rather than its cross-only exponential.
s=coef*(L+2)
a=ab('.671')**2
b=ab('.0153')**2
Z=s*(a+b)**2
# First order rank-one and rank-two approximants, renormalize the leading singular value.
for label,first,second in [('linear',Z/(2*(1-Z)),s*(2*a*b+b*b)/(1-Z)),
        ('cross',((2*Z).exp()-1)/4,Z.exp()*(s*(2*a*b+b*b)+Z.exp()-1-Z))]:
    # For the linear r2 bound the trailing projection alone is insufficient: include rank completion.
    if label=='linear':
        first+=Z**2/(1-Z)**2
    upper=(mass+117)*(mass*first+117)*(mass*second+117)
    largest=(ab(D2)/upper).root(3)*10**9
    assert largest>ab('1.178')
    print(label,'upper r2 r3 GeV',n(mass*first),n(mass*second),'m4 floor eV',n(largest))
# If three eV-scale states meet oscillation limits, can beta endpoint see less?
certify('JUNO + beta kinematics',x>=Q('1.178')**2,y>=x-Q('.0027'),u>=Q('.99')*y,u<=Q('1.17')**2)
# Relax orientation completely on the inherited charged rows
for label,dc in [('4',('.00076298','.35127','103.19')),('8',('.00064017','.35098','103.19'))]:
    r=A('513974357')/ab('.57')
    det=ab(dc[0])*ab(dc[1])*ab(dc[2])
    print('any orientation row',label,'sum lower eV unit and enhanced',
          *[n(3*10**9*(det**2).root(3)/(r*c+117)) for c in (1,ab('3.545'))])
N=NormalDist()
for delta in [.1325-.0642,.497-.0642,.1284-.0642]:
    print('design delta',round(delta,6),'SD90',round(delta/(N.inv_cdf(.95)+N.inv_cdf(.9)),6),
          'power at .02 eV',round(N.cdf(delta/.02-N.inv_cdf(.95)),7))
# One-loop anisotropic right-leg diagnostic, universal factors removed
for f in (A(1),A('3.545')):
    print('one-loop condition upper for trajectory ||f|| <=',n(f),n((2*L*(1+3*f*f/4)/(16*A.pi()**2)).exp()))
