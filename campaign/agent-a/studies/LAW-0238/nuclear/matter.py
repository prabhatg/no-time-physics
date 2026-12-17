"""Local exchange and cold matter sensitivity in MeV. Numerical and symbolic."""
from mpmath import mp
import sympy as s
import z3 as z
mp.dps=50
D=mp.mpf
pi=mp.pi
M=D('2.435e21')
G=1/(8*pi*M**2)
hc=D('197.32698046')
mn=D('939.56542194')
mp0=D('938.27208943')
Bd=D('2.224575')
gamma=mp.sqrt(2*mn*mp0/(mn+mp0)*Bd)
n0=D('.16')*hc**3
E,P,C=s.symbols('E P C')
assert s.expand((E**2+3*P**2-(-E+3*P)**2/3)*s.Rational(3,2)-E*(E+3*P))==0
F=E*(E+3*P)
assert s.expand((E+P)*(s.diff(F,E)+C*s.diff(F,P))-F-(E**2+2*E*P+3*P**2+3*C*E*(E+P)))==0
print("tensor contraction and pressure derivative exact")
def test(title,*conditions,expected=z.unsat):
    a=z.SolverFor('QF_NRA')
    a.add(*conditions)
    out=a.check()
    print(title,out)
    assert out==expected
w,d,t,g,q,k,u,v,mu,p,r=z.Reals('w d t g q k u v mu p r')
b=1+2*w+3*w*w+3*d*(1+w)
test('causal pressure upper and lower factors',0<=w,w<=1,d>=0,d<=1,z.Or(b>12,b<1))
test('saturation of upper factor',w==1,d==1,b==12,expected=z.sat)
test('Fock positive integrands',q>=0,k>0,q<=2*k,z.Or(16*k**3-12*k*k*q+q**3<0,4*k*k*q-q**3<0))
test('low transfer kernel',g>=0,g<=1,q>0,mu>0,g*q*q>q*q+mu*mu)
test('heavy hub susceptibility cancellation',p>0,r==1-2*p,r>0,3*r*u==8*p,v==u*r,3*v!=8*p)
test('unfixed contact reverses attraction',t>0,u>0,u>t,expected=z.sat)
def show(label,*vals):print(label,*[mp.nstr(x,10) for x in vals])
def deuteron(Q,modes):
    def form(q):
        t=q/(2*gamma)
        return mp.atan(t)/t if t else D(1)
    strength=sum(a for a,m in modes)
    B=2*G*mn*mp0/pi
    ceiling=B*Q*strength
    upper=B*strength*mp.quad(form,[0,Q])
    lower=upper-B*pi/2*sum(a*m for a,m in modes)
    assert 0<=lower<=upper<=ceiling
    if strength:
        assert (upper-lower)/lower<D('1e-7')
        assert ceiling<D('1e-28')
    show('Q, Bd increment low/high, shape-free abs ceiling, ceiling/Bd',Q,lower,upper,ceiling,ceiling/Bd)
def qmc(n,data):
    a,h,b,j=data
    U=a*(n/n0)**h
    V=b*(n/n0)**j
    E=n*(mn+U+V)
    P=n*(h*U+j*V)
    cs2=n*(h*(h+1)*U+j*(j+1)*V)/(E+P)
    return E,P,cs2
def fock(n,Q,modes):
    k=(3*pi*pi*n)**(D(1)/3)
    assert Q<2*k
    x=y=D(0)
    for a,m in modes:
        i2=Q-m*mp.atan(Q/m)
        i3=Q**2/2-m**2/2*mp.log(1+(Q/m)**2)
        i5=Q**4/4-m**2*i3
        c=pi*G*mn**2*n*n*3*a/k**3
        x+=c*(i2-3*i3/(4*k)+i5/(16*k**3))
        y+=c*(i3/(4*k)-i5/(16*k**3))
    return x,y
def eos(n,modes,Q,data):
    H=2*pi*G*sum(a/m**2 for a,m in modes)
    e,p,d=qmc(n,data)
    def correction(n):
        en,pr,_=qmc(n,data)
        return -H*en*(en+3*pr)
    pe=-H*(e**2+2*e*p+3*p*p+3*d*e*(e+p))
    ed=correction(n)
    fx,fy=fock(n,Q,modes)
    if H:
        assert 0<d<1
        assert 0<-pe/p<D('1e-13')
        assert 0<fy<fx<-ed
        for f,deriv in [(correction,pe),(lambda x:fock(x,Q,modes)[0],fy)]:
            for step in map(D,['.00001','.000001']):
                est=(f(n*(1+step))-f(n*(1-step)))/(2*step)-f(n)
                assert abs(est/deriv-1)<D('1e-7')
    show('n/n0 P cs2 dE/N dP dP/P dP/dust exchangeE/N exchangeP',
         n/n0,p/hc**3,d,ed/n,pe/hc**3,pe/p,-pe/(H*(mn*n)**2) if H else 0,fx/n,fy/hc**3)
fits=[list(map(D,row)) for row in [('12.7','.49','1.78','2.26'),('13.4','.514','5.62','2.436')]]
show('gamma, kF(n0)',gamma,(3*pi*pi*n0)**(D(1)/3))
deuteron(1,[])
eos(n0,[],D(1),fits[0])
for meV in (13,20):
    m=D(meV)*D('1e-9')
    for loc,p in [('leaf',D('.0086543123993')),('hub',D('.0086543123993')),('hub',D('1e-6'))]:
        r=1-2*p
        modes=[(2/(3*p),m),(2*r/(3*p),m/mp.sqrt(r))] if loc=='leaf' else [(8*p/(3*r),m/mp.sqrt(r))]
        Q=(m*m*M*mp.sqrt(p))**(D(1)/3)
        print('m meV, placement, p',meV,loc,p)
        show('nominal Lambda3, fm, m*radius for 10 km',Q,hc/Q,m*D('1e19')/hc)
        for factor in [D('.1'),D(1)]:
            deuteron(factor*Q,modes)
            for fit in fits:
                for n in (n0,2*n0):eos(n,modes,factor*Q,fit)
print('all direct and free-exchange pressure differences verified at both steps')
