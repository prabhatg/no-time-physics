"""Point and finite-profile predictions, precision budgets and physical audit."""
import numpy as np
from math import sqrt,log,exp
from scipy.special import ndtr
from scipy.stats import norm
o,O,n,N=4960.295,5008.239,6549.86,6585.27
a,b=O/o,N/n
L,c=8208.,299792.458
x=L/sqrt(b)
def closure(w,v=0,edge=L):
    def line(X,z):
        frac=float(X<edge) if not v else ndtr(c*log(edge/X)/v)
        return log(1+z*frac)
    def pair(X,e,f):
        z=X/e-1
        return line(X*f,z)-line(X,z)
    return pair(w,o,a)+pair(a*w,n,b)-pair(w,n,b)-pair(b*w,o,a)
def values(label,*vs):
    print(label,*['%.9g'%v for v in vs])
values('vertices',x,b*x,a*x,a*b*x)
values('redshifts',x/o-1,a*x/n-1,x/n-1,b*x/o-1)
values('breaks_stationary_plateau',L/O-1,L/o-1,1/a)
values('loop_breaks',L/(a*b),L/a,L/b,L)
for w,t in zip([8050,8100,8150,x,8220],[0,log(N/O),log(b),log(o/n),0]):
    assert abs(closure(w)-t)<1e-12
    values('closure_point_100_200_300_500_1000',w,*[closure(w,v) for v in (0,100,200,300,500,1000)])
for shift in (-10.13,10.13):
    values('dipole_shift_100_300',shift,*[closure(x,v,L+shift) for v in [100,300]])
A=np.array([[-1,1,0,0],[0,-1,0,1],[-1,0,1,0],[0,0,-1,1]])
assert np.linalg.matrix_rank(A)==3 and np.all(np.array([1,1,-1,-1])@A==0)
delta=abs(log(o/n))
target=norm.ppf(.995)+norm.ppf(.9)
values('sigma_equal_edges_90pct_size01',delta/2/target)
values('stationary_sigma_90pct_two_calibrations',log(a)/target,log(a)/target/sqrt(2))
values('K_for_one_tenth',delta/10/(4*.0016))
values('threshold',6.62607015e-34*299792458/(8208e-10*1.380649e-23*2.7255))
for q in [x/o,x/n]:
    p=1/q
    values('gain_count_p1_p2_variance_entropy',q,p,p*(1-p),q*(q-1),q*log(q)-(q-1)*log(q-1))
    values('ideal_birth_chance_in_10_seeds',1-p**10)
    values('extra_energy_initial_units',1-1/q)
    values('mass_ratio_two_body_kappa_0.01',sqrt(1-.02))
values('grey_dist_ratio_gain_abs',sqrt(x/o))
values('slope_difference_for_floor',log(1.56/1.33)/log((L+60)/(L-60)))
