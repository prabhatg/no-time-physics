"""Reanalysis of published clock ratios; external stress tests, no fitted errors."""
from math import hypot,pi,sqrt,log10
from scipy.stats import norm
alpha=1/137.035999206
crit=norm.isf(.025/24)
sep=crit+norm.ppf(.9)
print('z %.7f design %.7f'%(crit,sep))
def score(obs,s,mu,null):
    ll=((obs-null)**2-(obs-mu)**2)/(2*s*s)
    d=abs(mu-null)/s
    power=norm.sf(crit-d)+norm.cdf(-crit-d)
    print('mean %.10g reference %.9g SE %.9g logLR %.9g designSE %.9g power %.9g'%(mu,null,s,ll,abs(mu-null)/sep,power))
X=1.00115965218059
Y=203.3942e3/1233607224.1*(3/16)/alpha**2
seY=Y*hypot(.0016/203.3942,.0013/203.3942,6/1233607224.1)
print('X %.15g expSE 1.3e-13 Y %.10g expSE %.9g light fraction residual %.10g'%(X,Y,seY,4*(Y-X*X/3)))
print('alternate optical %.9g'%(Y*1233607224.1/1233607216.4))
score(X,.01,.0242281798294/2,1.)
score(X,.01,1.,X)
for g,f in [(.0242281798294/2,.000174356109002**2),(1,0),(1,.9978964339),(1,.9877566721),(1,.9609290949)]:
    score(Y,.05,g*g/3+f/4,7/12)
print('QED leading difference in stress SE %.9g'%((Y-7/12)/.05))
# Hubble comparisons; no independence of overlapping aggregates claimed.
ref,err=69.52,.42
for label,x,e in [('V00',73.499,.809),('V08',72.509,1.296),('V13',73.434,1.795),('V09',73.526,.878),('ladder',72.30,.57),('local-LCDM',67.61,.96),('pure-local',71.03,.69),('CMB-SHF',69.07,.44),('CMB',67.24,.35),('BAO',68.51,.58)]:
    print(label,'obs %.3f ratio %.7g difference %.5g z-if-independent %.6g'%(x,x/ref,x-ref,(x-ref)/hypot(e,err)))
lr=72.30/ref
print('adjusted %.9g vs independent %.9g required Pflow/Pcal %.10g Pcal ceiling %.9g mag %.9g'%(lr,72.73/69.37,lr**2,lr**-2,5*log10(lr)))
score(72.30-ref,hypot(.57,err),0.,72.30-ref)

from math import sin
lam=lambda n:4*sin(pi*n/16)**2
print('stiffness control 1 altered %.8f'%(1+.1*(lam(4)-lam(1))))
assert 1.039<lr<1.041
