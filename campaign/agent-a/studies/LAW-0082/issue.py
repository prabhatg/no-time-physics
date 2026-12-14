from network import calibration,readings,fixtures
from repair import invert
import numpy as np,json,hashlib
def digest(a):return hashlib.sha256(a.tobytes()).hexdigest()
def encode(x):
    if isinstance(x,complex):return [x.real,x.imag]
    if isinstance(x,np.ndarray):return x.tolist()
    raise TypeError
def forecast(case,N=4,dtype=np.complex128):
    (x,y),w=calibration(case)
    seq,res=readings(case,1,N,dtype)
    signs=[-1,1]
    roots=np.exp(-2j*np.pi*np.arange(N)/N)
    H=np.einsum('i,j,ijabkl,k,l->abkl',roots,roots,seq,signs,signs)*4/N**2
    (X,L),(Y,R)=x,y
    bare,bound=invert(X,Y,H)
    local,_=invert(X,Y,H,{n:v[0] for n,v in L.items()},{n:v[0] for n,v in R.items()})
    return dict(case=case,bare=bare,local=local,loop=w[0],full=local*w[0],opposite=-local*w[0],
          calibration=[x,y],path=w,err=res,radius=bound*1e-7,hash=digest(seq))
if __name__=='__main__':
    print(json.dumps([forecast(z) for z in fixtures()],default=encode,separators=(',',':')))
