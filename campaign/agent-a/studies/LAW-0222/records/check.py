"""LAW-0222. Reuses the count readouts and transformed coordinates of LAW-0220."""
from flint import arb as A,ctx
import z3 as z
ctx.prec=180
V=A.pi()/24
eps=A('1e-7')
delta=A('.0001')
def out(*vals):
    print(*[x.str(10) if isinstance(x,A) else x for x in vals])

def certify(label, failure):
    s=z.SolverFor('QF_NRA')
    s.add(failure)
    res=s.check()
    print(label,res)
    assert res==z.unsat
u,v=z.Reals('u v')
certify('reversal in future null coordinate',
        z.And(u>v,v>=0,u*(1+2*v)<=v*(1+2*u)))
t,x,y,r,T,X,Y,R=z.Reals('t x y r T X Y R')
q=t*t-x*x-y*y-r*r
Q=T*T-X*X-Y*Y-R*R
d=1+4*t+4*q
D=1+4*T+4*Q
chord=(t-T)**2-(x-X)**2-(y-Y)**2-(r-R)**2
certify('four-dimensional chord violation',
    ((t+2*q)*D-(T+2*Q)*d)**2-(x*D-X*d)**2-(y*D-Y*d)**2-(r*D-R*d)**2!=chord*d*D)
certify('tagged thinning invalid',
        z.And(t>=0,t<=z.Q(522,100),q>=0,z.Or(d<1,d**4>(1+2*z.Q(522,100))**8)))
certify('nontrivial idempotent Palm probability',z.And(u>0,u<1,u==u**2))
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
    assert abs(ck*A(2).sqrt()-1)<A(".000052")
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
        assert err<A(".01774") and rel<A(".000234")
        if v!=0:assert (diff*v)>0
results(A(0))
a=A(2)
tagrate=(1+a*A('5.22'))**(-8)
out('tagged constant survival',tagrate)
for p in [A(1),A('.01'),A('1e-8'),tagrate]:
    for L in (10**4,10**6,10**8,10**9,10**10,10**12):
        # Cap exponent at 100 for portable, conservative bounds.
        def tail(x):
            return (-A(100) if x>100 else -x).exp()
        m=19*tail(p*V*(2*eps*L)**4)
        e=104*tail(p*V*(A('.119')*L)**4*delta**2/3)
        out('intensity L miss count sum pass_99pct',p,L,m,e,m+e,m+e<A('.01'))
    assert m+e<A('.01')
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

# Single-apex addendum. x ↦ −Q x/q with q=x·x.
import sympy as sy
s,w=sy.symbols('s w',positive=True)
volume=sy.pi*(w**6/(12*s**2)-w**4*sy.log(w/s)/2+w**4/8-w**2*s**2/4+s**4/24)
assert sy.simplify(volume.subs(w,s))==0
assert sy.simplify(sy.diff(volume,w)-sy.pi*w**3*((w/s)**2/2-(s/w)**2/2-2*sy.log(w/s)))==0
assert sy.limit(volume/w**6,w,sy.oo)==sy.pi/(12*s**2)
print('successor volume leading coefficient',sy.limit(volume/w**6,w,sy.oo))
q=t*t-x*x-y*y-r*r
certify('inverted chord violation',
    (t*Q-T*q)**2-(x*Q-X*q)**2-(y*Q-Y*q)**2-(r*Q-R*q)**2!=chord*q*Q)
certify('orientation identity violation',
    (T-t)*(t*Q-T*q)!=sum((T*b-t*c)**2 for b,c in [(x,X),(y,Y),(r,R)])+t*T*chord)
k=z.Real('k')
certify('survival balance violation',
    z.And(u>0,k>0,z.If(u<=k,u**4,k**4)!=z.If(k**2<=k*u,k**4,u**4)))
L=A(10)**10
K=A(10)**30
assert (A('5.72')*L)**2<K
def invert(t,x):
    t=A(t)+A('.51')+A(0,eps)
    x=A(x)+A(0,eps)
    q=t*t-x*x+A(0,eps**2)
    assert q>A('.25') and q*L**2<K
    return -t/q,-x/q,q
def interval(P,Q):
    t,x,_=P
    T,X,_=Q
    return (T-t)**2-(X-x)*(X-x)+A(0,(8*eps)**2)
clock2=(interval(invert('0','0'),invert('.375','.125'))/
        interval(invert('0','0'),invert('.5','0'))).sqrt()
out('inverted clock and relative shift',clock2,clock2*A(2).sqrt()-1)
assert abs(clock2-A('.81515'))<A('.00002')
for v in [A(0),A('.8'),A('-.2'),A('-.8')]:
    arm2,speed2=rotor([invert('4','0'),invert('5.2','0'),
           invert('4.45',A('.35')-v/10),invert('4.65',A('.35')+v/10)])
    out('inverted v arm relative shift speed',v,arm2,arm2*11/7-1,speed2)
    assert abs(arm2*11/7-1)>A(".05")
    if v==0:
        assert abs(arm2-A('.596'))<A('.0002')
        assert abs(arm2*11/7-1)>A('.05')
        assert speed2>A('.05')
