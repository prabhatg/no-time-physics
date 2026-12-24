"""Independent blocks only. Do not pool pairs within blocks."""
from fractions import Fraction as F
from scipy.stats import binom
from counter import load
for n in range(2,9):
    weight=F(n-1,2*n-1)
    empty2=weight/4
    print("N",n,"empty pair",empty2,"excess",empty2-F(1,16))
print("asymmetric empty pair",F(int(load()[:,:,:,0,0,:].sum()),120*512))
n=1000
k=int(binom.isf(.001,n,1/16))+1
print("pair threshold",k,"of",n)
for rate in [1/16,1/10]:
    print("p %.6f rejection %.9g"%(rate,binom.sf(k-1,n,rate)))
# On 001 or its cyclic translates orient the two majority sites as A,B.
n=250
k=int(binom.isf(.001,n,.5))+1
print("orientation threshold",k,"of",n)
for rate in [.5,7/11]:
    print("A share %.6f rejection %.9g"%(rate,binom.sf(k-1,n,rate)))
