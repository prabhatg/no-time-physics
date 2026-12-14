import numpy as np,json,cmath
from itertools import product
from balanced import caliber
from design import devices
from infer import N,estimate
def convert(v):
    if isinstance(v,np.ndarray):return v.tolist()
    if isinstance(v,complex):return [v.real,v.imag]
    raise TypeError
def analytical(z):
    mode,o,a,x,p,f,t,lam=z
    return np.sqrt(p)*cmath.exp(1j*f)*lam*np.cos(x+t-a)
def decode(data):
    a=(data[:,:,0]-data[:,:,1])/data.sum(-1)
    v=a[:,0]+1j*a[:,1]
    return v[:4],v[4:8].reshape(2,2),v[8:]
def lock():
    rng=np.random.default_rng(84001)
    for z in devices():
        data,p,fid,res=caliber(z)
        rates=data.sum(-1)
        plus=rng.binomial(N,np.clip(data[:,:,0]/rates,0,1))
        missing=rng.negative_binomial(N,rates)
        charged=rng.binomial(N,np.clip(p,0,1))
        sample=decode(np.stack([plus,N-plus],axis=-1))
        exact=decode(data)
        forecasts=[]
        for k,l in product(range(2),repeat=2):
            q=1/6 if k==l else -.5
            forecasts.append(dict(bits=[k,l],rule=q*analytical(z),bound=estimate(*sample,charged/N,q),
                                  ideal=estimate(*exact,p,q,0)))
        yield dict(device=z,counts=plus,misses=missing,charged=charged,returnFidelity=fid,
                   success=rates,calibration=exact,check=res,forecasts=forecasts)
if __name__=='__main__':
    print(json.dumps(list(lock()),default=convert,separators=(',',':')))
