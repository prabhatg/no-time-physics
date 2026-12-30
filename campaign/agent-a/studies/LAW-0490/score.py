"""Summary data only. Gaussian likelihoods conditional on the indicated variances."""
import csv
from math import erfc,sqrt,hypot,log,exp,expm1,erf
from statistics import NormalDist
D={r['id']:(float(r['reading']),float(r['error'] or 0)) for r in csv.DictReader(open('inputs.csv'))}
N=NormalDist()
crit=N.inv_cdf(.995)
print('five slots. two-sided alpha .01 each. zcrit %.8f'%crit)
print('old independent chance of any miss %.6g'%(1-erf(sqrt(2))**7))
def score(name,y,s,u,t,e=0):
    s0,s1=hypot(s,e),hypot(s,e*t/u) if u else s
    z0,z1=(y-u)/s0,(y-t)/s1
    p=erfc(abs(z0)/sqrt(2))
    power=N.cdf((u-crit*s0-t)/s1)+N.cdf((t-u-crit*s0)/s1)
    print('%s z0 %.6g p %.6g Bonf %.6g pair mean %.9g z1 %.5g logLR(0/1) %.5g power %.9g'%(
        name,z0,p,min(1,5*p),t,z1,log(s1/s0)+(z1*z1-z0*z0)/2,power))
    assert abs(z0)<crit and abs(z1)>crit
g=1/sqrt(1-D['beta'][0]**2)
score('Li excess',*D['li'],0,1/g-1)
print('Li gamma, delta and propagated sigma',g, D['li'][0]/log(g),D['li'][1]/log(g))
for k in ['plus','minus']:
    y,s=D[k]
    t,e=D['mu0']
    score(k,*D[k],t,t*D['ring'][0],e)
    print('ratio %.8g delta %.6g sigma %.6g'%(y/t,-log(y/t)/log(D['ring'][0]),hypot(s/y,e/t)/log(D['ring'][0])))
    # Alternative errors scaling with the predicted lifetime instead of fixed observed errors.
    print('pair residual scaling total error with predicted mean', (y/(t*D['ring'][0])-1)/hypot(s/y,e/t))
for f in ['e','w']:
    (G,dG),(K,dK),(O,dO)=[D[f+k] for k in 'gko']
    print(f,'h',(O-G)/K,'residuals and sums of widths, h=1,2',[(O-G-h*K,dO+dG+h*dK) for h in (1,2)])
for r in ['Fe','Fe_alt']:
    print('rotor',r,'k and width',D[r],'residuals', [D[r][0]-h/2 for h in (1,2)])
a,b=D['EC']; c,d=D['pos']
print('GSI ratio %.7g diagonal sigma %.7g range under unknown covariance %.7g %.7g'%(a/c,a/c*hypot(b/a,d/c),a/c*abs(b/a-d/c),a/c*(b/a+d/c)))
y,s=D['R']; t,e=D['theory']; B=D['boost'][0]
for f in (1,1/B):
    z=(y-f*t)/hypot(s,f*e)
    print('theory-conditioned only. ratio %.8g z %.6g extra sigma on ratio to reach %.5g at most %.6g'%(f*t,z,crit,sqrt(max(0,((y-f*t)/crit)**2-s*s-(f*e)**2))))
print('implied rest odds',y,B*y,'extra efficiency ratio',B*y/t)
for x in (1e-8,.1,1,10):
    q=lambda g:-expm1(-x/g)
    print('overlap %.6g Poisson %.8g race %.8g'%(x,q(B)/q(1),(1+x)/(B+x)))
