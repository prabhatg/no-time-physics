from flint import arb as A,ctx
from math import sqrt,pi,cos,sin,exp,log
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.special import kn
from freezeout import K,F,eq,solve
ctx.prec=320
m=A(1100); v=A(246); D=A('.001991465')
M=A('2.435e18'); f=(M*A('.938272')).sqrt()
S=A('1555848.307')**4*A('.002030978105')/(M*M)
B=16*A.pi()**2
J=A(125)**2*v*v/8
target=((1+S*(A(6).sqrt())*M/(4*J)).sqrt()-1)*A(125)**2/2
def show(label,*values):print(label,*[A(x).str(12) for x in values])
def massfit(N):return D*(N+D-m*m/(N+D))
def one(N,scale=1):
    # One Yukawa: signed cold roots known from trace and determinant.
    s=massfit(N); T=2*s/(v*v); X=N*N; r=m*m/X
    shift=A(scale).log()*2
    ratio=((1+r*r.log()/(1-r))+shift)
    lead=2*T*m*m/B*ratio
    l=((D*D+4*m*m*N/(N+D)).sqrt()-D)/2
    cold=[l,-l-D,N+D]
    hot=[(N+j*(N*N+4*s).sqrt())/2 for j in [-1,1]]
    def xl(x):return (x*x/X).log()-shift
    def V(row):return -sum(x**4*(xl(x)-A('1.5')) for x in row)/(2*B)
    def C(row,d):
        return -2*T*sum(x**4*(xl(x)-1)/(3*x*x-2*N*x-d-s) for x in row)/B
    def Vmix():return V(cold)-V(hot)-V([m,m,N])+V([N])
    return lead,C(cold,m*m)-C(hot,0),Vmix()*2/v**2,l,T.sqrt()
for scale in ['.5','1','2']:
    for nn in [1250,10000]:
        vals=one(A(nn),scale)
        show('mu/N N lead tad energyEquivalent light y',scale,nn,*vals)
    if scale=='.5':
        # r log r<0 for 0<r<1
        assert 1+2*A(scale).log()<0
        continue
    for k in range(3):
        lo,hi=A(1250),A(10000)
        if one(lo,scale)[k]>target:
            print('already above at low end',scale,k)
            continue
        for j in range(45):
            mid=(lo+hi)/2
            if one(mid,scale)[k]>target:hi=mid
            else:lo=mid
        assert one(lo,scale)[k]<target and one(hi,scale)[k]>target
        show('bracket mu/N type lo hi signLo signHi y light',scale,k,lo,hi,one(lo,scale)[k]-target,one(hi,scale)[k]-target,*one(lo.union(hi),scale)[4:2:-1])
        print('Arb endpoints',k,lo.str(20),hi.str(20))
        if k==0:ref=float(mid)
show('target',target)
print('N ratio angle/pi y yprime gapMeV chargedMeV lead tad energyEquivalent angularDifferenceGeV4')
def grid(N0,z,phase):
    def eig(y):
        h=np.array([[0,1100.,y*246/sqrt(2)],[1100.,0,z*y*246/sqrt(2)*exp_phase],[y*246/sqrt(2),z*y*246/sqrt(2)*exp_phase,N0]],dtype=complex)
        return np.linalg.svd(h,compute_uv=False)[::-1]
    exp_phase=complex(cos(phase*pi),sin(phase*pi))
    y=brentq(lambda y:np.diff(eig(y))[0]-float(D),0,.2,xtol=1.e-14)
    levels=eig(y); gap=levels[1]-levels[0]
    assert abs(gap-float(D))<1e-9 and .355+1100-levels[0]>0
    # Refine the three squared singular values with the exact complex characteristic.
    N=A(str(N0)); X=N*N; d=m*m; r=d/X; T=A(str(y))**2*(1+A(str(z))**2)
    s=T*v*v/2
    h=A(str(z))/(1+A(str(z))**2)
    c=(A(str(phase))*A.pi()).cos()
    def get(c,starts=levels):
        def poly(x):return (x-d)**2*(x-X)-2*s*(x-d)*(x+2*N*m*h*c)+s*s*(x-4*d*h*h)
        def dx(x):return (x-d)*(3*x-2*X-d)-2*s*(2*x-d+2*N*m*h*c)+s*s
        vals=[]
        for root in starts:
            u=A(str(root))**2
            for j in range(10):
                u=(u-poly(u)/dx(u)).mid()
            e=A('1e-24')
            assert poly(u-e)*poly(u+e)<0
            vals.append(u+A(0,e))
        assert vals[0]<vals[1]<vals[2] and vals[0]>0
        return vals
    vals=get(c)
    assert abs(vals[1].sqrt()-vals[0].sqrt()-D)<A('1e-9')
    hot=[((N+j*(X+4*s).sqrt())/2)**2 for j in [-1,1]]
    def V(row):return -sum(x*x*((x/X).log()-A('1.5')) for x in row)/(2*B)
    def C(x):
        dx=(x-d)*(3*x-2*X-d)-2*s*(2*x-d+2*N*m*h*c)+s*s
        ds=2*(x-d)*(x+2*N*m*h*c)-2*s*(x-4*d*h*h)
        return x*((x/X).log()-1)*ds/dx
    coldC=-T*sum(C(x) for x in vals)/B
    hotC=-2*T*sum(u*u*((u/X).log()-1)/(3*u-2*N*j*u.sqrt()-s) for u,j in zip(hot,[-1,1]))/B
    lead=2*T/B*(d*(1+r*r.log()/(1-r))+2*N*m*h*c*(1+r*r.log()/(1-r)))
    iso=2*(V(vals)-V(hot)-V([d,d,X])+V([X]))/v**2
    # A phase change maps the cosine to its negative, all other inputs held.
    exp_phase=-exp_phase
    cp=V(get(-c,eig(y)))-V(vals)
    print(*['%.9g'%float(x) for x in [N0,z,phase,y,y*z,gap*1000,(.355+1100-levels[0])*1000,lead,coldC-hotC,iso,cp]])
for NN in [1250,ref,1500,2000,10000]:
    for ratio in (0,.5,1):
        for phi in ([0] if not ratio else [0,.25,.5,.75,1]):
            grid(NN,ratio,phi)
# Pure scalar portal at the crossing as tested by mixed derivative at z=1.
n=A(str(ref)); T=2*massfit(n)/(v*v); ratio=m*m/n**2
der=2*T*m*m/B*(1/(1-ratio)+ratio*(2-ratio)*ratio.log()/(1-ratio)**2)
show('Kappa tangent ratio, crossing shift per ln mu2',der/target,2*T*m*m/B/target)
for label in ('S2','quadratic'):
    def profile(z):return z*z if label=='quadratic' else z**5*(3-2*z)**2
    def sec(z,shift):
        t=profile(z)
        if not t:return A(0)
        return 2*T*m*m*t/B*(1+ratio*t*(ratio*t).log()/(1-ratio*t)+shift)
    a=A(1)/2; b=A(1)/4
    def shape(shift):
        # interpolate zero, one and a then read b
        # C(z)-z C(1) proportional to profile(z)-z if absorbed
        return sec(b,shift)-b*sec(A(1),shift)-(profile(b)-b)/(profile(a)-a)*(sec(a,shift)-a*sec(A(1),shift))
    show('shape '+label,shape(0),shape(10))
    assert abs(shape(0)-shape(10))<A("1e-80") and not shape(0).contains(0)
# Thermal stress. N coannihilates by chemical exchange but has zero annihilation rate.
def thermal(N,r,tol=1.e-8):
    m=1100.; g=86.25
    lam=(2*pi*pi*g/45)/(pi*sqrt(g/90)/F)*K*r/m
    def ratio(x):
        a=N/m
        return a*a*kn(2,x*a)/(4*kn(2,x))
    def fun(t,y):
        x=exp(t)
        return [lam/x*(eq(x)**2*exp(-y[0])-exp(y[0])/(1+ratio(x))**2)]
    sol=solve_ivp(fun,(log(14),log(500)),[log(eq(14)*(1+ratio(14)))],method='Radau',rtol=tol,atol=1e-12)
    assert sol.success
    return 2.742e8*m/(exp(-sol.y[0,-1])+lam/500)
for nn in [1250.,ref,1500.,2000.,10000.]:
    Om=thermal(nn,1.)
    assert abs(Om-thermal(nn,1.,1e-9))<1.e-7
    lower,upper=thermal(nn,.8),thermal(nn,1.2)
    assert upper<.120<lower
    print('N Omega.8 Omega1 Omega1.2 Omega.935',' '.join('%.8g'%i for i in (nn,lower,Om,upper,thermal(nn,.935))))
fitted=brentq(lambda x:thermal(ref,x)-.120,.8,1.2)
print('parentOmega stressedOmega rFit',*['%.9g'%i for i in [solve(1100.)[0],thermal(ref,1.),fitted]])
for mass,speed in [(136,800),(136,900),(184,800),(56,1650)]:
    mt=A('.9315')*mass; ceiling=m*mt/(m+mt)*(A(speed)/A('299792.458'))**2/2
    show('target vmax thresholdMeV',mass,speed,1000*ceiling)
    assert ceiling<D
