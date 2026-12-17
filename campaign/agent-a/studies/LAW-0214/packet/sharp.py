from flint import arb as A,ctx
import z3 as z
ctx.prec=320
pi=A.pi()
I=pi*pi/2
theta=pi-2*(A(1)/2).atan()
J=(pi*pi-theta**2)/2
D=1+I/2
H=A(5)/2*(1+theta*theta.sin()+theta.cos()-A(3)/5*J)
fa=1+D/I
fb=(2*J-(D-H)/4)/I
for eta in ['.01','.008']:
 c=pi/(4*A('137.036')*A(eta))
 a=c*fa;b=c*fb
 t=b+(a*a-b*b)/2
 print('eta,a,b,exact homogeneous supremum',eta,*(x.str(14) for x in (a,b,t)))
 assert 0<b<1
 if eta=='.01':assert t<A('.864')
 else:assert t>1
# Z3 necessary bare-fraction condition within the region b<1
x=fb*pi/(4*A('137.036'))
y=((fa**2-fb**2)/2)*(pi/(4*A('137.036')))**2
e=(x+(x*x+4*y).sqrt())/2
assert 0<x<e
print('critical eta',e.str(14))
a,b,r,s=z.Reals('a b r s')
S=z.Solver()
S.add(a>=r,r>=0,b>=s,s>=0,b<1,s+(r*r-s*s)/2>b+(a*a-b*b)/2)
print('homogeneous excess', S.check())
assert S.check()==z.unsat
# Add a two-dimensional block with the tree norms smaller than the UV ones.
# A=diag(.9,0), B=diag(.5,0), G=diag(-.2,0)+skew(d)
# T=B-sym((A+B)G)=[[.78,.7d],[.7d,0]]
d=z.Real('d')
S=z.Solver()
S.add(d>=0,d<=1, z.Q(78,100)*4+z.Q(7,10)*d*4>5)
print('finite excess in auxiliary block',S.check())
assert S.check()==z.sat
w=S.model()[d]
print('skew witness',w)
for k,answer in [(0,z.unsat),(1,z.sat)]:
 T=z.Solver()
 T.add(r*r+s*s==1,z.Q(78,100)*r*r+z.Q(14,10)*k*r*s>1)
 print('auxiliary skew',k,T.check())
 assert T.check()==answer
