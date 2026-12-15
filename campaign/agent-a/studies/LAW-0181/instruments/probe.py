import numpy as np
import json,sys,subprocess,shutil,tempfile
from pathlib import Path
out=Path(sys.argv[1])
pi=np.pi
L=64
rng=np.random.default_rng(181404)
def energy(k):
    M=.1+(1-np.cos(k)).sum(axis=0)
    return 2*np.arcsinh(.5*np.sqrt(((np.sin(k)**2).sum(axis=0)+M*M)/(1+M)))
gap=energy(np.array([2*pi/L,0,0]))-energy(np.zeros(3))
t=np.arange(1,81)
shots=65536
X=rng.binomial(shots,(1+np.cos(gap*t))/2)
Y=rng.binomial(shots,(1+np.sin(gap*t))/2)
idx=rng.permutation(len(t))
with tempfile.TemporaryDirectory() as d:
    shutil.copy('read.py',d)
    data=json.dumps([[int(X[j]),int(Y[j]),shots,gap] for j in idx])
    ans=subprocess.check_output([sys.executable,'-I','read.py'],cwd=d,text=True,input=data)
    hats=np.array(list(map(float,ans.splitlines())))[np.argsort(idx)]
np.savetxt(out/'ticks.tsv',np.array([t,X,Y,hats]).T,fmt=['%d','%d','%d','%.9f'],header='t Xplus Yplus estimate')
err=np.sqrt(np.mean((hats-t)**2))
print('gap %.10f period %.6f rms %.7f max %.7f'% (gap,2*pi/gap,err,max(abs(hats-t))))
print('rms gate',err<.25)
def grid(l):
    # Compress equal energies by cubic symmetries at exact integer indices
    w=np.indices((l,l,l)).reshape(3,-1)
    z=np.sort(np.minimum(w,l-w),axis=0)
    key=z[0]+l*(z[1]+l*z[2])
    _,first,back=np.unique(key,return_index=True,return_inverse=True)
    k=w*2*pi/l
    e=energy(k[:,first])
    return k,back,np.exp(-1j*np.outer(np.arange(81),e))
def wave(k,r):
    center=(pi/4)*r/np.linalg.norm(r)
    return np.prod(1+2*np.cos(k-center[:,None]),axis=0)/np.sqrt(27*k.shape[1])
def kernels(r,pack):
    k,b,O=pack
    P=wave(k,r)**2
    z=np.exp(1j*(r@k))
    a=O@np.bincount(b,weights=P)
    c=O@np.bincount(b,weights=P*z.real)
    v=O@np.bincount(b,weights=P*z.imag)
    return a,c+1j*v,c-1j*v
def monitor(u,c,v,phase):
    # Free motion minus all earlier detector components and phase changes
    x=np.zeros_like(u); y=x.copy()
    for j in range(1,len(x)):
        past=slice(j-1,0,-1)
        x[j]=c[j]-x[1:j]@u[past]+phase*(y[1:j]@c[past])
        y[j]=u[j]-x[1:j]@v[past]+phase*(y[1:j]@u[past])
    return np.abs(x[1:])**2
def direct(r,hop,phase):
    l=16
    k=np.indices((l,l,l)).reshape(3,-1)*2*pi/l
    s=wave(k,r)
    d=s*np.exp(-1j*(r@k))
    f=np.exp(-1j*hop*energy(k))
    state=s.copy()
    cum=0
    p=[]
    for _ in range(80//hop):
        state=state*f
        a=d.conj()@state
        p.append(abs(a)**2)
        state-=a*d
        state+=phase*s*(s@state)
        cum+=p[-1]
        assert abs(np.linalg.norm(state)**2+cum-1)<1e-9
    return np.array(p)
r=np.array([4,4,2])
a,c,v=kernels(r,grid(16))
for step in (1,4):
    for phase in (0,-2):
        assert max(abs(direct(r,step,phase)-monitor(a[::step],c[::step],v[::step],phase)))<1e-10
print('monitor cross-check and norm OK')
G=grid(64)
big=grid(96)
with open(out/'arrival.tsv','w') as f:
    print('scale direction step phase t snapshot first_hit silence',file=f)
    times={}
    for scale in (1,2,4):
        for label,d in enumerate([(6,0,0),(4,4,2),(4,-4,2)]):
            v=scale*np.array(d)
            a,c,b=kernels(v,G)
            AA,CC,BB=kernels(v,big)
            assert abs(c[0])<1e-10
            if label==1:mirror=c
            if label==2:assert np.max(abs(c-mirror))<1e-10
            snap=abs(c[1:])**2
            peak=np.argmax(snap)
            if scale==1 and not label:cal=hats[peak]
            print('snapshot',scale,label,peak+1,np.argmax(abs(CC[1:]))+1,'%.9f %.5f %.4f%%'%(snap[peak],6*hats[peak]/cal,100*(hats[peak]/cal/scale-1)))
            if scale==1:assert snap[peak]>1e-5
            for step in (1,4):
                for phase in (0,-2):
                    h=monitor(a[::step],c[::step],b[::step],phase)
                    silence=1-h.cumsum()
                    assert min(silence)>-1e-9
                    if label==1:times[step,phase]=h
                    if label==2:assert max(abs(h-times[step,phase]))<1e-10
                    q=step*(np.argmax(silence<=.1)+1) if silence[-1]<=.1 else 'unreached'
                    if scale==1 and label!=2:print('monitor',label,step,phase,'peak',step*(np.argmax(h)+1),'90th',q,'success %.8f'%h.sum())
                    for j in range(len(h)):
                        i=step*(j+1)
                        print(scale,label,step,phase,i,'%.12g %.12g %.12g'%(snap[i-1],h[j],silence[j]),file=f)
        # Return to launch, free and monitored, no phase operation
        h=monitor(a,a,a,0)
        print('return',scale,'snapshot(t=1) %.9f monitored survival at 80 %.9f'%(abs(a[1])**2,1-h.sum()))
for l in (64,128,256):
    x=4*np.sin(pi*np.arange(l)/l)**2
    lap=x[:,None,None]+x[None,:,None]+x[None,None,:]
    lap[0,0,0]=1
    for alpha in [0.,.5]:
        W=1/(lap*(1+alpha*lap))
        W[0,0,0]=0
        F=np.fft.irfftn(W[:,:,:l//2+1])
        D=lambda q:F[q]-F[16,0,0]
        R=lambda q:16/(1+D(q)/D((8,0,0)))
        assert abs(R((4,4,2))-R((4,-4,2)))<1e-10
        print('work',l,alpha,'%.8f %.8f %.8f'%(R((6,0,0)),R((4,4,2)),R((1,0,0))))
        del F,W
