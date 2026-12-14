"""High-precision Jacobi recurrence at the nearly degenerate center modes."""
from bounds import *
mp.mp.dps=180
def boundary(L,E,delta=0):
    x=[mp.mpf(1)];last=0
    for i in range(2*L-1):
        nxt=(-E*x[-1]-last)/(mp.mpf('.25') if i%2==0 else 1)
        last=x[-1]*(mp.mpf('.25') if i%2==0 else 1)
        x.append(nxt)
    return (delta-E)*x[-1]-last,x
for L in [22,25,41,89]:
    a=mp.mpf('.25'); est=(1-a*a)*a**L
    E=mp.findroot(lambda e:boundary(L,e)[0],(.9*est,1.1*est),tol=mp.mpf('1e-115'))
    residual,x=boundary(L,E)
    r=sum(t*t for t in x[L:])/sum(t*t for t in x)
    check(r,mp.mpf('.5'),1e-70)
    check(abs(residual),0,1e-80)
    print('L',L,'central splitting',mp.nstr(2*E,25),'imbalance',mp.nstr(r-.5,5))
