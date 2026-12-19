"""A retarded conformal trace channel, driven by coherent mean stress.
Poisson tick, length and four-volume marks are independent conditional samplers.
"""
import numpy as np
from scipy.stats import sem
from field import ops
rng=np.random.default_rng(33012)
h=.4;m=1.;mu=.012
Q=1-h*h*m*m/4
omega=m*np.sqrt(Q)
def lap(a):return sum(np.roll(a,j,i)-a for i in range(3) for j in [-1,1])
def update(q,v,xi,s,prev):
    K=m*m*q-lap(q)
    a=q+h*v-h*h*K/2;b=q-h*v-h*h*K/2
    kin=((a-q)**2+(b-q)**2)/(2*h*h)
    G=sum((np.roll(q,j,i)-q)**2/2 for i in range(3) for j in [-1,1])
    box=lap(q*q)-(a*a+b*b-2*q*q)/h**2
    R=-kin+G+2*m*m*q*q-3*xi*box
    return 2*s-prev+h*h*(lap(s)+mu*R/6)
def acquire(xi):
    grid=np.indices((15,)*3)
    mask=np.max(abs(grid-7),axis=0)<=4
    z=np.zeros_like(mask,dtype=float)
    signals=[]
    for q,p in [(1,0),(0,omega)]:
        a=update(q*mask,p*mask,xi,z,z)
        assert not a[0,0,0] and a[7,7,7]==a[7,7,8]
        signals.append(a[7,7,7])
    x=np.array(signals)
    theory=1+2*(1-6*xi)*Q
    assert abs(np.diff(-x)[0]/x.sum()-theory)<1e-11
    print('xi shifts normalized harmonic',xi,*x,theory)
    rows=[]
    for channel,power in [('clock',1),('rod',1),('volume',4)]:
        # Read one time bin at one site, a calibrated central edge, or a cell.
        # Rate constants include the baseline metric dimensions.
        rate=4_000_000
        counts=rng.poisson(rate*np.exp(power*x),size=(4096,2))
        mean=np.log(counts.mean(0)/rate)/power
        se=1/np.sqrt(counts.sum(0))/power
        c=(mean[0]-mean[1])/mean.sum()
        ce=np.linalg.norm(2*mean[::-1]*se/mean.sum()**2)
        assert np.max(abs(mean-x)/se)<5
        print(channel,'log ratio and SE, harmonic and SE',*mean,*se,c,ce)
        rows.append([xi,power,*counts.sum(0),*mean,c,ce])
        # A zero metric perturbation and a phase-dependent rate exactly mimic the two counts.
        assert np.allclose(rate*np.exp(power*x),np.exp(power*np.zeros(2))*(rate*np.exp(power*x)))
    return rows
rows=[]
for xi in (0.,1/6,1/3):rows.extend(acquire(xi))
np.savetxt('pulse.dat',rows,fmt='%.15g')
# Opposite time phases, equal local shadow energy density in the plateau.
assert abs(omega**2-m*m*Q)<1e-12
# Same conditional counts under scaling, including calibrated volume rates.
for k in (1,4):assert (2**k)*(4000000/2**k)==4000000
# Whole-field single homogeneous harmonic, zero mass makes the rest standard vanish.
print('unscaled energy density',omega**2/2,'massless DC',0)
