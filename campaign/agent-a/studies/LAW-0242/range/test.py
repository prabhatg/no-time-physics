from mask import *
from scipy.optimize import brentq
for dk in [4e-5,2e-5]:
    f=model(dk,.5)
    for delta in [0,-1,1]:
        N,Y=f(0,delta),f(20/hc,delta)
        score=lambda alpha:sum(fit(N+alpha*Y)[1])
        I=np.linalg.norm(info(N,[Y]))**2
        base=score(0)
        root=brentq(lambda a:score(a)-base-3.84,0,1e6)
        print('dk gap reference delta1/3 delta66 delta1e16 I(0) crossing',fmt([dk,delta,base,score(1/3)-base,score(66)-base,score(1e16)-base,I,root]))
        assert score(1/3)<base+.1 and score(1.e16)>base+100
