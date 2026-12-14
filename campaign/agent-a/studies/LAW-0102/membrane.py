"""Two volume levels, four cells, one pair of walls, clocks and a propagating mode."""
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
from functools import reduce
from math import comb
import csv

def tensor(*args):
    return reduce(lambda a,b: sp.kron(a,b,format='csr'),args)
def diag(x):return sp.diags(x,format='csr',dtype=float)
X=np.array([[0.,1.],[1.,0.]])
P=diag([0,1])
I,F=sp.eye(2),sp.eye(5)
S=np.roll(np.eye(5),1,axis=0)
L=2*F-S-S.T
Q=diag([1,0,0,0,0])
V=np.array([1.,2.])
T=np.linspace(0,4*np.pi,17)

def construct(b,d=0,j=.38,mix=.19,flat=False,cut=False,K=1.,u=0.):
    l=np.arange(-b,b+1)
    R=sp.eye(len(l))
    edges=np.ones(len(l)-1)
    if cut:edges[l[:-1]%4==3]=0
    links=sp.diags([edges,edges],[-1,1])
    area=V**(2/3)
    free=.53*tensor(P,I,F)+.83*tensor(I,P,F)
    light=.7*tensor(I,I,L)+tensor(.32*tensor(X,I)+.24*tensor(I,P),Q)
    return (tensor(diag(V),diag(l/4+.125+d+u/K),sp.eye(20))
        +tensor(diag(area),.42*diag((l%4!=0)*1.),sp.eye(20))
        -j*tensor(I if flat else diag(area),links,sp.eye(20))
        +mix/K*tensor(X,R,sp.eye(20))
        +tensor(I,R,free)+.22*tensor(diag(1/V),R,P,P,F)
        +tensor(diag(V**(-1/3)),R,light)).tocsr()

def run(b,shift=0,**kw):
    H=construct(b,**kw)
    a=np.zeros((2,2*b+1,2,2,5,2),complex)
    for i in range(2):a[:,b+4*(shift+i),:,:,0,i]=1/np.sqrt(8)
    y=expm_multiply(-1j*H,a.reshape(-1,2),start=0,stop=T[-1],num=len(T))
    trans=np.array([[1,0,2**-.5,2**-.5],[0,1,2**-.5,-2**-.5]])
    states=y@trans
    e=np.array([np.sum((H@w)*w.conjugate(),axis=0).real for w in states])
    def val(w):return w.reshape(len(T),-1,4).sum(1).real
    w=states.reshape(len(T),2,2*b+1,2,2,5,4)
    p=abs(w)**2
    wa=w.conjugate()*np.flip(w,3)
    obs=[val(wa),val(w.conjugate()*np.flip(w,4)),val(p[...,2,:]),val(wa[...,2,:]),
         val(p[:,1]),val(p[:,:,np.arange(-b,b+1)%4!=0]),val(p[:,:,[0,-1]]),val(p),e]
    z=np.stack(obs,axis=-1)
    z=np.concatenate([z,z[:,:2].mean(1,keepdims=True)],axis=1)
    z[:,:,3]-=z[:,:,0]*z[:,:,2]
    assert abs(z[:,:,7]-1).max()<1e-9 and abs(z[:,:,8]-z[0,:,8]).max()<1e-9
    return z,y

def independent(b,y):
    # Assemble from basis actions, diagonalize in a different ordering.
    from itertools import product
    states=list(product(range(5),range(2),range(2),range(-b,b+1),[1,2]))
    index={s:i for i,s in enumerate(states)}
    H=np.zeros((len(states),)*2)
    psi=np.zeros((len(states),2))
    for r,(x,A,B,l,v) in enumerate(states):
        scale=np.cbrt(v)
        H[r,r]=v*(l/4+1/8)+.42*scale**2*(l%4>0)+.53*A+.83*B+.22*A*B/v+(1.4+.24*B*(x==0))/scale
        H[r,index[x,A,B,l,3-v]]=.19
        if x==0:H[r,index[x,1-A,B,l,v]]=.32/scale
        for s in (-1,1):
            if abs(l+s)<=b:H[r,index[x,A,B,l+s,v]]=-.38*scale**2
            H[r,index[(x+s)%5,A,B,l,v]]=-.7/scale
        if x==0 and l in [0,4]:psi[r,l//4]=8**-.5
    E,U=np.linalg.eigh(H)
    alt=np.array([U@(np.exp(-1j*t*E[:,None])*(U.T@psi)) for t in T])
    err=abs(alt.reshape(len(T),5,2,2,-1,2,2).transpose(0,5,4,2,3,1,6).reshape(y.shape)-y).max()
    print('eigenbasis cross-check',b,err)
    assert err<1e-8

def revival():
    with open('revival.csv','w') as f:
        out=csv.writer(f,lineterminator="\n")
        out.writerow(['K','d','u','T','state','real','imag'])
        for K in [1,2]:
            for d in [0,.25]:
                for u in [0,.25]:
                    for t in T:
                        z=np.exp(1j*t*(.125+d+u/K))
                        ns=np.arange(-3,4)
                        w=np.array([comb(6,i) for i in range(7)])/64
                        r=w@np.exp(1j*t*ns)
                        a=(np.arange(512)+.5)/512-.5
                        for label,h in [('sharp',z),('coins',z*r),('twist',z*r*np.mean(np.exp(1j*t*a))),('continuous',z*np.sinc(t/(2*np.pi))),('balanced',1.+0j)]:
                            if t==2*np.pi:assert abs(h-({'balanced':1,'twist':0,'continuous':0}.get(label,z)))<1e-10
                            out.writerow([K,d,u,t,label,h.real,h.imag])

if __name__=='__main__':
    revival()
    independent(10,run(10)[1])
    cases={'full':{},'integer':dict(d=1,shift=-1),'quarter':dict(d=.25),
           'static':dict(mix=0),'static_q':dict(mix=0,d=.25),'locked':dict(j=0),
           'flat':dict(flat=True),'cut':dict(cut=True),'counter':dict(K=2,u=.25),'K2':dict(K=2)}
    def allruns(b):return {key:run(b,**args)[0] for key,args in cases.items()}
    low=allruns(20)
    for b in [28,36,44,52]:
        data=allruns(b)
        err=max(abs(data[k][:,:,:4]-low[k][:,:,:4]).max() for k in data)
        print('cutoff',b,'change',err,'max edge',max(x[:,:,6].max() for x in data.values()))
        if err<1e-8:break
        low=data
    assert err<1e-8
    with open('instruments.csv','w') as f:
        out=csv.writer(f,lineterminator="\n")
        out.writerow('case,state,T,XA,XB,site2,connected,high,wall,edge,norm,energy'.split(','))
        for key,z in data.items():
            for i,name in enumerate(['zero','one','plus','minus','mixture']):
                for t,row in zip(T,z[:,i]):out.writerow([key,name,t,*row])
            print(key,'max plus vs mixture',np.max(abs(z[:,2,:4]-z[:,4,:4]),0))
    for k,k2 in [('full','integer'),('full','quarter'),('static','static_q'),('full','locked'),('K2','counter')]:
        print(k,k2,'sharp max',np.max(abs(data[k][:,0,:4]-data[k2][:,0,:4]),0))
    print('energy drift',max(abs(z[:,:,8]-z[0,:,8]).max() for z in data.values()))
