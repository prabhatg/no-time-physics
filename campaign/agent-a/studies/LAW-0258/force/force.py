from flint import arb as A, ctx

def out(label,*xs):
    print(label,*(x.str(11) for x in xs))
def pole(n,root):
    return (n*(root/1000)**4/(A('2.435e18')*A('.938272'))).sqrt()*10**12
def lam(m):
    return A('6.62607015e-34')*299792458*10**9/(2*A.pi()*A('1.602176634e-19')*m)
# Log interpolation of Lee thesis Table 11.4
data=[(25,'7.90','6.40'),(28,'4.51','3.73'),(32,'2.56','2.08'),(35,'1.77','1.45'),(40,'1.06','.877'),(45,'.699','.585'),(50,'.494','.419'),(56,'.350','.300'),(63,'.251','.218')]
def limit(lam,k):
    for u,v in zip(data,data[1:]):
        if u[0]<lam<v[0]:
            return A(u[k])*((A(v[k])/A(u[k])).log()*(lam/u[0]).log()/(A(v[0])/u[0]).log()).exp()
    raise ValueError(lam)
def slab(L):
    return 2*A.pi()*A('6.67430e-11')*19300*L/10**6*(-52/L).exp()*(1-(-100/L).exp())*(1-(-20/L).exp())*L/20
for ctx.prec in (128,192):
    print('bits',ctx.prec)
    for n in [1,2,3]:
        for root in [A(75),A('75.5'),A(76)]:
            m=pole(n,root); l=lam(m)
            out('n root m_meV range_um pos95 abs95 posGap absGap '+str(n),root,m,l,limit(l,1),limit(l,2),3*limit(l,1),3*limit(l,2))
    out('inheritance 4,5 meV',*(limit(lam(A(i)),2) for i in (4,5)))
    # solve log interpolation for abs bound 1/3 and effective chi root
    cutoff=50*((A(56)/50).log()*(A(1)/3/A('.419')).log()/(A('.3')/A('.419')).log()).exp()
    out('abs95 threshold um and chi root n=1',cutoff,A('75.5')*(lam(pole(1,A('75.5')))/cutoff).sqrt())
    L1,L2,L3=[lam(pole(i,A('75.5'))) for i in [1,2,3]]
    x,z,y=[(-30/l).exp() for l in [L1,L2,L3]]
    D=slab(L2)/3
    d0=D*(1-z)**2
    u=d0*(z-y)/(x-y);v=d0*(x-z)/(x-y)
    a=u/(1-x)**2;b=v/(1-y)**2
    out('x z y D d0 u v',x,z,y,D,d0,u,v)
    out('a b alpha1 alpha3',a,b,a/slab(L1),b/slab(L3))
    c=D-a-b;e=D*z-a*x-b*y-c
    out('c e',c,e)
    for j in range(5):
        S=D*z**j;T=a*x**j+b*y**j+c+j*e
        out('raw '+str(j),S,T,T-S)
        if j<4: assert (T-S).contains(0)
    gap=(x-z)*(z-y)*d0
    delta=gap/(z*z*d0)
    out('gap delta',gap,delta)
    # Product ratio (offset against centered)
    h=(A('.0017134')*(a+b)**2/(2*a*b)+1).acosh()/(1/L3-1/L1)
    out('offset_um',h)
    out('product ratio',(a*a+b*b+2*a*b*((1/L3-1/L1)*h).cosh())/(a+b)**2)
    # All possible one-pole + affine fits to central pair
    # H=d0*d2-d1². If each raw point is off by r, |diff perturbation|<=4r.
    d1=z*d0;d2=d1*z+gap
    H=d0*gap;B=d0+2*d1+d2
    # H > 4r B + 32 r² => excludes a single pole within r
    crit=2*H/(4*B+((4*B)**2+128*H).sqrt())
    out('H B crit error per channel',H,B,crit)
    r=A('1e-16')
    # position jitter = 1 nm
    eps=A('.001')
    sh=a*((eps/L1).exp()-1)+b*((eps/L3).exp()-1)
    out('position 1nm error and margin at r',sh,H-4*r*B-32*r*r)
    assert gap>A('1e-15') and delta>A('.01')
    assert crit>A('5e-15')
    out('spoof last step ratio, gap change um',T/S,-L2*(T/S).log())
    g=2*A.pi()*A('6.67430e-11')*19300*A('1e-4')
    length=A(293)
    jitter=A('.001')
    for edge,clock in [(A(1000),A('1e-5')),(A(40000),A('5e-7'))]:
        ny=g*((length/edge)**3/2+jitter/edge)
        ly=((edge*edge+length*length).sqrt()-length)
        yy=(a+b+sh)*(-ly/L1).exp()
        tt=(g+a+b+sh)*clock
        bound=ny+yy+tt+sh+A('1e-15')
        out('clearance_um time_frac N_nonaffine Yuk_edge dwell total',edge,clock,ny,yy,tt,bound)
        if edge<2000: assert tt>A('2.5e-15')
        else: assert bound<A('2.5e-15')
    # ideal reflected photon pressure counter
    p=2*A('6.62607015e-34')/A('1.064e-6')
    mass=A('1e-4')
    accel=g+a+b+sh
    dwell=p*accel/(mass*A('1e-15')**2)
    out('gNewton, photon impulse, dwell_s per channel for 1e-15 rms, photons, power_W',g,p,dwell,accel*dwell*mass/p,accel*mass*299792458/2)
    for r in [A(1000),A(40000)]:
        # mid-depth samples (exact thickness average by primitive)
        def finite(z):
            return (z*(r*r+z*z).sqrt()+r*r*(z/r).asinh())/2
        def field(j):
            d=A(52+30*j)
            return g*(1-(finite(d+120)-finite(d+100)-finite(d+20)+finite(d))/(100*20))
        out('clearance_um on-axis Newton second difference j=0,2',r,*[field(j)-2*field(j+1)+field(j+2) for j in (0,2)])

from z3 import Reals, SolverFor, sat, unsat
a,b,c,d,x,y,z,u,v,k=Reals('a b c d x y z u v k')
def test(name,want,*args):
    s=SolverFor('QF_NRA')
    s.add(*args)
    assert s.check()==want
    print(name,want)
    if want==sat: print(s.model())
test('pair',unsat,u>0,v>0,x>y,u*v*(x-y)**2<=0)
test('witness',sat,x==3/5,y==1/4,z==2/5,u>0,v>0,u+v==1,u*x+v*y==z,u*x*x+v*y*y>z*z)
test('one',unsat,b==a*z,c==b*z,a*c!=b*b)
test('baseline',unsat,c==a+b,d==a+2*b,a-2*c+d!=0)
test('offset',sat,x*y==1,u*v==1,x>0,y>0,u>0,v>0,(x+u)*(y+v)>4)
test('drift',sat,x==1/2,y==1/4,k>1,x*x*k==y+1/128)
test('signed',sat,x==3/5,y==1/2,z==2/5,u==1,v<0,k>0,
 (u+v+k)*(u*x*x+v*y*y+k*z*z)==(u*x+v*y+k*z)**2,u+v+k>0,u*x+v*y+k*z>0)
test('monotonic',unsat,x>0,y>0,x<y,k>0,k*x>=k*y)
