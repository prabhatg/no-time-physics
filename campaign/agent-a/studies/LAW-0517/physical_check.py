"""Independent LAW-0517 physical checks. No survey data or fitted parameters."""
from math import sqrt

def f(x): return 2*sqrt(x)/(1+x)
def rho(x): return x+f(x)
def pressure(x): return -sqrt(x)*(1+3*x)/(1+x)**2
def cs2(x):
    return (3*x*x-6*x-1)/(2*(1+x)*(sqrt(x)*(1+x)**2+1-x))

# Derive pressure and speed by numerical volume work independently of the forms above.
# V=1 in reference state, conserved rest mass x, total energy E(V)=V rho(x/V).
def check_volume(x):
    def E(v):return v*rho(x/v)
    h=0.0005
    m2,m1,v0,p1,p2=[E(1+k*h) for k in range(-2,3)]
    p=-(m2-8*m1+8*p1-p2)/(12*h)
    bulk=(-m2+16*m1-30*v0+16*p1-p2)/(12*h*h)
    assert abs(p-pressure(x))<1e-9
    assert abs(bulk/(v0+p)-cs2(x))<1e-7

def limit(x):
    return (1+7*x)/(sqrt(x)*(1+x)**2)-1

def xacc(rb):
    L,H=.01,10.
    for _ in range(60):
        u=(L+H)/2
        if limit(u)>rb: L=u
        else: H=u
    return (L+H)/2

threshold=1+2/sqrt(3)
print('cs2=0 at %.9f and baryon/CDM threshold %.9f'%(threshold,limit(threshold)))
for ratio in (0.,.101,.185):
    val=xacc(ratio)
    print('no radiation: baryon/CDM %.4f acceleration begins at x %.9f cs2/c2 %.9f'%(ratio,val,cs2(val)))
    assert (val<threshold)==(ratio>=limit(threshold))
print('x p/rhostar cs2/c2 core energy density fractions at L=2 and L=100')
for x in (.01,.1,.25,.5,1,2,threshold,3,10,100):
    check_volume(x)
    a=[]
    for L in (2,100):
        relative=f(L*x)/(L*f(x))
        assert abs(relative-(1+x)/(sqrt(L)*(1+L*x)))<1e-13
        assert relative<1
        a.append(relative)
    print('%.7f %.7f %.7f %.7f %.7f'%(x,pressure(x),cs2(x),*a))

# At x=1 the high-k characteristic rate in units H for the expanding branch.
# Valid as a principal-symbol diagnosis, not an integrated perturbation solution.
print('x=1 at k_phys*c/H=100 gives instantaneous |omega|/H %.6f'%(100*sqrt(-cs2(1))))

# A fixed effect on m input copies, with no false click for vacuum, has probability
# bounded by 1-|<psi_x|psi_0>|^(2m). This fails to attain f at sufficiently low x.
for m in [1,2,4,8,16,32,64]:
    x=1/(100*m*m)
    ub=1-(1+x)**(-m)
    assert ub<f(x)
    print('copies %d x %.8g upper %.8g target %.8g'%(m,x,ub,f(x)))
