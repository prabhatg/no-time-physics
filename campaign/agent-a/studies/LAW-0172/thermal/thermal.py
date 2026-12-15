from flint import arb as A,ctx
ctx.prec=200
from scipy.integrate import quad
P=A.pi()
M=A('2.435e18')
m=A('3.17269660190e13')
hb=A('6.582119569e-25')
H0=67360/A('3.085677581491367e22')
g=A('106.75')
T0=A('2.7255')*A('8.617333262e-14')
Tcom=T0*(A('3.91')/g).root(3)
hr=(g*P**2/90).sqrt()
Gamma=m**3/(48*P*M**2)
T=(M*Gamma/hr).sqrt()
a=Tcom/T
f=A(17845000)
k=2*P*f*hb/a
u=k/T
p=m/2
def out(s,*xs):print(s,*[A(x).str(10) for x in xs])
out('Gamma,T_R, a_R, k, k/T, p/T',Gamma,T,a,k,u,p/T)
def g2(x,b):
    return 1/(1/A(x)**2-b*(P*T/A('173.34')).log()/(8*P**2))
gY2=g2('.35830',A(41)/6)
gW2=g2('.64779',-A(19)/6)
alpha=gW2/(4*P)
alphaY=gY2/(4*P)
out('gY^2,gW^2, k/(alpha_Y^2 T),k/(alpha_W^2 T)',gY2,gW2,u/alphaY**2,u/alpha**2)
Hy=A(16)/(gY2**2*(5/(11*gY2/6).sqrt()).log())
out('eta_Y/T^3, hydro edge_Y, edge_W Hz',Hy,alphaY**2*f/u,alpha**2*f/u)
for cut in [A(1)/2,A(1),A(2)]:
    q=0
    kick=0
    for gg,C in [(gY2,A(1)/4),(gW2,A(3)/4)]:
        D=11*gg/6
        q+=gg*C/(4*P)*D*(1+cut**2/D).log()
        kick+=gg*C/(4*P)*(4*(cut**2/4+D)/(cut**2+D)).log()
    spl=alpha*(q*T**3/p).sqrt()
    defl=q*T**3/p**2
    out('Q/T, qhat/T^3, band kick/k, defl/k, split/k, k t_neutral, split/Gamma',cut,q,kick/u,defl/k,spl/k,(k/defl).sqrt(),spl/Gamma)
C=2*Tcom**4*u**3*(T-160)/(P**2*M*hr)/(3*(hb*H0*M)**2)
x=2*k/m
dec=(Gamma*a**2/(hb*H0))**2*m*m/(8*P**2*M**2)*x*(1-x)**2/2
out('Omega_decay, required eta/T^3 for parity',dec,dec/C)
def R(w):
    r=2*w
    # integral over t=1-mu of t^2 (2-t)^2/[1+w^2 t^2]
    J=[r.atan()/w,(1+r*r).log()/(2*w**2)]
    for n in [2,3,4]:
        J.append((A(2)**(n-1)/(n-1)-J[-2])/w**2)
    ret=15*(4*J[2]-4*J[3]+J[4])/16
    num=quad(lambda t:15/16*t*t*(2-t)**2/(1+float(w)**2*t*t),0,2)[0]
    assert abs(num-float(ret))<1e-12
    return ret
for H in [A(100),Hy,A(400)]:
    r=C*H
    sh=3*H0**2*r/(2*P**2*f**3)
    out('eta/T^3,Omega_hydro,Sh,ratio vs decay',H,r,sh,r/dec)
    for gr in [g,A('5.25')]:
        w=u*15*H/(4*(gr*P**2/30))
        out('g_active,w,R,ratio corrected',gr,w,R(w),r/dec*R(w))
    # Eq 6.8 via radiation energy redshift
    ehat=P**2*g/30
    red=(Gamma*a**2/(H0*hb))**2
    frac=red*16*H*u**3*(T-160)/(P*(8*P).sqrt()*M*ehat*(8*P*ehat/3).sqrt())
    assert (frac-r).contains(0)
for fn in [1000000,2000000,1350000,15600000,17845000,35690000]:
    v=u*fn/f
    w=v*15*Hy/(4*(A('5.25')*P**2/30))
    out('Hz,k/T,R,ratio corrected',fn,v,R(w),C*Hy/dec*(fn/f)**2*((1-x)/(1-x*fn/f))**2*R(w))
# Exploratory running across epoch. Omit scipy check in this inner quadrature.
def ang(w):
    r=2*w
    J=[r.atan()/w,(1+r*r).log()/(2*w**2)]
    for n in [2,3,4]:
        J.append((A(2)**(n-1)/(n-1)-J[-2])/w**2)
    return 15*(4*J[2]-4*J[3]+J[4])/16
assert ((C/dec)/(16*(1-160/T)*M*u**2/(3*hr**3*m*(1-x)**2))).contains(1)
N=4096
qgrid=[]
for i in range(N+1):
    tt=160+(T-160)*i/N
    gy=1/(1/A('.35830')**2-A(41)/6*(P*tt/A('173.34')).log()/(8*P**2))
    qgrid.append(16/(gy**2*(5/(11*gy/6).sqrt()).log()))
assert all(a>b for a,b in zip(qgrid,qgrid[1:]))
for fn in [11900000,12000000,12100000,17845000,35690000]:
    r=A(fn)/f
    resp=[ang(u*r*15*b/(4*(A('5.25')*P**2/30))) for b in qgrid]
    assert all(a<b for a,b in zip(resp,resp[1:]))
    bottom=sum(p*q for p,q in zip(qgrid[1:],resp))/N
    top=sum(p*q for p,q in zip(qgrid,resp[1:]))/N
    conv=C/dec*r**2*((1-x)/(1-x*r))**2
    out('Hz, running ratio limits',fn,bottom*conv,top*conv)
import z3 as z
d,w,t,l,j=z.Reals('d w t l j')
for name,terms in [
 ('positive response',[d>=0,w>0,1+d*d*w*w<1]),
 ('strict growth',[j>l,l>0,(j*j)*(1+d*d*l*l)<=(l*l)*(1+d*d*j*j)]),
 ('RTA interval',[0<l,l<w,w<j,z.Or(w*(1+d*d*j*j)<l*(1+d*d*w*w),w*(1+d*d*l*l)>j*(1+d*d*w*w))])]:
    solver=z.Solver()
    solver.add(*terms)
    assert solver.check()==z.unsat
    print('VERIFIED Z3 unsat',name)
