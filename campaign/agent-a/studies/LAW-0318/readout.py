import numpy as np,sys
from scipy.linalg import eigh
from scipy.optimize import root
import slab
from slab import sector,summarize
slab.rng=np.random.default_rng(318676)
T,L,M,idx=sector(8,0,0)
i,j=T.nonzero()
A=np.zeros((7,len(L),len(L)));A[idx,i,j]=1
# Disjoint open-chain hops commute in the fixed-number sector.
for i,j in [(i,j) for i in range(7) for j in range(i+2,7)]:
    assert np.array_equal(A[i]@A[j],A[j]@A[i])
def diag(a,m,F):return m*M+.5*(L+F)**2@a
def ground(t,D):
    v,Q=eigh(np.diag(D)-np.tensordot(t,A,1),subset_by_index=[0,0])
    return v[0],Q[:,0]
def blind(D,y):
    def obs(t):
        e,u=ground(t,D)
        return (A@u)@u
    f=root(lambda t:obs(t)-y,np.full(7,.45),tol=1e-10)
    assert np.max(abs(obs(f.x)-y))<1e-8 and min(f.x)>0
    return f.x
def recovery(a):
    D=diag(a,.25,0)
    D1=diag(a,.25,np.arange(7)<4)
    t=.5/a;e,v=ground(t,D);target=ground(t,D1)[0]-e
    y=(A@v)@v
    x=blind(D,y);b=blind(D,np.round(y,3))
    W,U=eigh(np.diag(D)-np.tensordot(t,A,1))
    F=(A@v)@U[:,1:]
    jac=(2*F/(W[1:]-W[0]))@F.T
    def predict(c):return ground(c,D1)[0]-ground(c,D)[0]
    return [target,predict(x)-target,predict(b)-target,min(np.linalg.eigvalsh(jac)),max(abs(t-x)),max(abs(t-b)),*y]
delay=np.array([.2,.1,.05,.025,4.])
def phases(a,m):
    t=.5/a;D=diag(a,m,0);e,u=ground(t,D)
    vals=[]
    for r in range(1,5):
        f=(np.arange(7)<r).astype(float)
        phase=np.zeros(len(delay))
        assert np.allclose(diag(a,m,f)+diag(a,m,-f)-2*D,a@f)
        for s in (-1,1):
            w,V=eigh(np.diag(diag(a,m,s*f))-np.tensordot(t,A,1))
            # <psi| exp(i H0 tau) exp(-i Hs tau) |psi>
            amp=np.exp(-1j*np.outer(delay,w-e))@(V.T@u)**2
            phase-=np.angle(amp)
        vals.append(phase)
    return np.array(vals)
raw=[];outputs=[];n=[]
for h in range(32):
    stat,w,x,*_=slab.sample(8,1)
    n.append(stat[0])
    if w is None:continue
    a=w[0][:-1]; y=recovery(a);out=[]
    for m in [.25,.7]:
        ref=phases(np.ones(7),m)[0]
        v=phases(a,m)/ref
        ideal=np.cumsum(a)[:4]
        truth=x[1:5]-x[0]
        out.extend([*np.max(abs(v/ideal[:,None]-1),axis=0),np.sqrt(np.mean((v[:,3]-truth)**2)),v[3,3],truth[3]])
        # A reference with twice the exposure biases the .025 ratio by nearly 1/2.
        assert max(abs(v[:,3]*ref[3]/ref[2]/ideal-.5))<.01
        raw.append([h,m,*a,*truth,*v.ravel(),*y])
    outputs.append([*y[:6],*out])
print('counts and valid',min(n),max(n),len(outputs))
summarize('recovery and echo',outputs)
print('max absolute',*('%.10f'%v for v in np.max(abs(np.array(outputs)),axis=0)))
if '--write' in sys.argv:np.savetxt('readout.dat',raw,fmt='%.12g')
assert np.allclose(raw,np.loadtxt('readout.dat'),rtol=2e-8,atol=1e-9)
