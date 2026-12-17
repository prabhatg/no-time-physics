from eos import bath
from flint import arb as A,ctx
import numpy as np
ctx.prec=148
M=A('2.435e18');f=(M*A('.938272')).sqrt();eps=f/(A(6).sqrt()*M)
chi=A('.0755')**4;Tc=A('.15')
def out(k,*args):
    print(k,*[i.str(9) for i in args])
def hermite(u,v,d,e,w):
    # exact binary endpoints, interval coordinate in [0,1]
    a=A(u);b=A(v)-a;l=A(d)*w;r=A(e)*w
    c=3*b-2*l-r;h=l+r-2*b
    return (a+z*(l+z*(c+z*h)), (l+z*(2*c+z*3*h))/w, (2*c+6*z*h)/w**2)
z=A('0.5 +/- 0.5')
trace,temp,R,_=bath()
grid=trace.x
Y=trace(grid);Yp=trace(grid,1);T=temp(grid);Tp=temp(grid,1)
def high(x):return x.upper()
def low(x):return x.lower()
def mn(x,y):return x.min(y).lower()
def mx(x,y):return x.max(y).upper()
Z=A(0);zmax=A(0);wmax=A(0);qmax=A(0);cm=A(1);cx=A(0);om=A('1e10')
pmax=A(0);E=A("1e-30");rr=A(0);Em=A(0)
marks=[2000,160,1,.72,.45,.155]
print('T c_min c_max tilt/H_min speedMax forceRatioMax Z boundZmax logGain refinedMax')
for i in range(len(grid)-2,0,-1):
    if T[i+1]<.155:break
    w=A(grid[i+1])-A(grid[i])
    r=A(grid[i])+z*w
    t,d,e=hermite(T[i],T[i+1],Tp[i],Tp[i+1],w)
    b,a,u=hermite(Y[i],Y[i+1],Yp[i],Yp[i+1],w)
    assert d>0 and b>0 and r>b
    cm=mn(cm,b/t**4);cx=mx(cx,b/t**4)
    # independent variable N=ln a
    v=b-4*r;acc=(a-4)*v
    D=-(w/v)
    L1=d*v/t;L2=(e*v*v+d*acc)/t-L1**2
    h=(t/Tc)**8;S=h/(1+h)
    X=chi/(1+h);Y0=eps*b
    X1=-8*X*S*L1
    X2=-8*X*(S*L2+8*S*(1-2*S)*L1**2)
    Y1=eps*a*v;Y2=eps*(u*v*v+a*acc)
    R2=X**2+Y0**2
    prod=(X*X1+Y0*Y1)/R2
    phi1=(X1*Y0-X*Y1)/R2
    phi2=(X2*Y0-X*Y2)/R2-2*prod*phi1
    omega=(3*M*M*R2.sqrt()/(f*f*r)).sqrt()
    om=mn(om,(b/(2*eps*r)).sqrt())
    B=1+b/(2*r)
    Q=(-B-(prod-v/r)/2).max(A(0))
    F=abs(phi2+B*phi1)/omega
    if i==len(grid)-2:
        # allow tiny displacement and velocity normalization error
        assert X/Y0+abs(phi1)/omega<A('1e-30')
        Z=A('1e-30')
    Z=high((Z+F*D)*(Q*D).exp())
    pmax=high(pmax+Q*D)
    zmax=mx(zmax,Z)
    wmax=mx(wmax,abs(phi1)/omega)
    qmax=mx(qmax,F/omega)
    j=-(phi2+B*phi1)/omega**2
    m=j.mid();angle=m.asin()
    W=E+abs(angle-rr)
    L=Q+omega*(angle**2/2+abs(m)*A('.001')/2)
    E=high((W+abs(j-m)*omega*D)*(L*D).exp())
    Em=mx(Em,E+abs(angle))
    rr=angle
    assert zmax<A('.00067') and abs(angle)<A('2e-7')
    if marks and T[i]<=marks[0]:
        out(str(marks.pop(0)),cm,cx,om,wmax,qmax,Z,zmax,pmax,Em)
assert not marks
out('end',A(T[i+1]),Z,zmax,Em)
assert Em<A('.0001')
# dimensionless pendulum action <=4k², k²=Z²/4
s=(4*r-b)/(3*t)
out('F upper at last cell',high(Em**2*chi.sqrt()*R2.sqrt().sqrt()/(s*A('.44e-9'))))
# test a low deformation point and measured table endpoint stress
tr,_,rho,_=bath(-1)
for t in (500.,1000.,2500.):print('low stress',t,'%.8g'%(tr(rho(t))/t**4))
for g in ('106.75','75'):
    A0=(A(90)*M/(A(6).sqrt()*f*A.pi()**2*A(g))).sqrt()
    out('g prefactor cStar',A(g),A0,1/A0**2)
for density in ('1','1e14','2.7e14','6e14'):
    # 1 g/cm^3 to GeV^4
    r=A(density)*A('1e-3')*299792458**2/A('1.602176634e-10')*(A('1.973269804e-14'))**3
    out('density rho coldAngle P=.1rho',A(density),r,r*eps/chi,r*eps*A('.7')/chi)
# Extension to a PeV under a separate *free massive carrier* hypothesis
# p/T in [0,32], r=m_Q/T in [.04,24].
out('level at g120',2*eps*A.pi()**2*120/30)
best=A(100);small=[]
for i in range(4,2400,4):
    r=A(i)/100;u=r+A('.04')
    lo=A(0)
    for j in range(64):
        a=A(j)/2;b=A(j+1)/2;v=(b*b+u*u).sqrt()
        lo+=(b**3-a**3)/(3*v*(1+v.exp()))
    value=12*r**2/(2*A.pi()**2)*lo
    best=mn(best,value)
    if i in [4,8,100,1200,2396]:out('r_lower c_cert',r,value)
out('uniform c and tilt/H_lower',best,(best*30/(2*eps*A.pi()**2*120)).sqrt())
assert best>2*eps*A.pi()**2*120/30
