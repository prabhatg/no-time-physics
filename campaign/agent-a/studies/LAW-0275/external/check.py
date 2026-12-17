from constraints import *
from scipy.integrate import quad
from sympy import Matrix

# Exact positive definiteness at the precision transcribed
m=Matrix(np.rint(100*corr).astype(int).tolist())
assert m == m.T
pivots=[m[:i,:i].det() for i in range(1,7)]
print('leading minors of 100*correlation', *pivots)
assert min(pivots)>0
dm = 3.1
b,sig = cmb_distance(dm)
print('CMB central DM/rd, B and width at DM=3.1',*(f'{x:.9f}' for x in [dm*b,b,sig]))
assert abs(logL(1/mean,dm,b))<1e-20
d=np.linalg.cholesky(cov)
np.testing.assert_allclose(sn(1/(mean+d.T)),-.5,rtol=1.e-12)
assert np.all(np.isneginf(logL(-1/mean,dm,b)))
assert np.isneginf(cmb(0,b))
for sign in (-1,1):
    loss=cmb(dm,100*ratio/(dm*(theta+sign*error)))
    assert abs(loss+.5)<1e-10
    print('sign, change in rstar/rd, penalty at fiducial',sign, .001*sign, f'{cmb(dm,b,ratio*(1+sign*.001)):.6f}')
for k in [1,3,5]:
    dev=max(abs(cmb(dm,b+sign*k*sig)+k*k/2) for sign in (-1,1))
    print('linearization at +/- sigma, max absolute delta log L',k,f'{dev:.7f}')
    assert dev<.04
# Unit-peak angle Gaussian, measured in width units, near the peak.
area=quad(lambda x:np.exp(cmb(dm,b+x*sig)),-12,12,epsabs=1e-12,epsrel=1e-12)[0]
print('integral ratio over +/- 12 widths',f'{area/np.sqrt(2*np.pi):.9f}')
assert abs(area/np.sqrt(2*np.pi)-1)<1e-6

# A smooth null direction between all sampled redshifts
# 1/E(z) is perturbed by a compact derivative with zero integral and endpoint values.
a,b1=.35,.51
def pert(z):
    x=(z-a)/(b1-a)
    return 30*x*x*(1-x)**2*(1-2*x) if 0<x<1 else 0.
def fid(z):
    return (.3*(1+z)**3+.7)**(-.5)
def twin(z):
    return fid(z)+.1*pert(z)
assert all(twin(v)==fid(v) for v in z)
assert abs(quad(pert,a,b1)[0])<1e-12
print('undetected shift in inverse expansion at z=.39',f'{twin(.39)-fid(.39):.8f}')
print('undetected distance shift at z=.39',f'{.1*quad(pert,a,.39)[0]:.8f}')
