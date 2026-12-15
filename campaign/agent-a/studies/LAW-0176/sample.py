"""All Poisson-zero strata implicit. Each row records the mean over one entire batch."""
import numpy as np
from math import sqrt
from moments import coeff
def sprinkle(d,n,rng):
    z=rng.uniform(-1,1,size=(16384,n))
    t=(1-np.abs(z))**(1/d)/2
    rad=t*rng.random(z.shape)**(1/(d-1))
    x=rng.standard_normal(z.shape+(d-1,))
    x*= (rad/np.linalg.norm(x,axis=2))[:,:,None]
    return np.concatenate([(.5+np.sign(z)*(.5-t))[:,:,None],x],axis=2)
def cells(X):
    t=X[:,:,0]
    h=t.argmax(1)
    a=np.arange(len(h))
    if X.shape[1]==2:
        end=np.zeros_like(X[:,0])
        end[:,0]=1
        u=X[:,0]
        v=X[:,1]
    else:
        end=X[a,h]
        u=X[a,(h+1)%3]
        v=X[a,(h+2)%3]
    def sep(x):
        return x[:,0]**2-(x[:,1:]**2).sum(1)
    ok=(sep(u-v)<0)&(sep(end-u)>0)&(sep(end-v)>0)
    return u[ok],v[ok],end[ok]
def group2(x):
    # exp(i*(x1 σ1 + x2 σ2)/sqrt2)
    y=x[:,:2]/np.sqrt(2)
    r=np.linalg.norm(y,axis=1)
    return np.column_stack([np.cos(r),y*np.sinc(r[:,None]/np.pi),np.zeros(len(y))])
def mul(x,y):
    return np.column_stack([x[:,0]*y[:,0]-np.sum(x[:,1:]*y[:,1:],axis=1),
                x[:,0:1]*y[:,1:]+x[:,1:]*y[:,0:1]-np.cross(x[:,1:],y[:,1:])])
def measure(x):
    u,v,q=cells(x)
    d=x.shape[2]
    # signed surface in the rest coordinates of the outer tips
    diff=(u-v)*.5
    E=diff[:,0]*q[:,1]-diff[:,1]*q[:,0]
    B=diff[:,1]*q[:,2]-diff[:,2]*q[:,1] if d==4 else E*0
    out=dict(hit=len(u)/len(x))
    plots={'E':E} if d==2 else {'E':E,'B':B,'null':E+B,'boost':1.25*E+.75*B}
    for key,f in plots.items():
        out['quad_'+key]=(f@f)/len(x)
    for L in (1,.5,.25):
        chi=lambda y: y.sum()/(len(x)*L**4)
        for key,f in plots.items():
            w=L**2*f
            out[f'U{L}_{key}']=chi(4*np.sin(w/2)**2)
            out[f'S{L}_{key}']=chi(8*np.sin(w/(2*sqrt(2)))**2)
            out[f'G{L}_{key}']=chi(4*(2*np.sin(w/(2*sqrt(6)))**2+np.sin(w/sqrt(6))**2))
        # Flat connection V(y)V(x)^dagger from two noncommuting generators
        def dag(w):return w*np.array([1,-1,-1,-1])
        def pure(w):
            return mul(mul(group2(q),dag(group2(w))),group2(w))
        assert np.max(abs(pure(u)-pure(v)))<2.e-14
        def trans(y):
            h=y if d==2 else y[:,1:3]
            return group2(h*L)
        def path(w):
            return mul(trans(q-w),trans(w))
        # SU(3) block SU(2) plus 1 has identical trace deficit
        out[f'NC{L}']=chi(2*((path(u)-path(v))**2).sum(1))
    return out
def run(d):
    rng=np.random.default_rng(176001+d)
    c,A,B=map(float,coeff(d))
    a,b=(1/c,0) if d==2 else ((A+2*B)/(B*c),-1/(B*c))
    arr=[]
    for n in (2,3):
        out=[measure(sprinkle(d,n,rng)) for _ in range(64)]
        y=np.array([list(z.values()) for z in out])
        np.savetxt(f'cells{d}{n}.dat',y,fmt='%.16e',header=' '.join(out[0]))
        arr.append(y)
        print('d n hit SEM',d,n,'%.8f %.8f'%(y[:,0].mean(),y[:,0].std(ddof=1)/8))
    print('key naive mean SE target deviation/SE 5percent')
    for i,key in enumerate(out[0]):
        if i==0:continue
        target=(2 if d==2 else -2) if key.startswith('NC') else (-1 if key.endswith('B') else 0 if key.endswith('null') else 1)
        z=a*arr[0][:,i]+b*arr[1][:,i]
        mu=z.mean()
        err=z.std(ddof=1)/8
        print(key,'%.6f %.6f %.6f %d %.3f'%(arr[0][:,i].mean()/c,mu,err,target,(mu-target)/err),
              'pass' if abs(mu-target)<=.05*max(1,abs(target)) else 'fail')
    print('pure gauge SU2 and embedded SU3 below 2e-14 per path')
if __name__=='__main__':
    for d in (2,4):run(d)
