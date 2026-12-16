from flint import arb as A,ctx
import z3 as z
ctx.prec=220
pi=A.pi()
V=pi/24
base=16*A.const_catalan()/(pi**3*A(4).zeta())
C0=3/(2*pi*A.const_catalan())
eps=A('1e-7')
delta=A('.0001')
def out(*vals): print(*[x.str(12) if isinstance(x,A) else x for x in vals])
def intensity(H):return base*(H**4-1)/4*A(3).zeta()
def cv(T,H):
    lam=intensity(H)
    R=((H**3-1)/3)**2/((H**4-1)/4)
    raw=C0*R*A(2).zeta()/A(3).zeta()
    d=A(3).zeta()*(3+(1+H**2*T**2/2).log())
    return 1/(lam*V*T**4)+(4*pi*raw+8*pi*R*d)*A('4.5').zeta()/(A(3).zeta()*lam*V*T**2)
def cost(L,H):
    miss=19*cv(2*eps*L,H)
    err=52*cv(A('.119')*L,H)/delta**2
    out('L H, anchor miss, bounding counts, total',L,H,miss,err,miss+err)
    return miss+err
out('intensity',intensity(A(2)))
for L in (10**9,10**12,10**60):
    prob=cost(L,A(2))
    if L>=10**12:assert prob<A('.01')
# Simultaneous concentration for all intervals inside a diameter 1.25 lab.
L=A(10)**60
N=intensity(A(2))*V*L**4
u=A('1e-10')
bound=(5*10**8)**8*2**8*cv(2*L,A(2))/u**2
out('N, grid risk',N,bound)
assert bound<A('1e-10')
w=A('1.25')**4
assert (w-u)*A('.999')>A('2.43') and (w+u)*N<A(10)**241
# At the primary L add the total lab to the concentration event with .0001 relative tolerance.
for L in [A(10)**12,A(10)**60]:
    lab=(w-w*delta)*intensity(A(2))*V*L**4
    out('lab lower and extra total count risk',lab,cv(A('1.25')*L,A(2))/delta**2)
    assert lab*A('.999')/20000>10**18
    assert A('.119')**4*(1-delta)*A('.999')>w*(1+delta)/20000
out('secret monitor log miss upper',A(10).log()*482-10**5)
assert A(10).log()*482-10**5 < -98000
def reject(label,*args):
    s=z.Solver()
    s.add(*args)
    r=s.check()
    print(label,r)
    assert r==z.unsat
sig,c=z.Reals('sig c')
e=z.Q(1,10**10)
g=z.Q(18,10**8)
reject('short interval passed',sig>=0,sig<=z.Q(1,100),c<=(sig+g)**2+e,c*20000>=z.Q(243,100))
reject('bad visibility-corrected geometric bound',sig>=z.Q(1,100),c<=(sig+g)**2+e,c>=(sig-g)**2-e,
       z.Or(10000*c>10001*sig**2,10000*c<9999*sig**2))
reject('empty inner bracket at accepted chord',sig>=z.Q(1,100),sig<=z.Q(5,2)*z.Q(7,10**8))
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
def pos(t,x):
    # uncertainty in endpoint event, including transverse variation
    t=A(t)+A(0,eps)
    x=A(x)+A(0,eps)
    r2=x*x+A(0,eps**2)
    D=1+2*a*t+a*a*(t*t-r2)
    return (t+a*(t*t-r2))/D,x/D,D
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
for a in [A('.1'),A('.2'),A('.25')]:
    M=(1+a*A('1.25'))**2
    H=2/M
    f=(H**4-1)/15
    out('a, selected H, retention source and image, image local max',a,H,f,f*M**2,f*M**4)
    assert H>1 and f*M**4<1
    assert cost(10**12,H)<A('.01')
    clk=(interval(pos('.01','0'),pos('.385','.125'))/interval(pos('.01','0'),pos('.51','0'))).sqrt()
    out('transformed clock and relative shift',clk,clk*A(2).sqrt()-1)
    arm,speed=rotor([pos('.02','0'),pos('1.22','0'),pos('.47','.35'),pos('.67','.35')])
    out('transformed arm, relative shift, speed',arm,arm*11/7-1,speed)
    assert abs(clk*A(2).sqrt()-1)>A('.001')
    assert abs(arm*11/7-1)>A('.003')
b,D,M=z.Reals('b D M')
reject('hard support broken',b>=1,b*M<=2,D>=1,D<=M,z.Or(b*D<1,b*D>2))
