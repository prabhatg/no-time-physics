from flint import arb as A, ctx
import sympy as s
import z3
ctx.prec=216
def show(*vals):
    print(*[v.str(12) if isinstance(v,A) else v for v in vals])
def reject(name,*hyp):
    q=z3.Solver()
    q.add(*hyp)
    val=q.check()
    print(name,val)
    assert val==z3.unsat
# Squared operators and ghost traces
i=s.I
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-i],[i,0]])
Z=s.diag(1,-1)
assert i*(X*Y)==-Z
assert (2*i*s.Matrix([[0,1],[-1,0]])).eigenvals()=={2:1,-2:1}
k,d=s.symbols('k d',real=True)
assert ((d*X+k*Z)**2)==(d**2+k**2)*s.eye(2)
x,z=s.symbols('x z')
H=x/s.sinh(x)*s.cosh(k*x)*s.exp(-z*(s.coth(x)-1/x)/4)
S=s.series(H,x,0,4).removeO().expand()
co=k**2/2-s.Rational(1,6)
m=z/12
assert s.simplify(S-1+m*x-(co+m**2/2)*x**2-(z/180-m*co-m**3/6)*x**3)==0
print('paired interior generator through cubic',S)
charges=[1,-1,0]
ad=[a-b for a in charges for b in charges if a!=b]+[0,0]
assert sum(t**2 for t in ad)==12 and sum(t**2 for t in charges)==2
print('Cartan fundamental and adjoint',charges,ad)
base=60*A.const_catalan()/(A.pi()**3*A(4).zeta())
c=3/(2*A.pi()*A.const_catalan())*196/135
w=1/(2*A.pi()*c)
raw=c*A(2).zeta()/A(3).zeta()
T=A(1)/5
delta=A(1)/25
R=2*delta
zmax=R**2
amax=T**2
amin=(T-delta)**2-zmax
m=zmax/12
V=delta*4*A.pi()*R**3/3
K=1+2*A.pi()*raw*delta**2
W=w*T**2/2*A('1.5').zeta()/A(3).zeta()
inv=1/(2-A(1).sinh())
der=inv*(A(1).cosh()-A(1).sinh())
show('sigma minimum, maximum, aperture volume, K, direct power',amin,amax,V,K,W)
assert 4*T**2 < A(1)/2
# Worst positive bound on the real triangle phase loss /3
pulse=T**4/24
shot=A(1)/600
worst=A(0)
for g in [0,1,2]:
    goal=A(1)/3-g*g
    h3=zmax/180+m*abs(goal)/2+m**3/6
    y=amax/4
    err=inv*(zmax*der/4).exp()*A(g).cosh()*y**3/6/(1-y/4)*8/amax
    full=m**2+h3*amax/4+err
    bias=full+pulse+m**2
    assert bias<shot
    # At most one direct null arrow by small T. E of direct weight squared is W.
    stat=2*K*((g**2+m**2)**2+(8/(3*amin))**2*W)/(base*V/8)
    assert stat>0
    worst=max(stat,worst)
    show('k, slope target, heat error, order vs exact, second power',g,goal,full,bias,stat)
    assert shot+bias<abs(goal)/100
trials=60*worst/shot**2
show('95 percent joint gate sufficient shots',trials)
n=10**(int(float(trials.log()/A(10).log()))+1)
assert trials<n
print('ceil sufficient power of ten',n)
for origin,fresh in [(1,2),(2,1)]:
    direct_power=w*A(origin)**A('1.5')*T**2/2
    stat=2*K*((4+m**2)**2+(8/(3*amin))**2*direct_power)/(base*V/fresh**3)
    need=60*stat/shot**2
    show('origin,fresh,joint sufficient shots',origin,fresh,need)
    assert need<n
# Noncommuting Dirac and Cartan coefficients
for y in [A('.04'),A(1),A(4),A(40)]:
    Vn=(1+(-y).exp())/2 + y.sqrt()*A.pi().sqrt()/4*y.sqrt().erf()
    Vc=y/2*(1+(-y).exp())/(1-(-y).exp())
    show('y, noncommuting Dirac, Cartan, excess',y,Vn,Vc,Vc-Vn)
    assert Vn<Vc
K,L,D=z3.Reals('K L D')
reject('gauge longitudinal residual',L!=0,K!=2,(2-K)*L==0)
reject('statistics swap',K==1,1-3*K*K>=0)
reject('noncanonical vector moment',K>=0,K*K<=z3.Q(1,3),1-3*K*K<0)
reject('lowest vector energy',L>0,D>=0,D<L,D+L-2*L>=0)
reject('adjoint two thirds',12*L==8*L*z3.Q(2,3), L!=0)
reject('ghost normalization',K==2,1-3*K*K+1==-11)
