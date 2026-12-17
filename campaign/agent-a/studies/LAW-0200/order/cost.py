from flint import arb,ctx
from fractions import Fraction as Q
from shared import get,covers
import numpy as np
ctx.prec=192
p=Q(3,6400)**2
miss=1-arb(p.numerator)/p.denominator
attempts=int((arb('.05').log()/miss.log()).ceil().unique_fmpz())
assert miss**attempts<arb('.05')<miss**(attempts-1)
print('one cover probability',p,'min 95% trials',attempts)
difference=Q(3,8000)
N=int(20/difference**2)+1
assert 1/(difference**2*N)<Q(1,20)
print('phase-assisted Chebyshev sufficient 95%',N)
bound=10**160
print('d n source target upper_tick_1e-160 min_trials_digits_or_more')
for d in (2,4):
 for n in (128,256,512,1024):
    _,r=get(d,n,0)
    c=covers(r)
    # Positive upper path weights, outward fixed point.
    x=np.zeros((n,n),dtype=object)
    for i in range(n):
        if c[:,i].any():
            x[i]=((x[c[:,i]].sum(0)*3+5119)//5120)
        x[i,i]=bound
    u,v=min((int(x[j,i]),(int(i),int(j))) for i,j in zip(*np.nonzero(r)))
    assert 0<u<bound and np.array_equal(x>0,r.T|np.eye(n,dtype=bool))
    # Independent exact reverse recurrence on selected column
    y=[Q(0)]*n
    a,b=v
    y[b]=Q(1)
    for i in reversed(range(b)):
        y[i]=sum((y[j] for j in np.where(c[i])[0]),Q(0))*Q(3,5120)
    assert 0<y[a]<=Q(u,bound)
    cap=(Q(4*u,5*bound))**2
    least=Q(95,100)/cap
    print(d,n,a,b,u,len(str(least.numerator//least.denominator)))
