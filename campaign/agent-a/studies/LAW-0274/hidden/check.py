"""No-scale test, reduced Planck units except for explicit Arb scales."""
import sympy as s
import z3 as z
from flint import arb as A,ctx

# A complex test direction, replacing H_i,H_barj by independent nonzero symbols.
# Conditional metric inverse identity, no simplifying real section.
t,B,C,L,W,V,p,b=s.symbols('t B C L W V p b',nonzero=True)
G=s.Matrix([[3/t**2,C/t**2],[B/t**2,L/t+B*C/(3*t**2)]])
D=s.Matrix([3*W/t,p+B*W/t])
Db=s.Matrix([[3*V/t,b+C*V/t]])
assert s.simplify((Db*G.inv()*D)[0]-3*W*V-t*b*p/L)==0
assert s.simplify(G.det()-3*L/t**3)==0
assert s.simplify((G.inv()*D)[0]-t*(W-C*p/(3*L)))==0
print('complex Schur test and auxiliary passed')

# Transform Q and X, then extract mixed Taylor coefficients with no series assumptions.
y,h,q,x,a=s.symbols('y h q x a')
r=(1-y)*(1-h)
H=q*r+(1+a*q*r)*x*r
K=-3*s.log(1-y-h-H/3)-3*(y+h)
def coef(*args):
    return s.simplify(K.diff(*args).subs({y:0,h:0,q:0,x:0}))
assert coef(y)==coef(y,q)==coef(y,x)==0
assert coef(y,h)==3 and coef(x)==coef(q)==1
assert coef(y,h,q)==1 and coef(x,q)==a+s.Rational(1,3)
coeffs=[s.diff(s.exp(3*y)*(1-y)**n,y).subs(y,0) for n in range(4)]
assert coeffs==[3,2,1,0]
print('normal K c d, W factors for degrees 0-3',coef(y,h,q)/3,coef(x,q),coeffs)

# Q dependence of pure stabilizer energy at X=0
eps=s.Symbol('eps')
zeta=(1-q/3)**(-2)
def energy(Z):return 1/((1-q/3)**2*Z)
assert s.factor(energy(zeta))==1
assert energy(1+a*q).diff(q).subs(q,0)==s.Rational(2,3)-a
assert s.simplify(energy(zeta*(1+eps*q*q)).diff(q,2).subs(q,0)/2+eps)==0
print('special flat channel, rival quartic -eps')

# Independent Hessian extraction from reduced bosonic potential at q=0.
# u is dimensionless. Take cold scale f as one in reduced Planck units for
# this algebra only, retaining canonical b,p fluctuations and G² factor R.
u,b,p,X,Y,k,R,w=s.symbols('u b p X Y k R w',real=True)
S=(u+b+s.I*p)/2; T=(u-b+s.I*p)/2
F=R*(1-(4*S*T)**2)
def norm(v):return v*s.conjugate(v)
chi=X+s.I*Y
F0=F.subs({p:0,b:0})
g=-4*R*u**3
Zx=1-4*k*norm(chi)
t=1-(norm(chi)-k*norm(chi)**2)/3
# S,T F derivatives and W can be evaluated at zero displacement inside
# order derivatives here because the quantities squared vanish there.
pot=s.exp(b*b+p*p)*(norm(F)/(t**2*Zx)+
    (norm(g*chi+w*(b-s.I*p))+norm(g*chi+w*(-b-s.I*p)))/t**3)
def mass(j,l):return s.factor(pot.diff(j,l).subs({b:0,p:0,X:0,Y:0}))
A0=2*F0**2+8*R**2*u**2*(3+u**4)
D0=(s.Rational(2,3)+4*k)*F0**2
assert s.simplify(mass(b,b)-2*F0**2-4*w*w-8*R**2*u**2*(1-u**4))==0
assert s.simplify(mass(p,p)-A0-4*w*w)==0
assert s.simplify(mass(Y,Y)/2-2*g*g-D0)==0
assert s.simplify(mass(p,Y)+4*g*w)==0
assert mass(b,p)==mass(b,Y)==mass(p,X)==mass(b,X)==0
print('transverse Hessian, real and imaginary stabilizer controls passed')

def test(tag,goal,*conds):
    solver=z.Solver()
    solver.add(*conds)
    ans=solver.check()
    assert ans==goal
    print(tag,ans)
a,c,d,r,v,w,F,e,j,k,t,Z=z.Reals('a c d r v w F e j k t Z')
base=[3*c==1,3*d==1+3*a,r==1,v==1,w>0,F>0]
test('canonical_four',z.unsat,*base,a==0,(1-d)*F*F==0)
test('slope_unique',z.unsat,*base,(1-d)*F*F==0,3*a!=2)
test('slope_match',z.sat,*base,(1-d)*F*F==0)
test('hidden_quartic',z.sat,*base,3*a==2,e==1,F==1,j==-e*F*F,j<0)
test('all_Q',z.unsat,t>0,Z>0,F>0,F*F==F*F*t*t*Z,t*t*Z!=1)
test('nilpotent_zero',z.sat,w==1,t>0,j==-3*w,t*(w+j/3)==0)
test('degenerate_imaginary',z.unsat,e>0,k>=0,2*j*j+k>0,
     (e+4*w*w)*(2*j*j+k)<=8*j*j*w*w)
ctx.prec=160
def row(tag,*nums):print(tag,*(n.str(12) for n in nums))
M=A('2.435e18'); G=A('1555848.307'); f=(A('.938272')*M).sqrt()
m=A(32).sqrt()*G**2/f; H=G**2/(A(3).sqrt()*M)
r=A('.5').sqrt()
wcrit=m*(r*(1+r).sqrt()).sqrt()/4
wlo=(wcrit**2-G**4/(4*M**2)).sqrt()
row('H_GeV m_GeV half_upper_turn_wcrit upper_bracket width_threshold',H,m,wlo,wcrit,m/4)
assert wcrit<m/4 and wlo>A(2100)
row('canonical_dm2/H2 quartic_scale',A(2),(G/M)**4)
for w in [H,A(3000)]:
    row('w_GeV 6w/100TeV',w,6*w/100000)
# Exploratory projective-disk check after scoring. Independent barred labels.
z0,zb,j,jb=s.symbols('z0 zb j jb')
D=1-z0*zb
Dp=1-(z0+j)*(zb+jb)/((1+jb*z0)*(1+j*zb))
J=(1+jb*z0)*(1+j*zb)/(1-j*jb)
assert s.factor(Dp*J-D)==0
assert s.factor(1/(Dp**3*J**3)-1/D**3)==0
assert s.factor(1/(Dp*J**3)-1/D)!=0
print('restricted disk transformation and canonical counterexample passed')
for w in [H,A(3000)]:
    eta=2*A(280000)/(A(3).sqrt()*w)
    row('w_GeV eta_min M/eta_GeV',w,eta,M/eta)
