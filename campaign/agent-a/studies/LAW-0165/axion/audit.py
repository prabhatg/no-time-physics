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
I=25;chi=Q(75*10**6)**4;alpha=Q(1,137);Om=Q('.7')
for tag,mul,pre in [('fourth',4,M**4),('soft',3,10**12*M**3),('string',0,M**4)]:
    for beta in ([42,18,54] if mul else [1]):
        low,hi=ln(pre/rho)
        delta=(low-2*pi[1]*Q(I*mul,beta),hi-2*pi[0]*Q(I*mul,beta))
        report(tag+' extra action b='+str(beta),delta)
        assert 2*I*pi[1]<delta[0]<delta[1]<4*I*pi[0]
        report('in units 2pi I',(delta[0]/(2*I*pi[1]),delta[1]/(2*I*pi[0])))
f=(Mpl/(root(Q(2))[1]*2*pi[1]*I),Mpl/(root(Q(2))[0]*2*pi[0]*I))
m=(root(chi)[0]/f[1],root(chi)[1]/f[0])
H=root(rho/(3*Om*Mpl**2))
R=Q(8,3)-Q('1.92')
report('fS GeV',(f[0]/10**9,f[1]/10**9),2)
report('QCD mass eV',m,21)
report('H0 eV',H,43)
report('QCD mass/H0',(m[0]/H[1],m[1]/H[0]),0)
report('unit cosine m^2/H0^2 at fS',(rho/(f[1]**2*H[1]**2),rho/(f[0]**2*H[0]**2)))
report('gS GeV^-1',(10**9*alpha*R/(2*pi[1]*f[1]),10**9*alpha*R/(2*pi[0]*f[0])),27)
report('required effective linear theta at beta hint',(Q('.35')*pi[0]**2*4/(180*alpha*R),Q('.35')*pi[1]**2*4/(180*alpha*R)))
# Path length <= sqrt(6) Mpl ln(1100), conditional on energy bound.
light=180*alpha*R/(4*pi[0]**2)*root(Q(6))[1]*Mpl*ln(1100)[1]*H[1]/root(chi)[0]
# If 1-cos u>=2 u²/pi², both endpoints stay in one well.
endpoint=180*alpha*R/(4*pi[0])*root(2*rho*10**10/chi)[1]
report('upper bound degree H-light',light,34)
report('upper bound degree endpoint',endpoint,29)
assert 0<light<endpoint<Q('1e-15')
def test(label,want,*args):
    s=z.Solver();s.add(*args);out=s.check()
    assert out==want
    print(label,out)
s,x,y,q,p=z.Reals('s x y q p')
test('visible null implies photon null',z.unsat,s==0,3*p==8*s,p!=0)
test('hidden null alone allows visible',z.sat,s-24*q==0,3*p==8*s,p!=0)
test('hidden and color null kills common phase',z.unsat,s-24*q==0,s==0,q!=0)
test('nonuniversal photon control',z.sat,s==0,s-24*q==0,3*p==8*s+x,p!=0)
test('incompatible endpoint energy',z.unsat,x>=0,x*x*int(chi)<=z.RealVal(str(2*10**10*rho)),x>z.RealVal(str(root(2*rho*10**10/chi)[1])))
test('negative curvature loophole',z.sat,x>1,y<0,0<x*x+y,x*x+y<1)
S=ln(M**4/rho)
for extra in (S,(S[0]-2*pi[1]*Q(4*I,18),S[1]-2*pi[0]*Q(4*I,18))):
    tlo,thi=extra[0]/(2*pi[1]),extra[1]/(2*pi[0])
    report('equal primitive area t',(tlo,thi))
    report('f_diag/Mpl',(root(Q(3,2))[0]/extra[1],root(Q(3,2))[1]/extra[0]))
    report('g_s^2',(tlo**3/75,thi**3/75))
    assert tlo>35
T,n=z.Reals('area degree')
test('weak-coupled primitive impossible',z.unsat,T>0,T*T*T<=75,T>=35)
test('weak-coupled degree at most 9 impossible for M^4 prefactor',z.unsat,T>0,T*T*T<=75,n>0,n<=9,n*T>=40)
