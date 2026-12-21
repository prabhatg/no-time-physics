"""Frozen vs mobile shunt. Exact checks and interval scales."""
from pathlib import Path
from hashlib import sha256
import sympy as s
from flint import arb as R, ctx
ctx.prec=256
print('plan',sha256(Path(__file__).with_name('populationplan.md').read_bytes()).hexdigest())
def eq(u,v):
    assert s.simplify(u-v)==0
def show(name,*xs):
    print(name,*(x.str(14) if isinstance(x,R) else x for x in xs))
A,B,t=s.symbols('A B t',positive=True)
r2=(1/(A*B))**2/((t/A+1/A**2)*(t/B+1/B**2))
eq(r2,1/((1+t*A)*(1+t*B)))
alias=s.diag(A,B)+s.ones(2)/t
eq(r2,alias[0,1]**2/(alias[0,0]*alias[1,1]))
k4=s.simplify((3*(t/A)**2+6*t/A**3+1/A**4)/(t/A+1/A**2)**2-3)
kappa=k4.subs({A:s.Rational(7,3),t:7})
z=alias.inv()[0,1].subs({A:s.Rational(7,3),B:s.Rational(7,3),t:7})
eq(z,-s.Rational(9,385));eq(kappa,-s.Rational(9,1352))
print("0376 inferred cross, excess",z,kappa)
C,h,j=s.symbols('C h j',real=True)
d=s.Matrix([h,j])
K=s.Matrix([[A,C],[C,B]])
J=K+d*d.T
W=J.row_join(-d).col_join((-d.T).row_join(s.eye(1)))
# Exact inverse avoids expression swell.
U=K.inv()
P=U.row_join(U*d).col_join((d.T*U).row_join(s.eye(1)+d.T*U*d))
assert (W*P-s.eye(3)).applyfunc(s.factor)==s.zeros(3)
assert (U-J.inv()-U*d*d.T*U/(1+(d.T*U*d)[0])).applyfunc(s.factor)==s.zeros(2)
print("full joint Gaussian identity, variance decomposition passed")
D=s.Matrix([[49,-4*s.sqrt(45)],[-4*s.sqrt(45),16]])
assert D.eigenvals()=={1:1,64:1}
L=(64*s.eye(2)-D)/63
H=s.eye(2)-L
assert D*L==L and D*H==64*H and L*H==s.zeros(2)
lo,hi=L[0,0],H[0,0]
print("relative modes (squared frequencies) and port weights",1,64,lo,hi)
T=2*s.pi
def modes(frozen):
    return [(7,s.Integer(1))] if frozen else [(1,lo),(8,hi)]
def response(frozen,fn,sign=-1):
    return s.simplify((fn(2)+sign*sum(w*fn(n) for n,w in modes(frozen)))/2)
def stat(n):return s.S.One/n**2
for frozen in (True,False):
    step=response(frozen,lambda n:(1-s.cos(n*T))/n**2)
    ramp=response(frozen,lambda n:(1-s.sin(n*T)/(n*T))/n**2)
    work=response(frozen,stat,1)/2
    half=response(frozen,lambda n:(1-s.cos(n*s.pi))/n**2)
    # C21(lag) = C21(0) minus step in thermal units.
    eq(step,0);eq(ramp,s.Rational(45,392) if frozen else 0)
    eq(-half,s.Rational(1,49) if frozen else s.Rational(5,21))
    # Each mode starts at zero mean relative to its zero-drive equilibrium.
    # Compare integral of ramp times velocity with energy in static distortion.
    time=s.symbols('u',real=True)
    w=lambda n:s.integrate(time*(1-s.cos(n*time))/(T*n)**2,(time,0,T))
    eq(response(frozen,w,1),work)
    print("frozen",frozen,"step, ramp, work, half cross per T",step,ramp,work,-half)
    err=response(frozen,stat,1)/99
    assert err<s.Rational(26,10000)
    print("1% timing bound",err)
om=R(10000); lp=R('.01'); V=R('.001')
cp=1/(4*lp*om**2)
cc=2/(45*lp*om**2)
ls=lp*45/32
assert (1/(ls*cc*om**2)).contains(16)
energy=V**2/(lp*om**2)
show("Cp F, Cc F, Ls H, time s, energy scale J",cp,cc,ls,2*R.pi()/om,energy)
show("thermal rms V, ideal frozen V, timing upper V",(R('1.380649e-23')*300/cp).sqrt(),4*V*45/392,4*V/(4*99))
# Exploratory load losses. Same R/L on each inductive path.
def resp(n,g,t):
    u=(n*n-g*g/4).sqrt()
    a=g/(n*n*t)
    return (1-a+(-g*t/2).exp()*(a*(u*t).cos()+(g*g/(2*n*n)-1)*(u*t).sin()/(u*t)))/(n*n)
for g in [R(0),R('.02'),R('.2')]:
    c,a,b,f=[resp(n,g,2*R.pi()/1) for n in (2,1,8,7)]
    vf,vm=2*V*(c-f),2*V*(c-(5*a+16*b)/21)
    if g.is_zero():
        assert (vf-4*V*45/392).contains(0) and vm.contains(0)
    show("loss gamma, R port and shunt ohm, frozen and mobile V",g,g*lp*om,g*ls*om,vf,vm)
print("all checks passed")
