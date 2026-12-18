from flint import arb as A,ctx
import z3 as z
ctx.prec=144
pi=A.pi()
def out(name,*xs):
    print(name,*(x.str(12) if isinstance(x,A) else x for x in xs))
def twist(a,w,J):
    c=(pi*w/(2*J)).cos()
    d=a+1
    return ((d*d+2-2*d*c)/(2*(d-c))).acosh()
a=A(5)/4
T=A(96)
e,g,t=a.log(),(a+2).log(),twist(a,1,16)
H,B,F=[T*f/pi for f in (e,g,t)]
out('turns H B F',H,B,F)
eps=A(1)/500
def ratio(x): return (x+2).log()/x.log()
def invert(r):
    lo,hi=A('1.1').mid(),A('1.5').mid()
    assert ratio(lo)>r and ratio(hi)<r
    for _ in range(62):
        mid=(lo+hi)/2
        if ratio(mid)>r: lo=mid
        else:
            assert ratio(mid)<r
            hi=mid
    return lo.union(hi)
aa=invert((B+eps)/(H-eps)).union(invert((B-eps)/(H+eps)))
TT=pi*(H-eps).union(H+eps)/aa.log()
out('m T outer',aa-1,TT)
# a and T are correlated. Compute T using the longer arm.
TT=pi*(B-eps).union(B+eps)/(aa+2).log()
out('T longer arm',TT)
assert TT>A('95.9') and TT<A('96.1')
d=aa+1
C=(pi*(F-eps).union(F+eps)/TT).cosh()
# 1-c = [2a C − a² − 1]/[2(d−C)].
w=(2*aa*(C-1)-(aa-1)**2)/(2*(d-C))
J=pi/(2*(1-w).acos())
out('ruler J outer',J)
assert J>15 and J<17
delta=(twist(a,2,16)-twist(a,6,80))*T/pi
out('extra twist difference',delta)
assert delta>eps
# Candidate search via floats. Confirm the modular residual using only Arb.
s=[float(f/pi) for f in (e,g,t)]
for k in range(1,10**6-95):
    if all(abs(k*v-round(k*v))<.002 for v in s[:2]):
        q=[A(k)*f/pi-round(k*v) for f,v in zip((e,g,t),s)]
        if all(abs(v)<eps for v in q[:2]):
            out('first found integer wrapped-clock rival, residuals H B F',k+96,*q)
            break
else: raise AssertionError()
for k in range(1,10000000):
    if all(abs(k*v/s[0]-round(k*v/s[0]))<.002 for v in s[1:]):
        dt=pi*k/e
        q=[dt*f/pi-round(k*v/s[0]) for f,v in zip((e,g,t),s)]
        if all(abs(v)<eps for v in q):
            out('continuous wrapped rival, residuals H B F',dt+T,*q)
            break
else: raise AssertionError()
beta=A(2)
u=A(-48)
for label,f in zip(('rest','edge'),(e,g)):
    logratio=2*f*beta
    out(label,'p_exc/p_ground, modular turns',(-logratio).exp(),-u*logratio/(2*pi))
    assert abs(-u*logratio/(2*pi)-T*f/pi)<A('1e-25')
out('double H, same beta*H, phase difference at T=96 in turns',H)
def check(name,vars,conditions,expected):
    s=z.Solver()
    s.add(*conditions)
    r=s.check()
    assert r==expected
    print(name,*([str(s.model().eval(v)) for v in vars] if r==z.sat else []),r)
j,n=z.Ints("j n")
check('unique length',[],[j>15,j<17,j!=16],z.unsat)
check('unknown winding',[j,n],[n>0,n<=1,j==16*(1+4*n)],z.sat)
check('second twist veto',[],[n>0,j==16*(1+4*n),2*j==16*(2+4*n)],z.unsat)
b,h=z.Reals('beta gap')
check('thermal alias',[b,h],[b>0,h>0,b*h==2,b==1,h!=1],z.sat)
check('known gap',[],[b>0,h==1,b*h==2,b!=2],z.unsat)
dt=pi*92119/e
q=[dt*f/pi-round(float(dt*f/pi)) for f in (e,g,t)]
out('tighter wrapped rival, residuals H B F',dt+T,*q)
assert all(abs(v)<eps/2 for v in q)
X,Y=[-((-2*beta*f).exp()*A('1 +/- .001')).log() for f in (e,g)]
ab=invert((Y/X).upper()).union(invert((Y/X).lower()))
bobs=Y/(2*(ab+2).log())
out('Gibbs population inversion m beta',ab-1,bobs)
assert abs(ab-a)<A('.001') and abs(bobs-beta)<A('.01')
