"""Independent QED observable bridges. Inputs and limitations in running.md."""
from math import log, pi, sqrt, hypot
from statistics import NormalDist
import numpy as np
from numpy.polynomial.legendre import leggauss

# CODATA 2006, Table with Eqs. (265)-(274). NIST-97 (266), pre-2019 SI
inv, dinv = 137.0360037, .0000033
alpha = 1/inv
r = alpha/pi
me = .000510999 # GeV
q1,q2 = 1.81,6.07 # GeV^2, positive Q^2 = -t
# OPAL hep-ex/0505072, section 9
obs,sig = .00440,hypot(.00058,.00043,.00030)
sm,ds,ds_max,lep = .00460,.00008,.00023,.00202
z = NormalDist().inv_cdf(.975)
design = z+NormalDist().inv_cdf(.9)
# Fan et al. PRL 130 (2023), Eq. 6. g/2 - 1.
moment, dm = .00115965218059, .00000000000013
# Vacuum polarization from one new unit charged Dirac taste
C=119/36-pi*pi/3
def check(n):
    v,w=leggauss(n)
    x,w=(1+v)/2,w/2
    u=x*(1-x)
    def vp(Q,m):
        return 2*r*np.sum(w*u*np.log1p(Q*u/m**2),axis=-1)
    delta=vp(q2,me)-vp(q1,me)
    # Magnetic moment insertion with Q^2 = m_e^2 x^2/(1-x).
    def mag(m):
        return r*np.sum(w*(1-x)*vp((me**2*x**2/(1-x))[:,None],m))
    b=np.sum(w*(1-x)*(vp((me**2*x**2/(1-x))[:,None],me)/r)**2)
    return delta,mag(me),mag(100*me),b
d0,a0,h0,b0=check(128)
d,ae,h,b=check(256)
print('spacelike increment %.12g  leading log %.12g' % (d,r/3*log(q2/q1)))
print('moment direct %.12g  exact %.12g  mass ratio 100 %.12g' % (ae,C*r*r,h))
assert abs(d/d0-1)<1e-9 and abs(d/(r/3*log(q2/q1))-1)<1e-6
assert abs(ae/(C*r*r)-1)<2e-8 and abs(ae/a0-1)<5e-8 and abs(h/(r*r/450000)-1)<.005
print('OPAL obs %.8g sd %.8g one-sided upper %.8g electron equivalents %.7g' % (obs,sig,obs+z*sig,(obs+z*sig)/d))
for N in (1,2,3,4):
    pred=4*N*d
    added=sm+(4*N-1)*d
    print('N %d only electrons %.9g z %+.6f bias to limit %.7g 90pct design SD %.7g' % (N,pred,(pred-obs)/sig,max(0,pred-obs-z*sig),max(0,pred-obs)/design))
    print('N %d SM plus extra %.9g z %+.6f z-stress %+.6f' % (N,added,(added-obs)/hypot(sig,ds),(added-obs)/hypot(sig,ds_max)))
print('SM %.9g z %+.6f lepton %.9g z %+.6f' % (sm,(sm-obs)/hypot(sig,ds),lep,(lep-obs)/sig))
# Conditional profile log likelihood ratio for two fixed means with common observation error only
for val in (4*d,8*d,sm+3*d):
    print('pred %.9g ln(L/L_SM) %.7g' % (val,((sm-obs)**2-(val-obs)**2)/(2*sig**2)))
print('single-extra-pair slope stress %.8g' % (11e-5*log(q2/q1)/2))
assert 4*d<obs+z*sig<8*d and sm+3*d>obs+z*hypot(sig,ds_max)
# Aoyama et al., 1712.06060 Eqs. (6)-(8), unit charge one electron
c2=-.328478965579193
c3=1.181241456587
# Aoyama q-type (no closed loops), approx six decimals. Two loops in
# separate fermion bubbles can only give two one-loop VP insertions here.
quenched=.904979
assert abs(b/b0-1)<1e-6 and b>2*C*C
def cthree(n):
    return quenched+n*(c3-quenched)+n*(n-1)*b
print('cubic n^2 bubble %.8g c3(1) %.8g c3(4) %.8g' % (b,cthree(1),cthree(4)))
def a_fit(i,Nextra):
    t=1/(pi*i)
    return .5*t+(c2+Nextra*C)*t*t+cthree(1+Nextra)*t**3
def match(Nextra):
    lo,hi=136.,139.
    for _ in range(65):
        mid=(hi+lo)/2
        if a_fit(mid,Nextra)>moment: lo=mid
        else: hi=mid
    return (hi+lo)/2
print('moment obs %.14g  Hall contribution to sd %.8g' % (moment,abs(a_fit(inv+dinv,0)-a_fit(inv,0))))
for K in [0,3,7,11]:
    pred=a_fit(inv,K)
    print('new tastes %2d a_e %.13g residual %+.8g fitted inverse %.10f quartic repair %+.8g' % (K,pred,pred-moment,match(K),(moment-pred)/r**4))
print('two-loop extra VP only %.9g' % (3*C*r*r))
print('3 extra fractional inverse shift %.8g' % (match(3)/inv-1))
assert abs(a_fit(inv,0)-moment)<2e-10 and a_fit(inv,3)-moment>2.5e-7
assert abs(match(3)-inv)>.029
