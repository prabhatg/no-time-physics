from scipy.stats import binom,beta
from math import log
# Fixed designs. Errors are total variation bounds for the joint event.
def design(p0,p1,n):
    k=int(binom.isf(.01,n,p0))+1
    print('n %d k %d q0 %.6f q1 %.6f size %.10f power %.10f'%(n,k,p0,p1,binom.sf(k-1,n,p0),binom.sf(k-1,n,p1)))
    assert binom.sf(k-1,n,p0)<.01
design(.018264+.01,.20,80)
design(.023673+.01,.20,80)
design(.000075+.005,.069726-.005,200)
# Hypothetical future sample. One-sided exact CP.
L=beta.ppf(.01,16,65)
print('if 16/80 lower %.10f excess %.10f'%(L,L-.028264))
# Recode each correct predicted switch response as one success, conservative power.
# Each filling tested against <=.52 in that direction.
n=40
k=int(binom.isf(.005,n,.52))+1
s=binom.sf(k-1,n,.52)
print('sign n %d k %d size %.10g worst failure %.10g'%(n,k,s,binom.cdf(k-1,n,.96)))
