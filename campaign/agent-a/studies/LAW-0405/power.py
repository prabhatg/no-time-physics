"""Planning power and normalized prediction. Does not fit a cause to the observed residual."""
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
from math import sqrt,log,exp
import sympy as sy
c=norm.ppf(.975)
def power(d):return norm.cdf(d-c)+norm.cdf(-d-c)
req=brentq(lambda x:power(x)-.9,1,5)
s0=1/req
m=.093522763
print('two-sided Gaussian 90%% D, total SD in ppb %.8f %.8f'%(req,s0))
# mu, species, lab and interference. Last coefficient is the rectangle.
X=sy.Matrix([[1,s/2,b/2,s*b/4] for s,b in [(-1,-1),(-1,1),(1,-1),(1,1)]]).applyfunc(sy.nsimplify)
print('rank additive diagonal / three / four, saturated four',X[[0,3],:3].rank(),X[[0,2,3],:3].rank(),X[:,:3].rank(),X.rank())
assert X.rank()==4 and X[[0,3],:3].rank()==2
for j,row in enumerate(X.inv().tolist()):
    print('contrast',j,' '.join(str(i) for i in row))
for g in [0,.1,.2,.3]:
    budget=s0**2-m**2-g**2
    print('species systematic SD, max independent per cell three/four',g,'impossible' if budget<=0 else '%.6f %.6f'%(sqrt(budget/2),sqrt(budget)))
def prior_ratio(s,tau,x):
    # log predictive density difference for normal point null vs extra Gaussian shift
    return exp(.5*log(1+(tau/s)**2)-.5*x*x*(1/s**2-1/(s*s+tau*tau)))
print('case total_SD_ppb power(1ppb) null/free_at_zero null/free_at_one [tau=.3,1,3]')
for case,s in [('historical',.434207561),('historical_scaled',2.5*.434207561),
               ('three_Add',sqrt(2*.2**2+m*m+.1**2)),('four_mean',sqrt(.2**2+m*m+.1**2)),
               ('four_biased',sqrt(.2**2+m*m+.3**2)),('rectangle',.4)]:
    print(case,'%.6f %.6f'%(s,power(1/s)),*['%.6g'%prior_ratio(s,t,x) for t in (.3,1.,3.) for x in (0.,1.)])
# The two-cell response to a lab or species offset is identical for each common prior.
print('equal-prior species/lab BF: 1 for every contrast')
print('max cell SD for rectangle test %.6f'%(s0/2))
# Validate full cross, using common draws for each species and instrument plus random cell noise.
rng=np.random.default_rng(405)
n=262144
noise=rng.normal(0,.2,(4,n))
species=rng.normal(0,sqrt(m*m+.1**2),n)
lab=rng.normal(0,1,n)
rect=rng.normal(0,1,n)
xx=np.array(X).astype(float)
data=noise+xx[:,1,None]*species+xx[:,2,None]*lab+xx[:,3,None]*rect
w=np.array(X.inv()[1,:]).astype(float).ravel()
a=w@data
s=sqrt(.2**2+m*m+.1**2)
print('simulation n size power H1 SE',n,'%.5f %.5f %.5f'%((abs(a)>s*c).mean(),(abs(a+1)>s*c).mean(),a.std()))
assert abs((abs(a+1)>s*c).mean()-power(1/s))<.004 and abs(a.std()-s)<.002
# q->p/mechanical and omega determinations, two independent readout branches
print('matched integrated velocity and phase equal independent SD per arm %.6f'%(s0/sqrt(2)))
print('if log gains .2 ppb per arm, remaining common differential SD %.6f'%sqrt(s0*s0-2*.2**2))
