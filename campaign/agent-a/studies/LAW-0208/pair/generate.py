from spectral import *
import sys
n,U,rule=map(int,sys.argv[1:])
for i in range(n):
    r=2*(A(2*i+1)/(2*n))**2
    v=form(r,U,rule)
    print(n,U,rule,i,*[int(t.unique_fmpz()) for t in [(v*10**13).lower().floor(),(v*10**13).upper().ceil()]],flush=True)
