from flint import arb as A,ctx
import z3 as z
ctx.prec=180
pi=A.pi()
V=pi/24
Z=A(19)/4
H=A(2)**66
kappa=1/(65*A(2).log())
base=16*A.const_catalan()/(pi**3*A(4).zeta())
C0=3/(2*pi*A.const_catalan())
eps=A('1e-7')
delta=A('.0001')
def out(*vals):
    print(*[x.str(10) if isinstance(x,A) else x for x in vals])
def cost(L,masked):
    if masked:
        # low suborder alone, global detector retention
        h=A('1e-14')
        lam=base*15/4
        R=A(196)/135
        hmax=A(2)
    else:
        h=A(1)
        lam=base*Z
        R=(A(7)/3+kappa*(A(1)/2-1/H))**2/Z
        hmax=H
    raw=C0*R*A(2).zeta()/A(3).zeta()
    def cv(T):
        d=A(3).zeta()*(3+(1+hmax**2*T**2/2).log())
        return 1/(h*lam*V*T**4)+(4*pi*raw+8*pi*R*d)/(lam*V*T**2)
    miss=19*cv(2*eps*L)
    err=52*cv(A('.119')*L)/delta**2
    out('L masked, anchor miss, bounding counts, total',L,masked,miss,err,miss+err)
    return miss+err
for L in (10**6,10**9,10**12,10**15,10**18,10**21):
    p=cost(L,False)
    if L==10**12:assert p<A('7.26e-6')
    r=cost(L,True)
assert p<A('.01') and r<A('.01')
def sq(a):return a*a
def count(t,x,loss):
    u=t+A(0,2*eps)
    exact=sq(u)-sq(x)
    assert exact>A('.119')**2
    return exact*((1+A(0,delta))*A(1-loss/2,loss/2)).sqrt()
def results(loss):
    ck=(count(A('.375'),A('.125'),loss)/count(A('.5'),A(0),loss)).sqrt()
    out('loss, clock, clock relative error',loss,ck,abs(ck*A(2).sqrt()-1).upper())
    assert abs(ck*A(2).sqrt()-1)<A('.05')
    assert abs(ck*A(2).sqrt()-1)<A(".00031")
    for v in [A(0),A('.8'),A('-.2'),A('-.8')]:
        T=A('1.2')
        a,b=A('.65'),A('.45')
        L=A('.35')
        X,Y=L+v/10,L-v/10
        f=count(T,A(0),loss)
        aa=count(a,X,loss); ua=aa/f
        bb=count(b,Y,loss); ub=bb/f
        da=(1+ua-count(T-a,X,loss)/f)/2
        db=(1+ub-count(T-b,Y,loss)/f)/2
        ra=sq(da)-ua
        rb=sq(db)-ub
        motion=sq(da-db)-count(a-b,X-Y,loss)/f
        arm=(2*ra+2*rb-motion).sqrt()/(da+db)
        # physical speed is nonnegative, intersect with unit ball first
        gap=aa-bb+count(T-b,Y,loss)-count(T-a,X,loss)
        s=1-4*f*count(a-b,X-Y,loss)/sq(gap)
        basebox=motion/sq(da-db)
        assert s.upper()>0
        hi=s.upper().sqrt()
        if v==0:out('prior static upper speed',basebox.upper().sqrt())
        lo=s.lower().sqrt() if s.lower()>0 else A(0)
        err=max(abs(hi-abs(v)).upper(),abs(lo-abs(v)).upper())
        rel=abs(arm*11/7-1).upper()
        diff=ra-rb
        direction=('inward' if diff<0 else 'outward' if diff>0 else 'unresolved')
        out('v arm rel speed_lower speed_upper abs_error direction',v,arm,rel,lo,hi,err,direction)
        assert rel<A('.05')
        assert err<A(".05") and rel<A(".00139")
        if v!=0:assert (diff*v)>0
for loss in [A(0),A('.001')]:results(loss)

# Same visible order for a transformed chart with a height-sensitive channel.
a=A(2)
p=A('1e-14')
hmax=2*(1+a*A('5.22'))**2
out('highest transformed height, minimum available probability',hmax,kappa/hmax**4)
assert hmax<H and p<kappa/hmax**4
def pos(t,x):
    # uncertainty in endpoint event, including transverse variation
    t=A(t)+A('.01')+A(0,eps)
    x=A(x)+A(0,eps)
    r2=x*x+A(0,eps**2)
    D=1+2*a*t+a*a*(t*t-r2)
    return (t+a*(t*t-r2))/D,x/D,D
def q(t,x):
    T,X,D=pos(t,x)
    return T,X
def interval(P,Q):
    t,x,_=P
    T,X,_=Q
    # absolute transverse displacement is at most 2 eps / min D
    return (T-t)**2-(X-x)*(X-x)+A(0,(3*eps)**2)
def rotor(g):
    O,F,B,C=g
    f=interval(O,F)
    u=interval(O,C)/f
    v=interval(O,B)/f
    p=(1+u-interval(C,F)/f)/2
    q=(1+v-interval(B,F)/f)/2
    m=(p-q)**2-interval(B,C)/f
    return (2*(p*p-u)+2*(q*q-v)-m).sqrt()/(p+q),m.sqrt()/(p-q)
clk=(interval(pos('0','0'),pos('.375','.125'))/interval(pos('0','0'),pos('.5','0'))).sqrt()
out('transformed clock and relative shift',clk,clk*A(2).sqrt()-1)
arm,speed=rotor([pos('4','0'),pos('5.2','0'),pos('4.45','.35'),pos('4.65','.35')])
out('transformed arm, relative shift, speed',arm,arm*11/7-1,speed)
assert abs(clk*A(2).sqrt()-1)>A('.05')
assert abs(arm*11/7-1)>A('.05')
assert speed>A('.05')
# exact null-coordinate geometry and ambiguity
u,v=z.Reals('u v')
s=z.Solver()
s.add(1+2*u>0,1+2*v>0,u>v,u/(1+2*u)<=v/(1+2*v))
print('reversal under conformal change',s.check())
assert s.check()==z.unsat
s=z.Solver()
x,y,d=z.Reals('x y d')
s.add(x==z.Q(45,100),y==z.Q(65,100),d==z.Q(35,100),
      (y-x)**2-4*d*d>0)
print('opposite-side static control with timelike motion',s.check())
assert s.check()==z.unsat
# Stronger adversary. Nonuniform observation at high heights.
p1,p2,det=z.Reals('p1 p2 det')
s=z.Solver()
s.add(p1>0,p1<=p2,p2<=1,det==p1/p2,z.Or(p2*det!=p1,det>1,det<0))
print('transformed thinning mismatch',s.check())
assert s.check()==z.unsat
