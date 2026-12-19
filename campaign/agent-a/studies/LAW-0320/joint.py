"""All sectors on the same discrete distribution. Importing feedback also checks its archive."""
from feedback import N,W,logprior,patch
from field import save,setup
from scipy.special import logsumexp,softmax
import numpy as np
def chain(w,refine=False):
    a=np.sqrt(w);rate=a.copy()
    if refine:a,rate=np.repeat(a/2,2),np.repeat(rate,2)
    X,_,i,j,b=setup(len(a)+1)
    v=(np.r_[0,a]+np.r_[a,0])/2
    r=np.r_[rate[0],(rate[1:]+rate[:-1])/2,rate[-1]]
    flux=X+.25*(-1.)**np.arange(len(a))
    charge=np.diff(flux,axis=1,prepend=0,append=0)
    mass=charge@(r*(-1.)**np.arange(len(a)+1))
    H=np.diag(mass+.5*X**2@(a*rate))
    H[i,j]=-.5*rate[b]/np.sqrt(v[b]*v[b+1])
    assert np.all(np.sum(abs(flux[i]-flux[j]),axis=1)==1)
    e,u=np.linalg.eigh(H);p=softmax(-2*e)
    R=(u*p)@u.T
    D=X@(a*rate)
    z=R[i,j]
    atten=np.bincount(b,weights=z*np.exp(-(D[i]-D[j])**2))/np.bincount(b,weights=z)
    got=np.sqrt(-np.log(atten))/rate
    assert np.max(abs(got-a))<1e-9
    if refine:return max(abs(got[::2]+got[1::2]-np.sqrt(w)))
    return e,p,R.diagonal()@(flux[:,1]%2),max(abs(got-a))
def calc(n,w):
    e,p,odd,err=chain(w)
    thermal=lambda y:np.array([logsumexp(-2*y),y[0],softmax(-2*y)@(y-y[0]),-softmax(-2*y)@np.log(softmax(-2*y))])
    a=thermal(e)
    assert abs(a[0]-patch(w,.5,1,0))<1e-10
    strings=[]
    for j in (.5,1.):
        y,t=np.linalg.eigh([[j*(j+1)*w.sum()/2,.1],[.1,np.sqrt(w[0])+np.sqrt(w[-1])]])
        a+=thermal(y);strings.append(t[0]**2@softmax(-2*y))
    gap=e[1]-e[0]
    x=gap/sum(n)
    echo=[]
    for keep in (1,.5):
        echo.extend([(1+4*(1-keep)*np.sin(x/2)**2/keep**2)**-12,(1+(x/keep)**2)**-12])
    return [*a,a[1]/np.sqrt(w).sum(),gap,(e[2]-e[0])/gap,odd,*strings,*echo,err,chain(w,True)]
A=np.array([calc(n,w) for n,w in zip(N,W)])
prob=softmax(logprior+2*A[:,0])
assert abs(prob.sum()-1)<1e-12
print('joint values mean dispersion')
for s,v in zip('logZ E0 excitation entropy E0_density gap gap_ratio odd fundamental adjoint event1 metric1 eventHalf metricHalf'.split(),A.T):
    print(s,'%.9f %.9f'%(prob@v,np.sqrt(prob@(v-prob@v)**2)))
print('max ruler residual below 1e-9',bool(A[:,-2:].max()<1e-9))
vis=prob@A[:,2];dark=(A[:,2]*prob).sum()
print('thermal ratio %.9f'%(dark/vis))
out=[]
for c in (0,-1):
    probs=[]
    for q in (-1,1):
        shift=np.array([patch(w,.5,1,q)-patch(w,.5,1,0)-2*c*w[1] for w in W])
        probs.append(softmax(logprior+2*A[:,0]+shift))
    out.extend(probs)
    delta=(np.mean(probs,0)-prob)@N
    print('source',c,'neutral central %.9f delta'% (prob@N[:,1]),*('%.9f'%x for x in delta))
save('joint.dat',np.column_stack([N,A,prob,*out]))
