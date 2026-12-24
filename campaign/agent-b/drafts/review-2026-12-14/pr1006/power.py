from scipy.stats import binom
n,k=3000,2080
print("size",binom.sf(k-1,n,2/3),"power at 5/7",binom.sf(k-1,n,5/7))
