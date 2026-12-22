from transfer import build,mu,np
from scipy.stats import binom
from scipy.special import ndtr
A,B,V=build(mu)
p=abs(V[2,0])**2;q=abs(V[0,2])**2
print('reciprocal ub, symmetric ub %.8g %.8g'%(p,q))
print('sigma difference goal %.8g'%((p-q)/3.241515))
for n in range(1,101):
    k=int(binom.ppf(.95,n,.5))+1
    if binom.sf(k-1,n,p/(p+q))>=.90:
        print('conditional pairs %d need %d size %.6f power %.6f'%(n,k,binom.sf(k-1,n,.5),binom.sf(k-1,n,p/(p+q))))
        print('mean inclusive quark decays %.3f'%(3*n/(p+q)))
        break
for n in [16,32,64]:
    # ideal X quadrature cannot tell signs. Y sign measurement, majority, fair ties
    prob=.5+np.sqrt(3)/4
    print('qutrit Y sign N %d error %.5g'%(n,binom.cdf(n//2-1,n,prob)+.5*binom.pmf(n//2,n,prob)))
print('suppression v^2/M_I^2 %.8g'%((246/513974356.2636227)**2))
# Tilt control. Measure branch purity with a SWAP between two independent copies.
from math import log
p=[2/3,1/6,1/6]
h=-sum(a*log(a) for a in p)
print('tilt h %.8f internal ruler %.8f'%(h,2.5-h/(2*log(3))))
for n in range(1,1001):
    k=int(binom.ppf(.95,n,2/3))+1
    if binom.sf(k-1,n,.75)>=.9:
        print('SWAP pairs %d threshold %d size %.6g power %.6g'%(n,k,binom.sf(k-1,n,2/3),binom.sf(k-1,n,.75)))
        break
