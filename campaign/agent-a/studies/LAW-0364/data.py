"""Specified-input inequalities. No refit to an observational likelihood."""
from flint import arb as R,ctx
ctx.prec=160
def band(x):
    lo=int(float(x.lower())*1e8)-1
    hi=int(float(x.upper())*1e8)+1
    assert R(lo)/10**8<x and x<R(hi)/10**8
    return '[%.8f,%.8f]'%(lo/1e8,hi/1e8)
def power(x,p,q):return (R(x).log()*p/q).exp()
bath=R('106.75')
ref=R('10.75')
unit=power(ref/bath,4,3)
lim=R('.107')
print('Weyls vectors spectator_real_scalars delta_Neff g_vis_needed')
for W,V,B in [(1,0,0),(2,0,0),(3,0,0),(4,0,0),(0,1,0),(4,1,0),(7,1,0),(0,0,1)]:
    rel=R(W)+(8*V+4*B)/R(7)
    print(W,V,B,band(unit*rel),band(ref*power(rel/lim,3,4)))
print('max occupation 3',band(lim/(unit*3)))
print('minimum visible entropy factor 3',band(power(unit*3/lim,3,4)))
print('thermalized Weyls allowed by limits')
for bound in ['.0876','.0913','.107','.116']:
    cap=R(bound)/unit
    n=int(float(cap))
    assert R(n)<cap<R(n+1)
    print(bound,n)
for n in range(23,31):
    if 3*power(ref/(bath+n),4,3)<lim:
        assert 3*power(ref/(bath+n-1),4,3)>lim
        print('first extra bath scalars',n,band(3*power(ref/(bath+n),4,3)))
        break
print('m_over_H',band(R(2).sqrt()),band(R(6).sqrt()))
# From LAW-0362 Global II across 485-515 MeV at twice quoted input errors.
floor=R('4.214739')
rad=R.pi()/180
print('deg isospin mean_drift half_split, conservative signed contrast floor')
for ib,drift,split in [('0','0','0'),('1','0','0'),('1','1','0'),('1','1','.02'),('1','1','.05'),('2','2','0'),('2','2.3','0')]:
    gap=floor-R(ib)-R(drift)
    if gap<0:gap=R(0)
    c=(rad*gap).cos()
    excess=(rad*R(split)).sin()
    print(ib,drift,split,band(1-(c+excess)**2))
g=(floor-2)*rad
print('safe half-split degrees',band((1-g.cos()).asin()/rad))
# Constructive adversary and calibrated two-dimensional inverse
d=rad*R('.05')
phi=(-R.pi()/2-g)/2
c1=(phi+g+d).cos()
s1=(phi+g-d).sin()
A=phi.cos()*c1+phi.sin()*s1
assert A>1 and (A-g.cos()*d.cos()-d.sin()).contains(0)
u=(d.cos()*c1+d.sin()*s1)/(2*d).cos()
v=(d.sin()*c1+d.cos()*s1)/(2*d).cos()
assert (u-(phi+g).cos()).contains(0) and (v-(phi+g).sin()).contains(0)
print('raw signed contrast at unit modulus, restored',band(2-2*A),band(2-2*(u*phi.cos()+v*phi.sin())))
