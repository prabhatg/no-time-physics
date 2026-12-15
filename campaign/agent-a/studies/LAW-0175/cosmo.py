import score,paths as p
from scipy.special import ndtr,ndtri
import numpy as np
for model in (0,1):
    for res in (0,1):score.run(model,0,res)
sigma=1/(3*np.sqrt(p.fixed(np.array([0.]))[0]))
print('one constant, rms %.9f, band %.9f'%(sigma,ndtr(.8/sigma)-ndtr(.6/sigma)))
for N in (32768,65536):
    D=sigma*ndtri((np.arange(N)+.5)/N)
    live=D>-.30009
    high=(.6<=D)&(D<=.8)
    for r in (8,32,128):
        z=p.grid(r)
        S=np.full(N,np.inf)
        S[live]=np.concatenate([score.score(z,d) for d in np.array_split(D[live],20)])
        b=score.score(z,np.array([p.D0]))[0]
        a=S<=b
        print(N,r,'%.6f'%b,*(j.sum() for j in (live,high,a,S<=12,a&high,(S<=12)&high)))
