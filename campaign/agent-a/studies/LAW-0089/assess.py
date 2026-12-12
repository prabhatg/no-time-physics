import numpy as np,json,itertools
import cases as c
from extension import extra,factors,recover
import timed
from timed import device,run,error,tidy
original=timed.grid
def grid(fine):
    yield from original(fine)
    # Slow source residual at 480 exceeded tolerance. Extend to 3360.
    if fine:
        x,w=np.polynomial.legendre.leggauss(16)
        yield 2880,1.,(x+1)/2,np.tile(w/2,2880)
timed.grid=grid
def calibration(s):
    _,flux,_,_,_=device(0,(0,1,0,s),True,straight=True)
    start=0
    probs=[]
    for n,h,x,w in grid(True):
        t=start+np.repeat(np.arange(n)*h,len(x))+np.tile(x,n)
        probs.extend(w*np.exp(-s*c.launch[2]*t))
        start+=n*h
    return float(np.array(probs)@flux[:,0].real)
def ranks(s):
    a=np.array(c.launch)*s
    return np.array([a[i]/sum(a)*a[j]/(a[j]+a[k]) for i,j,k in itertools.permutations(range(3))])
def blend(x,y,p):
    return [{k:(np.array(r[k])*p+(1-p)*np.array(t[k])).tolist() for k in r} for r,t in zip(x,y)]
if __name__=='__main__':
    pilots,weights,forecasts=json.load(open('future.json'))
    measured=[calibration(s) for s in factors]
    assert max(abs(a-b) for a,b in zip(pilots,measured))<1e-7
    assert max(abs(recover(p)-s) for p,s in zip(measured,factors))<1e-7
    result=[]
    for j,g in enumerate(extra):
        uniform=[run((*g,s),True) for s in factors]
        dev=[error(v,t) for v,t in zip(forecasts[j],uniform)]
        assert max(dev)<1e-7
        mixtures=[]
        for k,p in enumerate(weights,1):
            b=blend(uniform[0],uniform[-1],p)
            a=uniform[k]
            assert max(abs(ranks(factors[k])-p*ranks(factors[0])-(1-p)*ranks(factors[-1])))<1e-10
            assert abs(measured[k]-p*measured[0]-(1-p)*measured[-1])<1e-7
            isolated=error(a,b,[key for key in b[0] if key not in ['residual','ordered','first']])
            assert isolated<1e-7
            mixtures.append(dict(rows=b,isolated=isolated,first=error(a,b,['first']),ordered=error(a,b,['ordered']),
                missed=error(forecasts[j][k],b)>.01))
        result.append(dict(uniform=uniform,error=dev,mix=mixtures))
    print(json.dumps(tidy(dict(result=result,measured=measured,rank=ranks(1).tolist())),separators=(',',':')))
