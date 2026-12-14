# Agent B independent check of LAW-0137 surfaces.md: Mobius J, closed identity, F(r), mass doubling, lattice.
import mpmath as mp
mp.mp.dps=40
pi=mp.pi
def th(n,z,q,d=0):   # period-one theta derivatives
    return mp.jtheta(n,pi*z,q,d)*pi**d
def Cj(j,U):
    q=mp.exp(1j*pi*U)
    return th(j,0,q,2)/(4*th(j,0,q))-th(1,0,q,3)/(12*th(1,0,q,1))
def J(j,p,U): return 1/mp.mpf(3*p*p)+mp.im(U)**2*Cj(j,U)/pi**2
def spinsum(M,t,b1,b2):
    j,p,U=(2,2,mp.mpf('0.5')+1j*t) if M else (4,1,1j*t)
    q=mp.exp(1j*pi*U); l=mp.im(U)
    z=[1j*p*l*mp.atan(b)/pi for b in (b1,b2)]
    if M:
        num=th(3,0,q)**2*th(4,z[0],q)*th(4,z[1],q)-th(4,0,q)**2*th(3,z[0],q)*th(3,z[1],q)
        den=th(2,0,q)**2*th(1,z[0],q)*th(1,z[1],q)
    else:
        num=th(2,0,q)**2*th(3,z[0],q)*th(3,z[1],q)-th(3,0,q)**2*th(2,z[0],q)*th(2,z[1],q)
        den=th(4,0,q)**2*th(1,z[0],q)*th(1,z[1],q)
    return p*p*b1*b2*num/den, J(j,p,U), p
PART1=False
if PART1: print('1) quartic of the unreduced spin sums vs -(p^4 J/2)(b1^2-b2^2)^2 (Richardson in eps)')
for M in ((False,True) if PART1 else ()):
    for t in ('0.3','1','2.5'):
        t=mp.mpf(t)
        for (a,b) in [(1,2),(2,-1),(1,3)]:
            vals=[]
            for e in (mp.mpf('1e-4'),mp.mpf('5e-5')):
                s,Jv,p=spinsum(M,t,e*a,e*b)
                vals.append((s-p*p*e*e*(a*a+b*b)/2)/e**4)
            ext=(4*vals[1]-vals[0])/3
            pred=-p**4*Jv*(a*a-b*b)**2/2
            print(' Mobius' if M else ' 37    ',mp.nstr(t,3),(a,b),'rel err',mp.nstr(abs(ext/pred-1),3),' Im J',mp.nstr(abs(mp.im(Jv)),2))
print('2) J37(tau)-4 JM(tau/4) vs closed forms')
for t in (() if not PART1 else ('0.4','1','2','5','12')):
    t=mp.mpf(t)
    d=J(4,1,1j*t)-4*J(2,2,mp.mpf('0.5')+1j*t/4)
    f1=t*t/8*mp.jtheta(4,0,mp.exp(-pi*t/2))**4
    f2=mp.jtheta(2,0,mp.exp(-2*pi/t))**4/2
    f3=8*mp.nsum(lambda k: mp.mpf(sum(dd for dd in range(1,int(2*k+2)) if int(2*k+1)%dd==0))*mp.exp(-2*pi*(2*k+1)/t),[0,200]) if t<6 else None
    print(' tau',t,' diff',mp.nstr(mp.re(d),15),' |f1-d|',mp.nstr(abs(f1-d),3),' |f2-d|',mp.nstr(abs(f2-d),3),' |f3-d|',(mp.nstr(abs(f3-d),3) if f3 is not None else '-'))
print('3) F(r)=2+4H, H by integral, and 3H = 4R(r)-R(2r) with LAW-0136 R')
mp.mp.dps=25
def t4p(tau):  # theta4(0|i tau)^4, modular transform for small tau
    if tau<1: return mp.jtheta(2,0,mp.exp(-pi/tau))**4/tau**2
    return mp.jtheta(4,0,mp.exp(-pi*tau))**4
def H(r): return mp.quad(lambda x: x*mp.exp(-x)*t4p(x/(2*r)) if x>0 else mp.mpf(0),[0,2*r,mp.inf])
def sodd(n): return sum(d for d in range(1,n+1,2) if n%d==0)
def R(r,N=4000): return 96*r*r*mp.fsum(sodd(n)*mp.besselk(0,2*mp.sqrt(2*pi*r*n)) for n in range(1,N))
def F(r): return 2+4*H(r)
prev=6
for r in (mp.mpf('0.01'),mp.mpf('0.1'),mp.mpf(1),mp.mpf(4),mp.mpf(10)):
    h=H(r); f=2+4*h
    chk=abs(3*h-(4*R(r,int(3000/max(r,mp.mpf('0.05'))) if r<1 else 3000)-R(2*r,3000))) if r>=mp.mpf('0.1') else None
    print(' r',r,' H',mp.nstr(h,13),' F',mp.nstr(f,13),' decreasing',f<prev,' |3H-(4R(r)-R(2r))|',(mp.nstr(chk,3) if chk is not None else '-'))
    prev=f
print(' doubling at r=1: F(4)/(16F(1)) =',mp.nstr(F(4)/(16*F(1)),10))
print('4) lattice spot check D(z)=sum F(d^2)/d^4, shells to 24')
mp.mp.dps=15
cache={}
def Fc(r):
    k=mp.nstr(r,12)
    if k not in cache: cache[k]= 2.0 if r>40 else float(F(r))
    return cache[k]
def D(z,S=24):
    s=0.0
    for i in range(-S,S+2):
        for j in range(-S,S+1):
            d2=(z-i)**2+j*j
            s+=Fc(mp.mpf(d2))/d2**2
    return s
d2,d4=D(0.2),D(0.4)
print(' D(.2)',d2,' D(.4)',d4,' ratio',d4/d2)
