"""Dimensionless radiation diagnostic. External Hubble scales are sensitivity tests."""
from mpmath import mp as m
m.dps=48
p=m.mpf('.0086543123993')
r=1-2*p
f0=m.mpf('0.84375')
hbar=m.mpf('6.582119569e-16')
M=m.mpf('2.435e27')
Mpc=m.mpf('3.0856775814913673e22')
gw=m.mpf('1.92e-23')
h0=m.mpf('67.4')*1000/Mpc*hbar
Heq=h0*m.sqrt(2*m.mpf('.315')*3401**3)
Hls=h0*m.sqrt(m.mpf('.315')*1091**3*(1+m.mpf(1091)/3401))
Hbb=m.pi*m.sqrt(m.mpf('10.75')/90)*10**12/M
a=m.mpf(7)/8*(m.mpf(4)/11)**(m.mpf(4)/3)
b=m.mpf(43)/7
c=(1+a*m.mpf('3.044'))/a
def write(*args):
    print(' '.join(i if isinstance(i,str) else m.nstr(i,10) for i in args))
def snapshot(l,f):
    # root by elimination to one weighted hub sum and two polynomial constraints
    j,k=l*(1-f),l*f
    def x(y,z):return p/r*(y**3+z**3-2)
    def eq(y,z):return y**2*(x(y,z)+3*y*(y-1))-j,z**2*(x(y,z)+3*z*(z-1))-k
    y,z=m.findroot(eq,(1,1))
    X=x(y,z)
    assert X>0 and y>0 and z>0
    return y,z,X
def measure(l,f):
    y,z,X=snapshot(l,f)
    # derivative with respect to log B
    u,v=l*(1-f)/y**2,l*f/z**2
    A,D=6*y-3+2*u/y,6*z-3+2*v/z
    a1,a2=3*p/r*y**2,3*p/r*z**2
    Xp=-4*(a1*u/A+a2*v/D)/(1+a1/A+a2/D)
    yp=(-4*u-Xp)/A
    C=4+(Xp/X-2*yp/y)/(1+yp/y)
    # check clock conversion by log difference in a_L
    def point(step):
        y1,z1,X1=snapshot(l*m.exp(-4*step),f)
        return step+m.log(y1),m.log(X1/y1**2)
    d=m.mpf('1e-6')
    q1,v1=point(d)
    q0,v0=point(-d)
    assert abs(C-(4+(v1-v0)/(q1-q0)))<m.mpf('1e-8')
    return C,m.sqrt(3/X)*y,X*y*y/(p*l)
write('pre post Hbb Heq Hls (eV)',b,c,Hbb,Heq,Hls)
write('physical fractions',p,m.mpf('.5'),m.mpf('.5')-p)
assert abs(m.mpf('.5')+(m.mpf('.5')-p)/r-1)<m.mpf('1e-41')
write('f load C m/H_L common F visible F dNpre(common) dNpost(common) dNpre(visible) visible-factors(screen highq)')
for f in (0,m.mpf('.01'),m.mpf('.5'),f0):
  for load in ('1e-7','.01','.1','1'):
    l=m.mpf(load)
    C,R,F=measure(l,f)
    V=F/(1-f)
    write(f,l,C,R,F,V,b*(F-1),c*(F-1),b*(V-1),V*p,V*3*p/(4-p))
    if f==f0 and l>m.mpf('1e-6'):
        assert abs(C-m.mpf({'.01':'.015','.1':'.126','1':'.452'}[load]))<m.mpf('.002')
write('l m/H_L epoch m_eV m/gw Lambda_eV flat response at k=.1/Mpc Sigma,mu')
for load in ('.01','.1','1'):
    l=m.mpf(load)
    C,R,F=measure(l,f0)
    for epoch,H in [('BBN',Hbb),('eq',Heq),('last',Hls)]:
        mass=R*H
        scale=(mass**2*M*m.sqrt(p))**(m.mpf(1)/3)
        q=(m.mpf('.1')*299792458*hbar/Mpc/mass)**2
        u=1+(q/(q+1)+r*q/(q+1/r))/(2*p)
        v=1/((1+q)*(1+r*q))
        sig=(1-f0)*u+f0*v
        write(l,R,epoch,mass,mass/gw,scale,sig,(4*sig-1)/3)
for fac in (1,3):
    for name,norm,tol in [('pre',b,'.1'),('post',c,'.13')]:
        root=m.findroot(lambda L:norm*(1-measure(L,f0)[2])-fac*m.mpf(tol),(.01,.15))
        write('common precision match',name,fac,root,*measure(root,f0))
C,R,F=measure(m.mpf(1),f0)
write('C_L at last for m chosen for unit BBN load, dilute expression',-8*f0*(1-2*f0)*(Hls/(R*Hbb))**2/p)
z=m.mpf('1.003')
X=p/r*(z**3-1)
EL=p*X
ER=p*z*z*(X+3*z*(z-1))
f=ER/(EL+ER)
write('parent f',f)
write('hub scale, a_L, E/p, C_L, m/H_L, H2/local visible Einstein, dNpre, dNpost')
for B in [m.mpf('.5'),m.mpf(1),m.mpf(2)]:
    s0=(EL+ER)/(p*B**4)
    C,R,F=measure(s0,f)
    V=F*p/(1-f)
    write(B,B*snapshot(s0,f)[0],s0,C,R,V,b*(V-1),c*(V-1))
    if B==1:
        assert abs(V-1)<m.mpf('1e-40') and C>0
