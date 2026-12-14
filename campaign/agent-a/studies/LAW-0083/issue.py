from apparatus import contact,empty,issue,transform,J,norm
from infer import estimate
import numpy as np,json,hashlib
def definite(z):
    _,c,beta,o,sig,_,_=z
    # Interfere both launched and received modes directly, before any writing.
    from apparatus import rotation
    D=np.exp(1j*o*beta)*rotation(o*sig*np.arccos(c))
    start=np.zeros((10,10,2,2,3),complex)
    start[6,3,0,0,0]=1
    def hit(v,g):
        x=contact(empty(v),g,0,D if g==2 else np.eye(2))
        x[...,0]=0
        return contact(x,g,1,None)[...,0]
    unit=hit(hit(start,1),1)
    big=hit(start,2)
    return [np.vdot(u,big)/np.sqrt(norm(u)*norm(big))*(-1) for u in (unit,transform(unit,J))]
def convert(x):
    if isinstance(x,complex):return [x.real,x.imag]
    if isinstance(x,np.ndarray):return x.tolist()
    raise TypeError
def digest(data):return hashlib.sha256(json.dumps(data,default=convert).encode()).hexdigest()
if __name__=='__main__':
    rows=[]
    for item in json.load(open('forecast.json')):
        z=item['case']
        k,l=item['writer']
        cal=definite(z)
        data=issue(z,k,l)
        prediction=estimate(data)
        rows.append(dict(z=z,bits=[k,l],hash=digest(data),cal=cal,p=prediction))
    print(json.dumps(rows,default=convert,separators=(',',':')))
