from cavity import modes,np
from scipy.stats import sem
rng=np.random.default_rng(33013)
# Quadrature variation, not a change in the intensity per physical length
# Recompute the rms at multiple spectral cutoffs. Calibrated rod error
# at each resolution is independent of QFT vacuum variance.
for n in [8,16,32,64]:
    E,om,w,t,B,X=modes(n,0.)
    W=w(0.)/(1+(.12*om)**2)**6
    L,H=[np.sqrt(W@((B[:,1]+xi*X[:,1])**2)) for xi in [0,1/6]]
    counts=rng.poisson(4000/n,size=(2048,n))
    total=counts.sum(1)/4000
    print(n,'rms base improved ratio counted baseline SE',L,H,H/L,total.mean(),sem(total))
    assert abs(total.mean()-1)<5*sem(total)
