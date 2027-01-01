"""Gate 1. Magnitudes and H in km/s/Mpc. Source tables in anchor.md."""
from math import exp, log, log10, hypot, sqrt
from statistics import NormalDist
from scipy.special import digamma
G=NormalDist()
z95=G.inv_cdf(.975)
alpha=.025/64
zc=G.inv_cdf(1-alpha/2)
d90=zc+G.inv_cdf(.9)
k=5/log(10)
L, R, sL, sR=72.30,69.52,.57,.42
delta=k*log(L/R)
base,sb=73.499,.809
print('alpha',alpha,'critical %.7f sum %.7f'%(zc,d90))
print('ratio %.8f shortening %.8f mag %.8f minimumSE95 %.8f'%(L/R,1-R/L,delta,delta/z95))
for n,v in [('V08',72.509),('V09',73.526),('V13',73.434),('V10',73.609),('V11',73.337),('V12',73.084),('V16',73.754),('V17',73.002)]:
    print(n,'%.3f signed change %+.3f'%(v,v-base))
def score(name,effect,err):
    # Test X~N(0,err^2) at X=effect. Power at the same fixed effect.
    z=abs(effect/err)
    prob=G.cdf(z-zc)+G.cdf(-z-zc)
    print(name,'effect %+.7f SE %.7f 95half %.7f z %.5f logLR %.6f power %.6f SE90 %.7f'%(effect,err,z95*err,z,-.5*z*z,prob,abs(effect)/d90))
for r in [-1,0,1]:
    se=k*sqrt((sL/L)**2+(sR/R)**2-2*r*sL*sR/(L*R))
    score('contrast-mag-rho'+str(r),delta,se)
score('contrast-H',L-R,hypot(sL,sR))
score('V00-max-common',delta,k*sb/base)
assert delta>z95*k*sb/base
score('SH0ES-anchors',delta,k*.007)
score('SH0ES-total',delta,k*.0135)
# Conservative convex weight stresses. Largest geometry and differential ZP.
stress=max([.012+.001,.010+.001,.015+0])
score('fully-aligned-geometry-ZP',delta,k*stress)
sn=.15/73.04
score('plus-SN-stress',delta,k*(stress+sn))
subtotal=max([.014,.010,.018])
score('all-anchor-subtotals-plus-SN',delta,k*(subtotal+sn))
print('LMC magSE %.8f N4258 magSE %.8f'%(hypot(.004,.026),.032))
print('JWST absolute offset envelope 95 %.6f'%(.01+z95*.03))
# Different independent routes under the LDN linearized block assumptions.
v,sv,d,sd=73.633,.841,71.77,3.01
iv,idm=(v/sv)**2,(d/sd)**2
w=iv/(iv+idm)
mix=v**w*d**(1-w)
print('no-maser weight %.8f reconstructed %.6f SE %.6f'%(w,mix,mix/sqrt(iv+idm)))
assert abs(mix-base)<.01 and abs(mix/sqrt(iv+idm)-sb)<.003
obs=k*log(v/d)
err=k*hypot(sv/v,sd/d)
score('V15-minus-maser-mag',obs,err)
score('same-contrast-if-true-bias',delta,err)
score('V15-max-common',delta,k*sv/v)
print('required mag on V15 for same mixed ratio %.7f'%(delta/w))
offset=.5*(log(6)-digamma(6))
print('illustrative pure and mixed six-state ratios %.8f %.8f'%(exp(offset),exp(w*offset)))
# Shift common to *both* telescopes leaves their difference invariant.
for q in (-delta,0,delta):
    assert abs(((q-.01)-q)+.01)<1e-14
assert abs(10**(delta/5)*R-L)<1e-12
# Narrower cap if the identical, additive mode appears in every anchor.
score('equal-loading-subtotal-plus-SN',delta,k*(min([.014,.010,.018])+sn))
dominant=(delta/(k*z95)-sn-.014)/(.018-.014)
print('minimum N4258 weight for broad-stress compatibility %.7f'%dominant)
print('extra independent sigma to reach 95 %.7f'%sqrt((delta/z95)**2-(k*sb/base)**2))
score('SH0ES-reported-total',delta,k*1.04/73.04)
