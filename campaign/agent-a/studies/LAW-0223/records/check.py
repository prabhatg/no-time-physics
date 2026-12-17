"""Finite causal loss and separate readers. Checks symbolic transport and interval envelopes."""
from flint import arb as A,ctx
import z3 as z
ctx.prec=200
def show(*args):
    print(*(x.str(12) if isinstance(x,A) else x for x in args))
def certify(name,fail):
    s=z.SolverFor('QF_NRA')
    s.add(fail)
    result=s.check()
    print(name,result)
    assert result==z.unsat
t,x,y,r,T,X,Y,R=z.Reals('t x y r T X Y R')
q=t*t-x*x-y*y-r*r
Q=T*T-X*X-Y*Y-R*R
chord=(t-T)**2-(x-X)**2-(y-Y)**2-(r-R)**2
certify('inverted chord violation',
    (t*Q-T*q)**2-(x*Q-X*q)**2-(y*Q-Y*q)**2-(r*Q-R*q)**2!=chord*q*Q)
certify('orientation violation',
    (T-t)*(t*Q-T*q)!=sum((T*b-t*c)**2 for b,c in [(x,X),(y,Y),(r,R)])+t*T*chord)
certify('past projection',
    4*(q+6*t+9)-3*(q+8*t+16)+12!=q)
u,v=z.Reals('u v')
certify('two past births, single target',
    z.And(u>0,u*v==1,u>=z.Q(1,4),u<=33,z.Or(v<z.Q(1,64),v>4)))
certify('probability domain',z.And(u>=z.Q(1,64),2**24*u**4<1))
certify('unshifted intensity balance',z.And(u>0,u*v==1,u**4*v**4!=1))
certify('static vs moving split',z.And(u>0,v>0,u*v==1,u==1,v!=1))
V=A.pi()/24
e=A("1e-7")
d=A("1e-6")
base=A(10)**40
assert V*A("5.22")**4 < 100
assert V*(2-1/A("5.72"))**4 < 2
# Bounds for random counts including clipping
for exponent in [8,12,20,30,40]:
    H=A(10)**exponent
    for case,vol,K in [('one',100,1),('two',2,19)]:
        tv=2*64**3*K*(vol/(V*H)).sqrt()
        show(case,'R exponent, TV, <=1e-6',exponent,tv,tv<=A('1e-6'))
        if exponent==40:assert tv<A('1e-6')
# Hard resource guard. Count all latent events up to each trial end from earliest preparation.
assert V*4**4<100 and V*A("5.72")**4<150
total=150*base*(A(10)**40+2**24)
cap=A(10)**83
assert total<cap/2
show('latent mean max',total,'cap',cap,'Chebyshev fail upper',4*total/(cap**2))
assert 4*total/(cap**2)<A("1e-82")
# Test all preparations and no missing tags. Bounds use the smaller of the two volume floors.
mu=base*V*(2*e/33)**4
mu2=base*V*(A('.119')/33)**4
assert mu>100 and d*d*mu2/3>100
show('tag mean minimum, count floor, failure probability',mu,mu2,123*(-A(100)).exp())
assert 123*(-A(100)).exp()<A('4.58e-42')
def point(t,x):
    return A(t)+A('.51'),A(x)
def qlab(P):
    t,x=P
    return (t+A(0,e))**2-(x+A(0,e))*(x+A(0,e))+A(0,e**2)
def chord2(P,Q,image,noise):
    t,x=P
    T,X=Q
    # Upper and lower bounding intervals displace only the two time coordinates.
    s=(T-t+A(0,2*e))**2-(X-x)*(X-x)
    assert s>A('.119')**2, (s,T,t,x,X)
    if image:
        s/=qlab(P)*qlab(Q)
    if noise:s*=(1+A(0,d)).sqrt()
    return s
def read(image,noise):
    def c(P,Q):return chord2(P,Q,image,noise)
    O=point(0,0)
    a=(c(O,point('.375','.125'))/c(O,point('.5',0))).sqrt()
    show('image, Poisson tolerance, clock',image,noise,a)
    if image:assert abs(a-A('.81515'))<A('.00003')
    else:assert abs(a*A(2).sqrt()-1)<A('.00001')
    arms=[]
    for vel in [A(0),A('.8'),A('-.2'),A('-.8')]:
        O,F=point(4,0),point('5.2',0)
        B=point('4.45',A('.35')-vel/10)
        C=point('4.65',A('.35')+vel/10)
        f=c(O,F)
        u=c(O,C)/f
        w=c(O,B)/f
        p=(1+u-c(C,F)/f)/2
        h=(1+w-c(B,F)/f)/2
        m=(p-h)**2-c(B,C)/f
        assert p>h and m.upper()>0
        arm=(2*(p*p-u)+2*(h*h-w)-m).sqrt()/(p+h)
        speed_hi=m.upper().sqrt()/(p-h)
        speed_lo=m.lower().sqrt()/(p-h) if m.lower()>0 else A(0)
        show('v,arm,speed low,high',vel,arm,speed_lo,speed_hi)
        if not image:
            assert abs(arm*11/7-1)<A('.0001')
            assert speed_hi-abs(vel)<A('.01') and abs(vel)-speed_lo<A('.01')
        if image and vel==0:
            assert abs(arm-A('.59606'))<A('.0002')
            assert speed_lo>A('.13')
        arms.append(arm)
    return a,arms
for noise in [False,True]:
    a,arms=read(False,noise)
    b,second=read(True,noise)
    show('clock relative gap',b/a-1)
    assert b/a-1>A('.05') and 1-a/b>A('.05')
    for l,r in zip(arms,second):
        show('arm relative reduction',1-r/l)
        assert 1-r/l>A('.05') and l/r-1>A('.05')
# Unit diamond attack
from flint import acb as C
certify('virtual null axis',
    (-q-12*t-36+3*(q+10*t+25)-2*(q+8*t+16+x-z.Q(1,4))-z.Q(15,2))!=2*(t-x))
for name,f,K in [('flat',lambda s:1,0),('reciprocal affine',lambda s:1/(1+s),2),
                 ('linear',lambda s:1+s,4),('reciprocal quadratic',lambda s:1/(1+s*s),4)]:
    tv=3*A(K)/(A(10)**20)
    W=C.integral(lambda s,analytic:6*s*(1-s)*f(s)**4,0,1)
    assert W.is_finite() and W.imag.contains(0)
    amp=f(A(0))*f(A(1))/W.real.sqrt()
    show('unit diamond',name,'TV upper,W,amplitude',tv,W.real,amp)
    if name in ['flat','reciprocal affine']: assert abs(amp-1)<A('1e-12')
    else:assert abs(amp-1)>A('.021')
assert V*7**4 < 320
assert 320*base*(A(10)**40+2**24)<cap/2
show('unit diamond mean max, overflow upper',320*base*(A(10)**40+2**24),4*320*base*(A(10)**40+2**24)/cap**2)
# Exploratory fixed occupancy. For N~Poisson(m), conditional TV ≤ TV/P(N=m).
from math import factorial
for m in [64,100,256,1024]:
    w=(-A(m)).exp()*A(m)**m/factorial(m)
    budget=(A('1.2e-19')+A('2e-83'))/w
    assert budget<A('1e-17')
    show('target m, occurrence, conditional TV ceiling',m,w,budget)
certify('conditioning bound',
        z.And(u>0,v>0,u>=v,t>=0,t<=v,T>=0,T<=u,x>=0,T-t<=x,
              (u-T)-(v-t)<=x,z.Or(v*T-u*t>x*v,u*t-v*T>x*v)))
