"""LAW-0501 family 2. Run with Python 3.12. Inputs and scope in mass.md."""
from math import hypot, sqrt, isclose, inf, log
from statistics import NormalDist
from itertools import product

me=9.1093837e-31  # kg, rounded for scale
# Nitsche (2014), Table 4.1c. Only the approximately doubled mass is used as a reading.
ratio=2.
mc=3.8e-35  # kg, approximate scale of the stop-band proxy, not a same-device bare mode
mx=.1*me  # nominal order from Sun et al., arXiv:1508.06698, pp. 5-6
def predictions(p,c,x):
    return p*c+(1-p)*x, 1/(p/c+(1-p)/x)
def fraction(d,g):
    return (1-d/hypot(d,2*g))/2
for p,c,x in product((0,.1,.5,.9,1),(mc,1.,mx),(mc,1.,mx)):
    h,q=predictions(p,c,x)
    assert h>=q*(1-1e-14)
    if p in (0,1) or c==x: assert isclose(h,q,rel_tol=1e-14)
    hh,qq=predictions(1-p,c,x)
    assert isclose(h+hh,c+x,rel_tol=1e-14)
    assert isclose(1/q+1/qq,1/c+1/x,rel_tol=1e-14)
assert predictions(.5,mc,inf)==(inf,2*mc)
h,q=predictions(.5,mc,mx)
print('Nitsche near crossing reference mX/mC %.6f H/mC %.6f Q/mC %.6f approx data %.1f'%(mx/mc,h/mc,q/mc,ratio))
print('X mass required by H relative photon %.6g in electron units %.7g'%((2*ratio-1),(2*ratio-1)*mc/me))
print('sum of photon-normalized curvatures H %.7g Q %.7g approx data %.1f'%(2*mc/h,2*mc/q,2/ratio))
print('minimum H mass in photon units for mX>=.01me and mC<=8e-35 kg %.6g'%((1+.01*me/8e-35)/2))
# Stress finite momentum fit. t is bare photon kinetic energy in meV, g=5 meV.
for t in (.0001,.1,1.,4.):
    c=t
    x=t*mc/mx
    mid=(c+x)/2
    shift=(c-x)**2/(2*(hypot(c-x,10)+10))
    il=(mid-shift)/t
    iu=(mid+shift)/t
    assert isclose(il+iu,1+mc/mx,rel_tol=1e-14)
    print('t_meV %.5f secant LP UP masses/mC %.7f %.7f curvature sum %.8f'%(t,1/il,1/iu,il+iu))
# Design-only, normal errors in a single aggregate log-mass contrast
n=NormalDist()
k=n.inv_cdf(1-.05/6)+n.inv_cdf(.9)
print('single family-2 test k %.6f allowable log sd for 10 percent and H:Q %.6f %.6f'%(k,log(1.1)/k,log(h/q)/k))
# Steger et al., arXiv:1408.1680, Eq.(3), Fig. 3a, Supplement pp. 13-14.
# meV/mm to N, then SI acceleration to mm/ns^2
unit=1.602176634e-19*1e-15
a=36.
def report(name,p,f):
    h,q=predictions(p,mc,mx)
    measured=f*unit/a
    print('%s p %.6f F %.6f m_from_a/me %.7g aH %.7g aQ %.6f a_nom %.6f'%(name,p,f,measured/me,f*unit/h,f*unit/q,f*unit/(5e-5*me)))
    print('X/me upper for H %.7g, C in kg required by Q %.7g'%(measured/(1-p)/me,p/(1/measured-(1-p)/mx)))
p=.75
pe=fraction(-7.4,6)
def force(p):
    return p*13+(1-p)*1.5
report('reported fraction',p,force(p))
report('opposite slope',p,13*p-1.5*(1-p))
report('main-text force',p,10.5)
report('two-mode',pe,force(pe))
# Conservative case, no photon-mass assumption. Take force <=13 meV/mm and X>=.01 me.
print('aH bound %.6f min p for observed acceleration %.8f'%(13*unit/(.1*.01*me),1-13*unit/(a*.01*me)))
# Static common-slope rival that preserves detuning at a single position
print('extra common slope needed for H (meV/mm) %.7g'%(a*predictions(p,mc,mx)[0]/unit-force(p)))
