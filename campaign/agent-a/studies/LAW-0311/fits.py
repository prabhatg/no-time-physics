"""Pre-registered finite-range descriptive fits. Resample orders within each count."""
from pathlib import Path
import numpy as np
from scipy.special import ndtr
from scipy.optimize import brentq
from flint import arb as A,ctx
ctx.prec=114
def certify(tag,levels,dim,blocks,ok,C,p,u,w):
    # Conditional on logged scalar inputs or the numerical reduction, interpreted as binary64.
    X=[(A(int(n)).log() if dim==2 else (A(int(n))*24/A.pi()).log())/dim for n in levels]
    X0=sum(X)/len(X)
    Z=[(X0-x)/sum((v-X0)**2 for v in X) for x in X]
    # Whole-order weights are resampled. All integer sums are exact.
    Y=[]
    for vals,ids in blocks:
        ratios=[float(v).as_integer_ratio() for v in vals]
        d=max(k for _,k in ratios)
        nums=np.asarray([(n*(d//k))**2 for n,k in ratios],dtype=object)
        totals=np.concatenate(([sum(nums)],nums[ids[ok]].sum(axis=1)))
        Y.append([(A(int(t))/(d*d*len(vals))).log()/2 for t in totals])
    # Uniform error on each estimate transfers to every percentile by monotonicity.
    for j,(a,b) in enumerate(zip(np.r_[C,np.exp(u)],np.r_[p,w])):
        h=sum(y[j]*z for y,z in zip(Y,Z))
        c=(sum(y[j] for y in Y)/len(Y)+h*X0).exp()
        assert abs(c-float(a))<A('1e-8') and abs(h-float(b))<A('1e-8')
    print('Arb C p within 1e-8 on fixed binary inputs',tag,len(u)+1)
rng=np.random.default_rng(3116604)
lines=[s.split() for f in ['run','big','scale','transfer','wilson'] for s in Path(f+'.log').read_text().splitlines()]
def emit(*a):print(*(format(x,'.9g') if isinstance(x,(float,np.floating)) else x for x in a))
def load(k):
    return np.asarray([l[1:] for l in lines if l[0]==k and l[1].isdigit()],float)
def fit(tag,rows,y,dim=2,first=0):
    levels=np.unique(rows[:,0]); levels=levels[levels>=first]
    L=(levels*24/np.pi)**.25 if dim==4 else np.sqrt(levels)
    buf=[]; point=[];blocks=[]
    for n in levels:
        z=y[rows[:,0]==n]
        ids=rng.choice(len(z),(2000,len(z)));b=z[ids];blocks.append((z,ids))
        rms=lambda t:np.sqrt(np.mean(t*t,axis=-1))
        buf.append(rms(b));point.append(rms(z))
    emit('rms',tag,*point)
    if np.any(np.array(point)==0):
        assert all(x==0 for x in point)
        print('zero',tag);return
    def ols(Y):
        X=np.stack([np.ones(len(L)),-np.log(L)],1)
        return np.linalg.pinv(X)@np.log(Y)
    v=np.array(buf);ok=np.all(v>0,axis=0)
    a,p=ols(point);u,w=ols(v[:,ok])
    certify(tag,levels,dim,blocks,ok,np.exp(a),p,u,w)
    emit('fit C p CI_C CI_p valid',tag,np.exp(a),p,*np.percentile(np.exp(u),[2.5,97.5]),*np.percentile(w,[2.5,97.5]),int(ok.sum()))
for t in ['fixed','weyl']:
    rows=load(t)
    fit(t,rows,rows[:,-2],4)
    fit(t+'-bulk',rows,rows[:,-2],4,512)
    fit(t+'-fraction',rows,rows[:,6],4)
r=load('read');b=load('norms')
for n in np.unique(r[:,0]):
    m=r[r[:,0]==n]
    emit('read n L med-cost old full side mirror noise P1 P-log physical',int(n),m[0,3],*np.median(m[:,5:11],0),*np.median([ndtr(-2*np.sqrt(m[:,7]*a)) for a in [1,np.log(m[:,3]),m[:,11]]],axis=1))
    if n<=1024:emit('frob n avg-X avg-G',int(n),*np.mean(b[b[:,0]==n,3:],0))
for name,a in [('unit',1),('log',np.log(r[:,3])),('physical',r[:,11])]:
    fit('reader-'+name,r,ndtr(-2*np.sqrt(a*r[:,7])),4)
fit('rebuild-relative',r,1-r[:,6]/r[:,5],4)
for tag,key,j in [('fermion','cover',2),('pool','cover',3),('microscopic','micro',2),('strip','strip',2),('strip-linear','strip',3),('op-lower','strip',4)]:
    a=load(key);fit(tag,a,a[:,j])
r=load('polar')
emit('polar cases, ending on even cut, worst residual and defect',len(r),sum(r[:,2]%2==0),r[:,4].max(),abs(r[:,5]-1).max())
r=load('geometry')
for n in np.unique(r[:,0]):
    t=r[r[:,0]==n]
    q=2*t[:,5].sum()/(t[:,3]+t[:,4]).sum()
    x=brentq(lambda d:(1-d)**3*(1+d)-q,0,1)
    emit('geometry n ratio-T pooled-overlap inferred-d/T',int(n),np.mean((t[:,2]/n)**.25),q,x)
a=load('order')
assert a.shape==(320,11) and np.all(a[:,7]==1) and np.all(a[:,10]==1)
fit('wilson-absolute',a,a[:,7]*np.exp(-1))
print('one-sided nonzero probability 95 simultaneous 10',1-(.05/10)**(1/64))
