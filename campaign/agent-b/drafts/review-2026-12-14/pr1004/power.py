from scipy.stats import binom
n,k=1200,851
print("size",binom.sf(k-1,n,2/3),"power",binom.sf(k-1,n,11/15))
