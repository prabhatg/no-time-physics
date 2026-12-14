"""Exploratory square orientifold cover. M0=1 for spacing of lifted fixed points."""
# Load the definitions in surface.py. Its deterministic reference table is regenerated.
from surface import integral
from functools import lru_cache
import csv
@lru_cache(None)
def H(r):
    # Beyond r=40 use the exponential majorant in the report, not a fit.
    return integral(r)[0] if r<=40 else 0.
def square(x,N):
    total=0.
    for i in range(-N,N+1):
        for j in range(-N,N+1):
            r=round((x-i)**2+j*j,12)
            total+=(2+4*H(r))/r**2
    # x<=1. Tail from lattice shells k>N, distance >=k-1.
    bound=24/(N*N)*(1-1/(N+1))**(-4)
    return total,bound
with open('lattice.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['z','center_only','square_24','square_64','tail_64','square_128','tail_128'])
    vals={}
    for x in (.1,.2,.25,.3,.4,.49,.5,.51,.6,.8):
        a,ba=square(x,24)
        b,bb=square(x,64)
        c,bc=square(x,128)
        assert a<b<c<a+ba and c<b+bb
        vals[x]=c,bc
        row=[x,(2+4*H(x*x))/x**4,a,b,bb,c,bc]
        print('lattice',*row)
        w.writerow(['%.13g'%v for v in row])
    for x in (.2,.4,.49):
        v,e=vals[x]
        assert abs(v-vals[1-x][0])<e
    print('compact doubling, .2 to .4',vals[.4][0]/vals[.2][0])
