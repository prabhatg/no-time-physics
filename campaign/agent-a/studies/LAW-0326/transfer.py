from clock import *
from scipy.stats import sem
rng=np.random.default_rng(32694)
g,b=[minimize_scalar(lambda z:aic(fn(z),1),bounds=(0,upper),method='bounded').x for fn,upper in
     [(lambda z:rate(j,6,z),.49),(old,2)]]
q=rng.choice(5,8192,p=dist)*np.repeat([1,-1],4096)
delta=[];table=[q]
for R in (12,24):
    Y=rng.poisson(250*rate(q,R))
    table.append(Y)
    d=poisson.logpmf(Y,250*rate(q,R,g))-poisson.logpmf(Y,250*rate(0,R)*prior(q,b)/(base@k))
    delta.append(d)
    print('radius advantage SE',R,d.sum(),sem(d)*len(d))
d=sum(delta)
print('joint log score advantage SE ratio',d.sum(),sem(d)*len(d),d.mean()/sem(d))
np.savetxt('far.dat',np.column_stack(table),fmt='%d')
