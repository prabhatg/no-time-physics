"""No shared fit. Each channel and start gets its own estimate."""
import sys
from pathlib import Path
import numpy as np
base=Path(sys.argv[1])
rays=np.array([[1,1,0],[1,2,3]])
names=['a110','b110','a123','b123','z','c110','c123','zX','c110X','c123X']
def autoc(x):
    d=x-x.mean()
    if d@d==0:return np.nan,np.nan
    c=np.correlate(d,d,'full')[len(d)-1:]/(d@d)
    tau=.5
    for i in range(1,len(d)-1,2):
        if c[i]+c[i+1]<=0:break
        tau+=c[i]+c[i+1]
    return c[1],tau

def jk(x,fn,bs=16):
    A=x.reshape((-1,bs)+x.shape[1:]).mean(1)
    m=A.mean(0)
    z=fn((m[None]*len(A)-A)/(len(A)-1))
    s=np.sqrt(len(z)-1)*z.std(0)
    return fn(m[None])[0],s

def show(x,s):return f'{x:.6g}({s:.3g})'
def pair(x):return show(*x)
def vs(x,y):return (x[0]-y[0],np.hypot(x[1],y[1]))
def text(t):return ','.join(f'{u:.5g}' for u in t)
def raw(x):return x
def tree(L,T):
    # Variance coefficient for Wilson rectangle in Gaussian action, e^2=1
    Q=[np.exp(2j*np.pi*np.arange(N)/N) for N in [L,L,L,T]]
    x,y,z,t=np.meshgrid(*Q,indexing='ij')
    def sq(a):return np.abs(a-1)**2
    s=sq(x)+sq(y)+sq(z)+sq(t);s[0,0,0,0]=1
    D=(sq(x)+sq(t))/s
    def path(a):return np.array([np.abs(sum(a**k for k in range(r)))**2 for r in range(1,5)])
    P,H=path(x),path(t)
    cov=.5*np.array([[(p*h*D).mean() for h in H] for p in P])
    return np.diag(np.diff(np.diff(cov,axis=1),axis=0))

def scaling(n,L):
    p=2*np.pi*n/L
    q=2*np.sin(p/2)
    return np.linalg.norm(p),q@q

def free(q2):return 2*np.arcsinh(.5*np.sqrt(q2))
def energies(c):
    y=c[:,:,1:4]
    q=(c[:,:,:3]+c[:,:,2:5])/(2*y)
    ok=(y>0)&(c[:,:,:3]>0)&(c[:,:,2:5]>0)&(q>1)
    return np.arccosh(np.where(ok,q,np.nan))
def slopes(c):
    E=energies(c)
    gap=E[:,5:7]**2-E[:,4:5]**2
    det=E[:,8:10]**2-E[:,7:8]**2
    detune=np.where((gap>0)&(det>0),np.sqrt(det/gap),np.nan)
    A=E[:,[0,2]];B=E[:,[1,3]]
    return np.stack([np.sqrt(gap)/A,np.sqrt(gap)/B,detune,(A-B)/((A+B)/2)],axis=-1)

np.seterr(invalid='ignore',divide='ignore')
store={}; count=passes=finite=0
for L,T in [(8,12),(12,12),(16,12),(12,20)]:
    q=np.array([scaling(k,L) for k in rays])
    E0=free(q[:,1])
    F=free(.04+q[:,1])
    reference=np.r_[np.repeat(E0,2),free(.04),F,free(.04),free(.04+1.44*q[:,1])]
    norm=tree(L,T)
    print('free',L,T,'p',text(q[:,0]),'Eg',text(E0),'Ec',text(F),'R',text(np.sqrt(F**2-free(.04)**2)/E0),'loop',text(norm))
    for hot in (0,1):
        tag=f'{L}-{T}-{hot}'
        def load(s):return np.loadtxt(base/(tag+'.'+s))
        o=load('obs');n=len(o)
        assert np.array_equal(o[:,0],4*np.arange(n))
        c=np.hstack([load(s) for s in ['magnet','charge']]).reshape(n,10,-1)
        assert c.shape==(n,10,T//2+1)
        w=load('loops').reshape(n,4,4)
        def e2(w):return np.diagonal(-np.diff(np.diff(np.log(w),axis=1),axis=2),axis1=1,axis2=2)/norm
        def coupling(w):return np.column_stack([e2(w),e2(w)[:,-1]-e2(w)[:,0]])
        W=jk(w,coupling)
        print(tag,'e2 and change',*[show(*p) for p in zip(*W)])
        w0=load('strip').reshape(n,4,4)
        print(tag,'e2 stripped',*[show(*p) for p in zip(*jk(w0,coupling))])
        z=o[:,7:]
        print(tag,'meanflux',text(z.mean(0)),'roundflips',np.any(np.diff(np.rint(z),axis=0),axis=1).sum())
        for name,v in list(zip(['accept','plaq','norm','hop','defect','ward'],o[:,1:7].T))+list(zip(names,c[:,:,1].T)):
            print(tag,'chain',name,pair(jk(v,raw)),text(autoc(v)),text([jk(v,raw,b)[1] for b in [1,8,32]]),'halfdiff',f'{v[:n//2].mean()-v[n//2:].mean():.5g}')
        em=jk(c,energies)
        for name,e,se in zip(names,*em):
            print(tag,'E',name,*[show(x,s) for x,s in zip(e,se)])
        for ray in [0,1]:
            j=110 if not ray else 123
            def motion(c):return c[:,4,1]/c[:,4,0]-c[:,5+ray,1]/c[:,5+ray,0]
            print(tag,'motion',j,pair(jk(c,motion)))
        D=(c[:,:,:3]+c[:,:,2:5])/2-np.cosh(reference)[None,:,None]*c[:,:,1:4]
        means,errs=jk(D,raw)
        for name,a,s in zip(names,means,errs):
            print(tag,'free residual',name,*[show(u,v) for u,v in zip(a,s)])
        # Arbitrary static-line energy +.1, applied to the actual Euclidean records.
        line=np.exp(-.1*np.arange(c.shape[2])[None,None,:]*(np.arange(10)[None,:,None]>=4))
        R0,S0=jk(c,lambda x:slopes(x*line)-slopes(x))
        for ray,j in enumerate([110,123]):
            print(tag,'line change',j,'center 2',*[show(u,v) for u,v in zip(R0[ray,1,:2],S0[ray,1,:2])])
        for bs in [8,16,32]:
            R,S=jk(c,slopes,bs)
            for ray,j in enumerate([110,123]):
                for t in range(3):
                    a=R[ray,t];s=S[ray,t]
                    print(tag,'R',bs,j,t+1,*[show(u,v) for u,v in zip(a,s)])
                    if bs==16 and t>0:
                        count+=2
                        finite+=np.isfinite(s[:2]).sum()
                        passes+=np.count_nonzero(abs(a[:2]-1)+2*s[:2]<=.01)
            if bs==16:store[L,T,hot]=R,S
print('nominal-gate',count,finite,passes)
for L,T in [(8,12),(12,12),(16,12),(12,20)]:
    for comp in ['initialization']+(['period'] if T==20 else []):
        for h in ([0] if T==12 else ([0,1] if comp=='period' else [0])):
            u=store[L,T,h]
            v=store[L,T,1] if comp=='initialization' else store[L,12,h]
            R,S=vs(u,v)
            for ray,j in enumerate([110,123]):
                print(comp,L,T,h,j,'center 2',*[show(u,v) for u,v in zip(R[ray,1],S[ray,1])])
# A three-point interpolation has no lack-of-fit test. Absolute volume and thermal
# effects are confounded with p. Propagate independent-stream errors.
for ray,j in enumerate([110,123]):
    p2=np.array([scaling(rays[ray],L)[0]**2 for L in [8,12,16]])
    X=np.array([np.ones(3),p2,p2**2]).T
    B=np.linalg.inv(X)
    for h in [0,1]:
        for t in range(3):
            d=np.array([store[L,12,h] for L in [8,12,16]])
            for a in [0,1,3]:
                A=B@(d[:,0,ray,t,a]-(a!=3))
                s=np.sqrt(B**2@(d[:,1,ray,t,a]**2))
                print('interp',j,h,t+1,['Ra-1','Rb-1','X','pol'][a],*[show(x,y) for x,y in zip(A,s)])
