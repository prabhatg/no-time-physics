"""Prospective two-port design. No raw laboratory samples."""
from flint import arb as R, ctx
ctx.prec=220
pi=R.pi()
k=R('1.380649e-23')
r=R(2000); c=R('1e-8')
f1,f2,f3=map(R,(2000,8000,5000))
L=R('.01')
def sh(label,*x):
    print(label,*[R(v).str(10) for v in x])
def parts(f,R0=r,C0=c):
    x=2*pi*f*R0*C0
    z=R0/(1+x*x)
    return z,-x*z
def bands(f):
    return sum(parts(f+i+R('.5'))[0] for i in range(-100,100))/200
def fit(x,y):
    # x,y positive center readings. X,Y are inverse real transfer values.
    X,Y=1/x,1/y
    u=(f3**2-f1**2)/(f2**2-f1**2)
    val=1/((1-u)*X+u*Y)
    lag2=f3**2*(Y-X)/(f2**2*X-f1**2*Y)
    return val,val*lag2.sqrt()
def bound(x,y,E):
    # Fit any point in [x-E,x+E] by [y-E,y+E]. Conservative interval hull.
    if not (y>E and x-E>y+E and f2**2*(y-E)>f1**2*(x+E)):return None
    lo=fit(x-E,y-E)[0];hi=fit(x+E,y+E)[0]
    def rot(x,y):return f3*((x-y)/(f2**2*y-f1**2*x)).sqrt()
    return lo,hi,lo*rot(x-E,y+E),hi*rot(x+E,y-E)
def width(n,tail):
    z=(R(8)/tail).log()/n
    return 5000*((2*z).sqrt()+z)
x,y=(parts(f)[0] for f in (f1,f2))
a,b=parts(f3); b=-b
U=R('1.2')
for f in (f1,f2,f3):
    p,q=parts(f)
    w,z=parts(f,r/U,c*U)
    assert abs(U*w-p)<R('1e-56') and abs(U*z-q)<R('1e-56')
    sh('Hz, real, signed imaginary, hot real',f,p,q,w)
assert 1300<a<1600 and 700<b<1100
m,n=fit(x,y)
assert abs(m-a)<a*R('1e-10') and abs(n-b)<b*R('1e-10')
B=r*(2*pi*r*c)**2*100**2/3
sh('band offsets, uniform bound',bands(f1)-x,bands(f2)-y,B)
assert abs(bands(f1)-x)<B and abs(bands(f2)-y)<B
m,n=fit(bands(f1),bands(f2))
sh('band-only prediction real, lag, biases',m,n,m-a,n-b)
shift=2*pi*f3*L
assert shift>300 and 1-1/U>R('.15')
sh('hot real and L lag, shifts',a/U,b-shift,a-a/U,shift)
for N in (20000,720000):
    # Allocate 5e-7 to passive readings, 7e-8 to drive.
    # Under each alternative allocate 4% to passive readings, 1% to drive.
    e=width(N,R('5e-7'))+20+B
    d=width(N,R('.04'))+20+B
    sh('N, five-sigma passive, power passive, total',N,e,d,e+d)
    for E in [e,e+d]:
        env=bound(x,y,E)
        if env:
            sh('real lo hi, lag lo hi',*env)
            sh('hot and inductive separation margins',env[0]-a/U-10,env[2]-b+shift-10)
            print('sufficient',env[0]>a/U+10,env[2]>b-shift+10)
        else:print('unresolved')
for T in (300,330):
    P=4*k*T
    e=R('5e-9')
    i=R('1e-14')
    Z=R(3000)
    f=R(8100)
    # Explicit worst-case normalized receiver auto bound. Correlated e and i allowed.
    auto=3000+((e+2*i*Z)**2)/P
    corr=(2*e*i*Z+2*(i*Z)**2)/P
    sh('T, port1 and port2 upper, current contamination',T,auto,corr)
    assert auto<5000
    # Independent ideal capacitive loading C_p at each port, C_p exact 15 pF.
    # Closed estimate on all bins: |1-product|, reciprocal transfer perturbation.
    load=2*pi*f*R('15e-12')
    h=load*(5000+1000)+load**2*5000*1000
    sh('passive complex loading bound, ohms',r*h/(1-h))
    # At drive frequency include known correction to 0.2 pF residual.
    sh('cross noise nV/sqrtHz at 2 and 8 kHz',(P*x).sqrt()*1e9,(P*y).sqrt()*1e9)
    I=R('1e-8')
    sh('drive RMS uV, real power fW',I*(a*a+b*b).sqrt()*1e6,I*I*(1000+a)*1e15)
    s=(P*5000/(2*100)).sqrt()/I
    sh('drive quadrature sigma and 6sigma in ohm',s,6*s)
    assert 6*s<1
    sh('cross common noise giving 5 ohm bias, nV/sqrtHz',(P*5).sqrt()*1e9)
sh('clock h nu / kT at 8100 Hz',R('6.62607015e-34')*8100/(k*300))
sh('front end W, J in 8h for four channels',4*10*R('.0039'),4*10*R('.0039')*8*3600)
# Post-score systematic sensitivity. Allow 5% R and C variation in the
# curvature allowance. Use nominal center targets for the alternative.
B5=B*R('1.05')**5
assert B5<R('.2')
for bias in [20,30,40,50]:
    e=width(720000,R('5e-7'))+width(720000,R('.04'))+2*(bias+R('.2'))
    env=bound(x,y,e)
    sh('passive absolute bias, margins with 0.2 ohm bandwidth error',
       bias,env[0]-a/U-10,env[2]-b+shift-10)
# 8 one-sided component errors on driven readings
assert 4*(R(6)/R(2).sqrt()).erfc()<R('7e-8')
sh('passive shortfall with hot resistor held fixed, x and y',x/11,y/11)
sh('active correction cross PSD sqrt nV/sqrtHz 2 and 8 kHz',
   *(R(10)**9*(4*k*300*f*(1-1/U)).sqrt() for f in (x,y)))
sh('time at 50% usable, hours',R(2)*720000/200/R('.5')/3600)
assert abs(a-a/U)>a*R('.15') and abs(shift)>300
