import numpy as np, json
from itertools import product
from corrected import ports
from infer import decode
def devices():
    I=np.eye(2)
    for sig in (-1,1):
        yield np.vstack([.6*I+sig*.8*I[::-1],.8*I-sig*.6*I[::-1]])/np.sqrt(2)
    rng=np.random.default_rng(8118)
    for _ in range(16):
        U,_=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
        yield U[:,:2]
def cases():
    return [(p,chi*np.pi/2,1) for p,chi in product([.3,.6],[-1,1])]+[(.11,.61,.75),(.48,2.14,.34),(.87,-1.24,.93)]
def estimate(controls,p,angle,visibility):
    a,b,q,y=controls
    x=q-(a+b)/2
    t=y-(a+b)/2
    m=x-1j*t
    n=x+1j*t
    v=visibility*np.sqrt(p*(1-p))*np.exp(1j*angle)
    w=np.exp(2j*np.pi/3)
    return .85**2*np.exp(.55j)*(w*w*(p*a+v*m)+w*((1-p)*b+v.conjugate()*n))
def calibrate(U):
    k=[]
    for v in [np.array([1,0]),np.array([0,1]),np.array([1,1])/np.sqrt(2),np.array([1,1j])/np.sqrt(2)]:
        left=np.r_[v,0,0]
        x,y,_=ports(left,U@v,5)
        k.append(decode(x,y,5))
    return k
if __name__=='__main__':
    data=[]
    for U in devices():
        k=calibrate(U)
        data.append(dict(controls=k,predictions=[estimate(k,*z) for z in cases()]))
    print(json.dumps(data,default=lambda z:[z.real,z.imag],indent=1))
