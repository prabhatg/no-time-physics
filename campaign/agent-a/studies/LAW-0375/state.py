"""Closed energy and spectral consistency for a point atom. Independent Arb check."""
from flint import arb as R, ctx
ctx.prec=400
h=R('6.62607015e-34')
c=R(299792458)
u=R('1.66053906892e-27')
du=R('5.2e-37')
freq={'87':R('429228004229872.992'),'88':R('429228066418007.008')}
amu={'87':R('86.9088775'),'88':R('87.9056125')}
def say(s,*vals):
    print(s,*(v.str(12) for v in vals))
def exact(x,y):
    assert (x-y).contains(0) and abs(x-y)<R('1e-75')
def r0(id):
    return h*freq[id]/(u*amu[id]*c*c)
def ratio(a):
    return a/(1+a)
def etafrom(x):
    return 2*x/(2+x)
for id in freq:
    x=r0(id)
    rbox=h*(freq[id]+R(0,1))/((amu[id]+R(0,'2.4e-6'))*(u+R(0,2*du))*c*c)
    frac=ratio(rbox)
    say('Sr'+id+' r, f, f under input box, doublet Hz',
        x,ratio(x),frac,freq[id]*(x/2)*(1+1/(1+x)))
    if id=='87':
        for label,m,s in [('Skytree','1.4','9.1'),('latitude','4.3','4.6')]:
            l,t=[(R(m)+sign*2*R(s))*R('1e-5') for sign in (-1,1)]
            elo,ehi=etafrom(frac*l),etafrom(frac*t)
            say(label+' beta low, high, conditional signed eta low, high',l,t,elo,ehi)
            assert elo>-R('5e-15') and ehi<R('5e-15')
    else:
        upper=(R('.6')+2*R('1.2'))*R('1e-5')
        say('Sr88 direct abs eta envelope, implied abs beta envelope',
            upper,2*upper/((2-upper)*frac))
def centers(x):
    # Rest-frame frequencies in units of the local clock frequency.
    a=1+x/2
    e=(1+x/2)/(1+x)
    exact(a/e,1+x)
    exact(2*a*e/(a+e),R(1))
    # Check both 1-photon mass shells without using a/e.
    exact((1+x*a)**2-(x*a)**2,(1+x)**2)
    exact((1+x-x*e)**2-(x*e)**2,R(1))
    return a,e
def observed(F,v,t=R(0)):
    z=(1-(v*v+t*t)/(c*c)).sqrt()
    return [F*z/(1+sign*v/c) for sign in (-1,1)]
def geomean(F,v,t=R(0)):
    a,b=observed(F,v,t)
    return (a*b).sqrt()
def local(x,factor=R(1),td=R(0)):
    a,e=centers(x)
    return geomean(factor*a,R(3),td)/geomean(factor*e,R(-2))
def bragg(x):
    q=((1+x*x).sqrt()-1)/x
    exact(2*q/(1-q*q),x)
    return q
r=r0('88')
f=ratio(r)
A=local(r)
exact(A,1+r)
Q=bragg(r)
say('Sr88 Bragg Q, recoil Hz',Q,Q*freq['88'])
d=R('1e-6')
q=R('.287945')
sources={'Earth':('0.28533517149595','9.81'),
         'Ti':('0.28667192089274','1e-7'),
         'Pt':('0.28888919448594','1e-7')}
for source,(charge,grav) in sources.items():
    g=R(grav)
    w=2*d*d*R(charge)
    sigma=w*g/(c*c) # static constant derivative over 1 m
    beta=(1-q)*w/(1+q*w)
    charge_e=(q+r)/(1+r)
    ge=g*(1+charge_e*w)
    gg=g*(1+q*w)
    eta=2*(ge-gg)/(ge+gg)
    exact(ge-gg,gg*f*beta)
    exact(eta,etafrom(f*beta))
    top=r*((1-q)*sigma).exp()
    Rhigh=local(top,R('1.01'))
    J=(Rhigh/A).log()
    exact(J,((1+top)/(1+r)).log())
    exact(J,((1+2*bragg(top)/(1-bragg(top)**2))/A).log())
    # Integrated ge-gg, holding the variation of q_e across the interval
    exact(J,((q*sigma).exp()+r*sigma.exp()).log()-A.log()-q*sigma)
    assert abs(c*c*J-(ge-gg))<abs(ge-gg)*R('1e-26')
    # A common local gain cancels, unlike differential gains.
    exact((local(r,R('1.01'))/A).log(),R(0))
    exact((local(r)*J.exp()/A).log(),J)
    # A real conservative perturbation giving exactly the same mass ratio.
    dressed_r=r+r*(((1-q)*sigma).exp()-1)
    exact(local(dressed_r),Rhigh)
    say(source+' beta, ge-gg (m/s^2), eta, log double ratio (1 m)',beta,ge-gg,eta,J)
    if source=='Earth':
        assert R('1e-25')<eta<R('1e-22') and upper>eta*10**15
        trans=(local(r,td=R('.001'))/A).log()
        assert abs(trans)>J
        # Two heights, two lines and both directions, N per setting.
        phase=2*R.pi()*freq['88']*J
        per=2/(phase**2)
        say('transverse bias, phase scale at 1 s, total independent atoms at SNR 1',
            trans,phase,8*per)
        say('MZ k_eff T^2 delta g, at 813.4276 nm and T=5 ms',
            4*R.pi()/R('813.4276e-9')*R('.005')**2*(ge-gg))
        say('excitation gap change (Hz) to imitate J at fixed ground mass',
            freq['88']*(((1-q)*sigma).exp()-1))
bad=Q*(1+R('1e-6'))
miss=2*bad/(1-bad**2)/r-1
assert miss>R('.999e-6') and miss<R('1.001e-6')
say('Bragg curvature gain 1ppm, offset in inferred r relative to doublet',miss)
print('mass shells, Doppler, local common gain cancellation, finite gradient, rival checks passed')
