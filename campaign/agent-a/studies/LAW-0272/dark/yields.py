"""Scalar/fermion stress at fixed couplings. Rates in GeV^-2 and widths in GeV."""
from parent import spec,kernel,solve,H0,H1,m,F,y,v,rad
from math import pi,sqrt,log,exp
from scipy.integrate import solve_ivp, quad
from scipy.special import kve,erfcx
from parent import alpha3
import numpy as np

g=86.25
M,prob,n=spec('sym')
l=M[0]
N=9059.320649
triplet,k0,c=kernel(1,False,prob)
W=.65**2;B=.36**2
conv=(3*W**2+B**2)/(1024*pi*m*m)
assert abs(conv - ((3*W**2+B**2)*.25*2/8/(64*pi*m*m)))<1e-24
def toomega(yield_):return 2.742e8*l*yield_
def hub(x,stress):return pi*sqrt(g*(1+stress)/90)*(l/x)**2/F
def width(x,idx):return x*x*M[idx]*prob[idx]/(16*pi)

def hs():
    z=125.
    K=M[-1]
    a=y*(m+N)/sqrt(2)*(N-m)/(K-l)
    ps=sqrt((1-(l+z)**2/K**2)*(1-(l-z)**2/K**2))
    return a,ps,a*a*ps/(16*pi*K)
def factors(x,screen,temp):
    T=l/x
    thermal=(3*W+B)*temp/16
    mass2=m*m+thermal*T*T
    J=m*m/mass2
    if not screen:return J,J,J**1.75
    mu2=(screen*.65*v/2)**2+11*W*T*T/6
    L=sqrt(pi*x)*erfcx(sqrt(x*mu2)/(2*m))
    S=1+(3*W+B)*L/(16*pi)
    R=1-(W-B)*L/(16*pi)
    q=alpha3/pi
    f1=6*W*W+(43+22*q)*B*B
    f3=(75+54*q)*W*W+12*W*B
    a1=3*W*W+B*B
    a3=6*W*B
    return J*(S*f1+R*f3)/(f1+f3),J*(S*a1+R*a3)/(a1+a3),J**1.75

def solve2(lam=1e-7,conv_scale=1.,scalar=1.,stress=H0,scalar_gap=0.,tol=1e-8,screen=0.,temp=0.):
    us=M[:4].copy();us[2:]=m+scalar_gap
    u=M/l;r=us/l
    # x/H and entropy factors in logarithmic x
    h1=hub(1.,stress)
    sig=2*pi*pi/45*g*l**3/h1
    GF=np.array([width(lam,i) for i in range(4)])
    GF[2:]=lam**2*us[2:]/(16*pi)
    norm=45/(4*pi**4*g)
    def eq(x,ratio):
        z=x*ratio
        a=2*ratio**2*kve(2,z)*np.exp(-x*(ratio-1))
        w=a.sum()
        return w,a/w
    def thermal(x,r):
        if not temp:return r
        a=r.copy()
        a[:4]=np.sqrt(a[:4]**2+(3*W+B)*temp/(16*x*x))
        return a
    def rates(x):
        af,w=eq(x,thermal(x,u))
        rr=thermal(x,r)
        ac,d=eq(x,rr)
        Sf,Ss,Sc=factors(x,screen,temp)
        b=norm*x*x*exp(-x)*1e12
        f0=af*b;s0=ac*b
        C=sig/x*1e-12
        kf=Sf*C*(w@triplet@w)
        ks=Ss*C*c*.5*scalar
        kx=Sc*C*conv*4/sqrt(pi)/x**1.5*conv_scale
        decay=((d*GF*rr/r)@(kve(1,x*rr)/kve(2,x*rr)))*x*x/h1
        return f0,s0,kf,ks,kx,decay,(af/ac)**2
    def ode(t,q):
        a,b,k,s,h,d,e=rates(exp(t))
        U,V=q
        current=h*(U*U-e*V*V)
        return k*(a-U)*(a+U)-current,s*(b-V)*(b+V)+current+d*(b-V)
    def jac(t,q):
        a,b,k,s,h,d,e=rates(exp(t))
        U,V=q
        return [[-2*U*(k+h),2*e*h*V],[2*h*U,-2*V*(s+e*h)-d]]
    stops=np.array([27.,50.,100.,500.,1e3])
    sol=solve_ivp(ode,(log(14),log(1000)),rates(14)[:2],method='Radau',jac=jac,rtol=tol,atol=tol*1e-6,t_eval=np.log(stops))
    assert sol.success and sol.y.min()>-1e-9
    Uf,Vs=sol.y[:,-1]*1e-12
    def tail(a):
        x=1/a
        w=eq(x,thermal(x,u))[1] if x<1e6 else None
        if w is None:
            z=x*u
            w=u**1.5*(1+15/(8*z)+105/(128*z*z))*np.exp(-x*(u-1))
            w=w/w.sum()
        return factors(x,screen,temp)[0]*(w@triplet@w)/k0
    tailint=sig*k0*quad(tail,0,1/1000,epsabs=1e-12,points=[1e-6,1e-5,1e-4])[0]
    yinf=Uf/(1+Uf*tailint)
    sinf=0.
    if lam==0:
        aux=quad(lambda a:factors(1/a,screen,temp)[1],0,1/1000,epsabs=1e-12)[0]
        sinf=Vs/(1+Vs*sig*c*scalar*.5*aux)
    # Extend the degenerate phase-space approximation only to bound the
    # neglected integrated pair term in this closure. A single light state
    # remains in both multiplets. All terms are positive.
    delta=toomega((Uf+Vs)**2*25*sig*conv*conv_scale*4/sqrt(pi)*.4*1e3**(-2.5))
    return [toomega(yinf),toomega(sinf),rates(27)[5],rates(27)[4]/rates(27)[2],delta,
            *(toomega(vv*1e-12) for vv in sol.y[1])]
def show(tag,r):print(tag,*['%.8g'%v for v in r])
show('masslight_heavy_N_GeV', [l,M[-1],N])
show('heavy_mix_phase_width_ratioAtL', [*hs(),hs()[2]/hub(1,H0)])
show('min_light_doublet_br_Gamma_H27', [min(prob[:4]),min(width(1e-7,i) for i in range(4))/hub(27,H0)])
show('kf0_ks_kx27', [k0,c*.5,conv*4/sqrt(pi)/27**1.5])
print('tag OmF OmS decayOverH27 conversionOverAnn27 tail_test OmS27 OmS50 OmS100 OmS500 OmS1000')
allcases={}
for tag,kw in [
        ('decoupled',dict(lam=0.,conv_scale=0.)),
        ('stable',dict(lam=0.)),('weak',dict(lam=1e-9)),('mid',dict(lam=1e-8)),
        ('nominal',dict()),('fine',dict(tol=5e-10)),('no_convert',dict(conv_scale=0.)),
        ('more_convert',dict(conv_scale=10.)),('stable_more_convert',dict(lam=0.,conv_scale=10.)),
        ('scalar_half',dict(scalar=.5)),('scalar_twice',dict(scalar=2.)),
        ('thermal',dict(temp=1)),('wave',dict(screen=1)),
        ('joined',dict(temp=1,screen=1)),('joined_fine',dict(temp=1,screen=1,tol=5e-10)),
        ('less_screen',dict(temp=1,screen=.5)),('more_screen',dict(temp=1,screen=2)),
        ('more_thermal',dict(temp=2,screen=1)),('joined_shift',dict(temp=1,screen=1,stress=H1)),
        ('joined_stable',dict(temp=1,screen=1,lam=0.)),
        ('charged',dict(scalar_gap=rad)),('shifted',dict(stress=H1)),('no_extra',dict(stress=0.))]:
    allcases[tag]=s=solve2(**kw);show(tag,s)
assert abs(allcases['decoupled'][0]/solve('sym')[-1]-1)<1e-5
assert abs(allcases['decoupled'][1]/(2*solve('scalar')[-1])-1)<.01
assert abs(allcases['nominal'][0]/allcases['fine'][0]-1)<1e-4
assert allcases['nominal'][-1]<.001

assert abs(allcases['joined'][0]/allcases['joined_fine'][0]-1)<1e-4
show('joined_f_s_k_factors27',factors(27,1,1))
# Numerical independent check of the Maxwell integration.
mu=sqrt((.65*v/2)**2+11*W*(l/27)**2/6)
from math import atan
numeric=quad(lambda u:4/sqrt(pi)*u*u*exp(-u*u)*sqrt(27)/u*atan(2*m*u/(mu*sqrt(27))),0,20)[0]
assert abs(numeric-sqrt(pi*27)*erfcx(mu*sqrt(27)/(2*m)))<1e-10
