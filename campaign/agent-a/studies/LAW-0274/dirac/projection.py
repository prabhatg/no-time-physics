"""Exact dual constraints. sfermion ordering Q U D L E H h, U(1) in SU(5) normalization."""
from fractions import Fraction as F
from flint import arb as A,ctx
import z3 as z
ctx.prec=210
Z=A('91.19');twopi=2*A.pi()
T=(A('2.435e18')/Z).log()
def vec(s):return [F(x) for x in s.split()]
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def ball(x):return A(x.numerator)/x.denominator
def row(k,*v):print(k,*(x.str(11) if isinstance(x,A) else x for x in v))
d=list(map(vec,['1/10 3/2 1','4/5 0 1/2','1/5 0 1/2','3/10 1/2 0','3/5 0 0','1/10 1/6 0','2/5 2/3 0']))
adj=list(map(vec,['0 8/3 0','0 0 4','0 1/3 0','0 1/3 0','0 0 1/2','0 0 1/2']))
extra=list(map(vec,['2/5 0 1','16/5 0 2','2/5 6 4','3/5 1 0']))
sm=vec('41/10 -19/6 -7')
full=[a+sum(v) for a,v in zip(sm,zip(*(d+adj+extra)),strict=True)]
assert full==vec('56/5 10 7')
x=vec('59 29.57 8.47');dx=vec('.05 .05 .10')
def solve(name,result,*terms):
    s=z.Solver()
    s.add(*terms)
    r=s.check()
    print(name,r)
    assert r==result
for fixed,pattern,w,Fc,Hc,tcoeff in [
    (1,0,[-45,27,62],320,0,0),(1,1,[-55,33,58],400,40,0),
    (0,0,[-10,6,16],80,0,26),(0,1,[-10,6,16],100,10,6)]:
    # Pattern: M_R=2g, M_I=g or vice versa. When clipped at meeting, logs decrease.
    def coeff(ds):return [dot(w,c) for c in ds]
    v=coeff(extra)
    scale=F(1) if fixed else F(2,3)
    q=ball(dot(w,x))+ball(scale)*sum(ball(a)*(A(b)/Z).log() for a,b in zip(v,[100000,100000,30000,1100]))/twopi
    err=ball(dot(list(map(abs,w)),dx))
    cf=coeff(d)+([] if fixed else [a/3 for a in v])
    xx=coeff(adj)
    assert all(a>=0 for a in xx)
    assert sum(xx[:2] if not pattern else xx)==Fc
    assert (xx[2]+xx[4] if pattern else 0)==Hc
    assert sum(max(0,a) for a in cf)-dot(w,full)+(0 if pattern else sum(xx[2:]))==tcoeff
    # Lower: sum(w)*x3 - (w1+w2)*gap.
    lower=sum(w)*5+F(w[0]+w[1],4)
    assert w[0]+w[1]<0 and sum(w)>0
    name=('fixed' if fixed else 'mobile')+('_21' if pattern else '_any')
    row(name+' w slope lower',*w,dot(w,full),lower)
    row('sm exotic adj',*cf,*xx)
    for dd in [A(0),err]:
        h=((ball(lower)-q-dd)*twopi-Hc*A(2).log()-tcoeff*T)/Fc
        lim=Z*h.exp()
        assert lim > (A('1e11') if fixed else A('1e5'))
        row('q error lower_mass_GeV',q,dd,lim)
    # Logs normalized by 2 pi. h maximum Dirac, t crossing, L log(2)/(2 pi).
    x1,x3,q0,h,t,L=z.Reals('x1 x3 base h t L')
    u=z.Reals(' '.join('u%d'%j for j in range(len(cf))))
    a=z.Reals('w g wr wi gr gi')
    def exact(v):return z.RealVal(str(v))
    terms=[x3>5,x3-x1>z.RealVal('-1/4'),t>0,h>=0,L>0,a[0]<=h,a[1]<=h]
    for b in u+a:terms.extend([b>=0,b<=t])
    if pattern:terms.extend([a[2]<=a[0]+L,a[3]==a[0],a[4]<=a[1]+L,a[5]==a[1]])
    proj=q0-exact(dot(w,full))*t+dot(list(map(exact,cf)),u)+dot(list(map(exact,xx)),a)
    terms.append((w[0]+w[1])*x1+w[2]*x3==proj)
    solve(name,z.unsat,*terms,q0+tcoeff*t+Fc*h+Hc*L<=exact(lower))
r,m,J,B=z.Reals('r m J B')
solve('positive_D',z.unsat,r>0,m>0,r>=4*m,r==m)
solve('quartic_repair',z.sat,m>0,r==m,J==3,(1+J)*r-4*m>=0)
solve('imaginary_mass_swap',z.unsat,m>0,r==m,B==4*m,
      z.Or(r+B!=5*m,r*B!=4*m*m))
report=12*A(30000)**2*2/(8*A.pi()**2)
for mass in [A('1e5'),A('1e8'),A('1e11')]:
    a=3*mass**2*A(4).log()/(4*60*A.pi())
    row('Q G threshold_floor_GeV2 slope_over_R',mass,a,a*report/A('19817.32'))
s=z.Real('imaginary')
solve('supertrace_D_imaginary',z.unsat,m>0,s>0,r>=4*m,r+s==4*m)
solve('supertrace_massless_boundary',z.sat,m>0,s==0,r>=4*m,r+s==4*m)
# Fixed-threshold exact crossing with Dirac M_D=mu/2 and compensated scalar masses.
from flint import arb_mat
b=vec('8.7 23/6 0')
h=vec('1.4 0 .5') # U_s and E_s
ad=vec('0 3 4.5')
lag=[(A(i)/Z).log() for i in [100000,100000,30000,1100]]
rhs=[twopi*ball(x[i])+dot(list(map(ball,col)),lag)-ball(ad[i])*A(2).log()
     for i,col in enumerate(zip(*extra))]
matrix=arb_mat([[ball(v),ball(j),A(1)] for v,j in zip(b,h)])
sol=matrix.solve(arb_mat([[u] for u in rhs]))
t,s,xx=[sol[i,0] for i in range(3)]
mu=Z*t.exp()
m0=mu*(-s).exp()
inverse=xx/twopi
assert t<T and mu**2>A('1e31') and m0>100000 and m0*2<mu and inverse>5
row('compensated mu Dirac U_E x',mu,mu/2,m0,inverse)
