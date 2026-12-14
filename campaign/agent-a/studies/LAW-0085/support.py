"""Second calibration source. No free double readout."""
import numpy as np
import json
from apparatus import gate
from forecast import predict,upper

N = 2**23
names = ['identity','visible','hidden','oblique','rotation','weak']
rates = [1/16,1,1/16,1,1,1]+[.1]*4

def states(i,mode):
    eta,xi,nu,beta = .56+.061*i,.49+.057*i,.79+.068*i,(-1)**i*(.37+.087*i)
    r,a,b = np.eye(3)
    n = np.cos(xi)*a+np.sin(xi)*b
    w = np.cos(eta)*r-np.sin(eta)*n
    s = np.cos(eta)*r+np.sin(eta)*n
    d = np.exp(1j*beta)*(np.cos(nu)*r+np.sin(nu)*n)
    u = {'visible':a,'hidden':b}.get(mode,(a+b)/np.sqrt(2))
    phi = {'identity':0.,'weak':.0007}.get(mode,np.pi)
    H = np.eye(3)+(np.exp(1j*phi)-1)*np.outer(u,u)
    if mode=='rotation': H = gate(3,1,2,.88)
    return w,r,H@s,H@d,H

def instrument(i,mode,L):
    w,r,s,d,H = states(i,mode)
    o = (-1)**i
    U = gate(3,1,2,np.arctan2(1,np.sqrt(L)),-o*.39)@gate(3,0,1,np.arccos(1/np.sqrt(2+L)),o*.62)
    x = U[:,0]
    joint = np.eye(9,dtype=complex)
    joint[6:,6:] = H.conj().T
    V = np.kron(U.conj().T,np.eye(3))@joint
    def measure(v):
        return np.sum(abs((V@v).reshape(3,3))**2,axis=1)
    def plus(a,b):
        return np.linalg.norm(a+b)**2/4
    tested = measure(np.concatenate([t*j for t,j in zip(x,[w,-r,s])]))
    refs = np.array([measure(np.kron(x,v)) for v in np.eye(3)])
    return plus(w,r),[abs(x)**2,tested,*[refs[:m].mean(0) for m in (1,2,3)]],[
        plus(u,z*d) for u in (r,s) for z in (1,-1j)],V,x

def sample(i,mode):
    seed = 850020+i
    rng = np.random.default_rng(seed)
    pilot = rng.binomial(N,instrument(i,mode,1)[0])
    _,ps,cmp,_,_ = instrument(i,mode,4*pilot/N-2)
    counts = [np.random.default_rng([seed,j+1]).multinomial(N,p/sum(p)).tolist() for j,p in enumerate(ps)]
    quad = rng.binomial(N,cmp).tolist()
    raw = dict(i=i,mode=mode,pilot=pilot,counts=counts,quad=quad,lost=rng.negative_binomial(N,rates).tolist())
    return dict(**raw,**infer(counts,quad))

def infer(counts,quad):
    p = predict([counts[0]]*6+[counts[2],counts[3],counts[1]],quad)
    B = [upper(N-c[0],N) for c in counts[2:]]
    return dict(center=p['center'],B=B,D=p['D'],radius=[
        p['radii'][0]+np.sqrt(m*b)*N/counts[0][0] for m,b in enumerate(B,1)])

if __name__=='__main__':
    print(json.dumps([sample(i,m) for i in range(6) for m in names],separators=(',',':')))
