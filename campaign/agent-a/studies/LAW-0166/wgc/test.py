"""Conditional bounds. All quoted numerical decisions use rational enclosures."""
from fractions import Fraction as Q
from math import isqrt
import z3 as z

def report(name,x,d=9):
    if not isinstance(x,tuple): x=(x,x)
    a,b=x
    assert a<=b
    print(name,a*10**d//1,-((-b*10**d)//1),'x10^-'+str(d))
def atan(x):
    a=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(24))
    return a,a+x**49/49
def root(x):
    k=10**64
    i=isqrt(x*k*k//1)
    assert i*i<=x*k*k<(i+1)**2
    return Q(i,k),Q(i+1,k)
def log(x):
    assert 1<=x<=2
    a=(x-1)/(x+1)
    low=2*sum(a**(2*j+1)/(2*j+1) for j in range(64))
    return low,low+2*a**129/(129*(1-a*a))
def ln(x):
    n=0
    x=Q(x)
    while x>=2:x/=2;n+=1
    return tuple(n*y+u for y,u in zip(log(Q(2)),log(x)))
a,b=atan(Q(1,5));c,d=atan(Q(1,239))
pi=(16*a-4*d,16*b-4*c)
report('pi',pi,30)
M=2*10**25;rho=Q('2.5e-11');Mpl=Q('2.435e27')
# The functions above come from LAW-0165/axion/audit.py.
def cert(label,want,*constraints):
    solver=z.Solver()
    solver.add(*constraints)
    out=solver.check()
    print(label,out)
    assert out==want
def expneg(x):
    # reciprocal of a positive exponential with geometric majorant
    assert 0<x<256
    w=x/256
    s=u=Q(1)
    for j in range(1,30):
        u*=w/j
        s+=u
    # 1/30 is a loose bound on every subsequent ratio
    bound=s+u/29
    # outward rounding for size
    base=10**28
    return (Q(base,(bound*base//1)+1)**256,Q(base,s*base//1)**256)
def curvature(name,k,blo,bhi,digits):
    # k exp(-b)
    out=k*expneg(bhi)[0],k*expneg(blo)[1]
    report(name,out,digits)
    assert 0<out[0]<out[1]<Q(1,10)
x,y,u,v,s=z.Reals('x y u v s')
# polar coordinates x=w1/t1, y=w2/t2 and s=t1/(t1+t2)
g2=x*x+y*y+(s*x+(1-s)*y)**2
box=[x>=-1,x<=1,y>=-1,y<=1,s>=0,s<=1]
cert('two-axis relaxed violation',z.unsat,*box,g2>3)
cert('two-axis unit violation at radial support',z.sat,*box,x==1,y==1,g2>2)
cert('three-axis relaxed violation at radial support',z.sat,*box,x==1,y==1,u==1,g2+u*u>3)
cert('three-axis upper violation',z.unsat,*box,u>=-1,u<=1,g2+u*u>4)
# u and v now denote a*t1 and b*t2, v=(b,-a) in text is independent.
hg2=u*u+v*v+(s*v-(1-s)*u)**2
cert('general unequal-area bound violation',z.unsat,u>=0,v>=0,0<=s,s<=1,hg2>2*(u+v)**2)
cert('equal-area sharpening violation',z.unsat,u>=0,v>=0,s==Q(1,2),4*hg2>5*(u+v)**2)
l,h=ln(M**4/rho)
l,h=Q(l*10**20//1,10**20), Q(h*10**20//1+1,10**20)
report('A',(l,h))
report('t1*t2 ceiling for f>=1',(l/(4*pi[1]**2),h/(4*pi[0]**2)))
report('equal t diagonal f at action A',(root(Q(3,2))[0]/h,root(Q(3,2))[1]/l))
for n in [10,21]:
    print('degree',n)
    a=n-2
    assert a-(n-1)==-1
    tl,th=l/(2*pi[1]*n),h/(2*pi[0]*n)
    report('t',(tl,th))
    report('gs^2',(tl**3/75,th**3/75))
    assert th**3<75
    report('upper f from heavy degree <= d',(root(Q(5,8))[0]*n*n/h,root(Q(5,8))[1]*n*n/l))
    q=Q(5*(a*a+1)-2*a,8)*n*n
    fl,fh=root(q)[0]/h,root(q)[1]/l
    report('aligned f',(fl,fh))
    report('hilltop abs eta_V',(l*l/(2*q),h*h/(2*q)))
    report('max support on trough from pair',(1/(h*fh),1/(l*fl)))
    assert fh<1 if n==10 else fl>1
    print('primitive period multiplier',1 if (1+a)%3==0 else 3)
    # relative to light curvature, (0,1) contributes a^2 exp(A*(1-1/n))
    L,U=ln(a*a)
    report('log10 y-axis curvature excess',((L+l*(n-1)/n)/ln(10)[1],(U+h*(n-1)/n)/ln(10)[0]))
    if n==21:
        curvature('degree 24 axes curvature ratio',24**2*(1+a*a),l*3/n,h*3/n,15)
        report('heavy/light potential coefficient ratio',(1/expneg(l/n)[1],1/expneg(h/n)[0]),4)
        # in the projected rectangular trough, unit mode q2 dot tangent=1
        assert a/(h/n)>1
curvature('independent 300 curvature ratio',300**2,280-h,280-l,10)
cert('harmonic WGC positive control',z.sat,x==1,x*280<=300)
cert('primary f=1 relaxed WGC',z.unsat,x==1,y>257,2*(x*y)**2<=3)
cert('integer unit lower harmonic bound',z.unsat,x>257,z.ToInt(y)==y,y>=x,y<258)
cert('integer relaxed lower harmonic bound',z.unsat,x>Q(2574,10),z.ToInt(y)==y,y>=0,2*x*x<=3*y*y,y<211)
r,t=root(Q(200))
report('monodromy field distance minimum',(r,t))
report('monodromy periods minimum',(100*r/pi[1],100*t/pi[0]))
report('mu eV at minimum distance',(root(rho/100)[0]/Mpl,root(rho/100)[1]/Mpl),40)
report('flux step eV^2 at minimum distance',(pi[0]/100*root(rho/100)[0],pi[1]/100*root(rho/100)[1]),16)
# Exploratory normal relaxation at the stationary crest of the aligned pair
a=19
kappa=Q(5*a*a+3*a+4,5*a*a+5-2*a)
rmax=expneg(l/21)[1]
excess=kappa*kappa*rmax/(1-kappa*kappa*rmax)
report('crest normal-relaxation fraction upper',excess,11)
assert excess<Q(6,10**6)
