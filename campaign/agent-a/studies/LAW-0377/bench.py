"""Finite-force forecast from passive histogram tilting and exact active rival."""
from flint import arb as B, acb as C, ctx
from hashlib import sha256
from pathlib import Path
ctx.prec = 160
print("plan", sha256(Path("benchplan.md").read_bytes()).hexdigest())
def show(label,*args):
    print(label,*(v.str(12) if isinstance(v,B) else v for v in args))
T=B(298)
L=B(65)
force=B('13.80649')*T/L  # k_B in fN nm/K
noise=B(2)/L
N=50000
h=B(7)/5
om=B(1)/2
left=-B(550)/L
def pot(d):
    r=1050+L*d
    return 3*(B.pi()*r/400+B('2.8')).cos()/(r/500-B('0.8'))
def integral(s,p=0,loaded=False):
    # s is relative tilt coefficient times 2. Tail starts at d=30.
    assert abs(s)<B('2.9')
    def f(d,_):
        if loaded:
            # complete the square before integrating in the force-shifted trap
            return d**p*(-(d-s)**2/4-pot(d)).exp()
        return d**p*(-d*d/4-pot(d)).exp()*(s*d/2).exp()
    v=C.integral(f,left,30,rel_tol=B('1e-29'),abs_tol=B('1e-29'))
    assert v.imag.contains(0)
    ans=v.real+B(0,'1e-71')
    assert ans.rad()<B('1e-17')
    return ans
def data(f,g,loaded=False):
    s=g-f
    J,K,M=(integral(s,p,loaded) for p in range(3))
    m=K/J
    v=M/J-m*m
    EY=(f+g+m)/2
    VY=B(1)/2+v/4
    slope=1-VY
    Z=J*(((f+g)**2)/4).exp()
    if loaded:Z*=((s*s)/4).exp()
    return Z,EY,VY,slope
def pole(h,omega):
    return data(h/(1+omega**2),-omega*h/(1+omega**2),True)
z0,y0,v0,k0=data(B(0),B(0))
show("force scale fN, stiffness fN/nm, drive fN",force,force/L,h*force)
show("equilibrium y nm, force fN, cov dimensionless",y0*L,y0*force,k0)
for a in [h,-h]:
    z,y,v,k=data(a,B(0))
    zz,yy,vv,kk=data(2*a,B(0))
    target=data(a,B(0),True)[1]
    alt=pole(a,om)[1]
    delta=y-y0
    assert abs(force*(target-y))<B("1e-8")
    # Influence-function variance, subtract the independent pre/post baseline cleanly.
    # Passive prediction minus *loaded mean*. Same unloaded sample in both changes.
    ratio=z0*zz/(z*z)*(a*a*noise**2).exp()
    sp=force*(ratio*(vv+noise**2+(yy-y)**2)/N).sqrt()
    st=force*((v+noise**2)/N).sqrt()
    sa=force*((pole(a,om)[2]+noise**2)/N).sqrt()
    se=(sp**2+(st if st>sa else sa)**2).sqrt()
    # One percent each, drive, temperature, input coordinate, output coordinate,
    # force scale from restoring slope and independent driven transducer.
    sys=force*(3*abs(a*k)+3*abs(delta))/100
    threshold=10+3*se+sys
    show("h, predicted shift nm, force shift fN, direct fN, linear fN",a,delta*L,delta*force,(target-y0)*force,k0*a*force)
    show("alternate shift fN, discrepancy, susceptibility at target",(alt-y0)*force,abs(alt-y)*force,k)
    show("effective passive n, prediction SE, test SE, rival SE",N/ratio,sp,st,sa)
    show("systematic, guard plus systematic plus three SE, resolves",sys,threshold,bool(abs(alt-y)*force>threshold))
    show("worst Gaussian noise cross bias fN",force*abs(a)*noise**2)
# Stokes timescale and individual run length
drag=6*B.pi()*B('.001')*B('250e-9')
tau=drag/(force/L*B('1e-6'))
show("tau s, 50000 x 15 tau seconds, signed area derivative dimensionless",tau,15*N*tau,2*om)
# Exploratory cross-work square in the same unforced histogram, zero bin width.
l=B(1)/2
def weight(x,y):
    return (-(x*x+y*y)/2-pot(y-x)).exp()
cross=2*pot(B(0))-pot(2*l)-pot(-2*l)
odds=weight(l,l)*weight(-l,-l)/(weight(l,-l)*weight(-l,l))
assert (cross+odds.log()).contains(0)
show("restraint square mixed energy kT, odds, average force difference fN",cross,odds,-cross*force)
show("Gaussian readout noise weight factor",((h*noise)**2/2).exp())
