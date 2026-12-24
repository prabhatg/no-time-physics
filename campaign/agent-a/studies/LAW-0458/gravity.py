"""Breit-frame impulse ansatz and matched, mass-only MIT control."""
from math import pi,sqrt,hypot,log
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.special import spherical_jn as j
from scipy.stats import norm
from release import calc
import numpy as np
M=.93827209
h=.1973269804
a=h/M
mr=5/sqrt(8)
R=mr*a
x=brentq(lambda t:j(0,t)-j(1,t),1,3)
L=4*x*a
def normq(t):return j(0,x*t)**2+j(1,x*t)**2
def integ(f):return quad(lambda t:t*t*f(t),0,1,epsabs=1e-12)[0]
I=integ(normq)
r2=integ(lambda t:t*t*normq(t))/I
Da=(4*x)**2*(r2-.6)/4
ga=5/3*integ(lambda t:j(0,x*t)**2-j(1,x*t)**2/3)/I
node=brentq(lambda t:normq(t)/(3*I)-1,0,1)
rm=L*sqrt(.75*r2+.15)
rA2=rm**2+1.5*Da*a*a
print('wall R MIT x R charge energy D gA node_fm',R,x,L,L*sqrt(r2),rm,Da,ga,node*L)
assert abs(integ(lambda t:normq(t)/(3*I)-1))<1.e-12
assert -1.15<Da<-1.14
for t in [0,.1,.5,1.,2.]:
    u=sqrt(t)*R/h
    J=1.5*j(1,u)/u if u else .5
    tau=t/(4*M*M)
    A=(j(0,u)+2*tau*J)/(1+tau)
    print("wall Q2 A J D",t,A,J,0)
# One-dimensional comparisons. Fixed models with only the common mass calibration.
def test(label,y,sd,p,q):
    z=(p-y)/sd
    w=(q-y)/sd
    print(label,'data sigma wall bag lnLwall/peak lnLbag/peak lnBF',*[round(float(v),7) for v in (y,sd,p,q,-.5*z*z,-.5*w*w,.5*(w*w-z*z))])
test('charge',.84075,.00064,R,L*sqrt(r2))
test('axial',1.2754,.0013,1/3,ga)
test('gap10percent',1232-1000*M,.10*(1232-1000*M),436.21307575,0)
test('gapRelax',1232-1000*M,.10*(1232-1000*M),352.18411208,0)
for label,y,s in [('dipole',-3.87,.97),('z',-3.35,.58),('dispersion',-3.38,.35)]:
    test(label,y,s,0,Da)
test('dispTrace',.97,.03,R,L*sqrt(.6))
# Trial shares common to both models. Not QCD operator matching.
f=.5
test('latticeDg',-2.57,.84,0,f*Da)
test('latticeDq',-1.30,.49,0,(1-f)*Da)
test('BEGd1',-2.04,hypot(.14,.33),0,1.25*(1-f)*Da)
for label,r,sr,m,sm,c,sc in [('holo',.755,.035,1.575,.059,-.45,.132),('GPD',.472,.042,2.71,.19,-.20,.11)]:
    test(label+'RM',r,sr,R,rm)
    test(label+'mA',m,sm,sqrt(18)*h/R,sqrt(18)*h/sqrt(rA2))
    test(label+'Cg',c,sc,0,f*Da/4)
print("tension GeV^3",1/(8*pi*sqrt(2)*(R/h)**3))
# log R and log sigma from radius and independent equilibrium mass readouts.
J=np.array([[1.,0.],[0.,.2]])
print("Fisher logR logsigma independent 1pct",*((J.T@J)/.01**2).flatten())
# One-sided positive contours tabulated by 0389. Do not combine ranges.
data=np.loadtxt("lee.tsv",skiprows=1)
for ward in [False,True]:
    _,_,_,_,D,beta=calc(ward)
    alpha=4*beta/3
    for L,y,s,upper in data:
        t=(alpha*y-alpha*alpha/2)/s**2
        # flat amplitude multiplier in [-2,2], conditional fixed-range proxy
        z=log(sqrt(2*pi)*s/(4*alpha)*(norm.cdf((2*alpha-y)/s)-norm.cdf((-2*alpha-y)/s)))+.5*(y/s)**2
        print('Ward range R upper95 lnLR lnBFflex',int(ward),L,round(L*sqrt(D),4),upper,round(t,6),round(z,6))
for tide in (3.1e-6,1.e9):
    print('tidal rate bound_eV',tide,1.e9*M*(R*1.e-15/299792458)**2*tide)
print('MICROSCOPE eta=1e-15 logLR',(-1.5-.5)/(2.3**2+1.5**2))
