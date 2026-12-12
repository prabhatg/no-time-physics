from sector import devices,experiments,product
import numpy as np,json
from register import decode,convert
from infer import estimate
def transfer(data,charge,delta):
    A,B,C=decode(data)
    x=A[:2]@B
    z=(C[:2]-C[2:])/2
    p,d=charge
    lo=p-delta/2
    if lo<.1:return None
    hi=min(1,p+delta/2)
    dx=(1+2*delta)*(1+2*np.sqrt(2)*delta)-1
    dz=2*delta
    a=max(0,np.linalg.norm(x)-dx)
    b=max(0,np.linalg.norm(z)-dz)
    e=np.sqrt(max(0,1-a*a/hi)*max(0,min(1,d+delta/2)-b*b/hi))
    margin=((1+dx)*(1+dz)-1+delta/2)/lo
    return dict(center=x@z/p,residual=e,margin=margin)
def rows():
    rng=np.random.default_rng(84002)
    for z in devices():
        P,Q=experiments(z,1)
        s=P.sum(-1)
        ideal=transfer(P,Q,0.)
        for power in (19,24,28):
            n=2**power
            delta=np.sqrt(2*np.log(2*65536/.01)/n)
            pos=rng.binomial(n,np.clip(P[:,:,0]/s,0,1))
            loss=rng.negative_binomial(n,s)
            q=rng.binomial(n,Q)
            pred=transfer(np.stack([pos,n-pos],axis=-1),q/n,delta)
            yield dict(z=z,power=power,counts=pos,loss=loss,charge=q,ideal=ideal,pred=pred)
if __name__=='__main__':
    print(json.dumps(list(rows()),default=convert,separators=(',',':')))
