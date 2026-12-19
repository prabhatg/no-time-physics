"""Agent B #708 postulate comparison. See count-plan.md."""
import band as b
import ctypes as ct
import subprocess,tempfile
import numpy as np
from scipy.stats import t as student
from scipy.special import j0

rho=131072
def avg(c,h=.1):
    return 1+1.2*(c*c+h*h/6)+.36*(c**4+c*c*h*h+h**4/15)
def amplitude(lib,P):
    v=P[P[:,0].argsort(),1]
    ranks=(1+v.argsort().argsort()).astype(np.int32)
    assert np.all(np.diff(v[np.argsort(v)])>0)
    return lib.amplitude(len(P),ranks.ctypes.data)
def sample(lib,j,i):
    rng=np.random.default_rng(334800+10*j+i)
    B=1.6**2
    U=rng.uniform(-1,1,(rng.poisson(2*rho*B),2))
    s=U.mean(1) if i==0 else (U[:,0]-U[:,1])/2 if i==1 else 0
    P=U[rng.random(len(U))*B<(1+.6*s*s)**2]
    ct1,ct2=[np.sum(np.maximum(abs(P[:,0]-.6),abs(P[:,1]-v))<.1) for v in (.6,-.6)]
    Q=P[:1024]
    C=b.pair(Q)
    t,x,fail=b.coords(C)
    t0=Q.mean(1);x0=(Q[:,0]-Q[:,1])/2
    # Independent order-only recursion in past-count order on the subset.
    y=np.zeros(len(Q))
    for k in C.sum(0).argsort(): y[k]=1-y[C[:,k]].sum()/len(Q)
    assert abs(1-y.mean()-amplitude(lib,Q))<1e-11
    return j,i,len(P),ct1,ct2,amplitude(lib,P),fail,b.rms(t-t0),b.discrepancy(x,x0)
def ci(x):
    return np.mean(x),student.ppf(.975,len(x)-1)*np.std(x,ddof=1)/np.sqrt(len(x))
def stats(raw):
    T,X,F=raw.reshape(8,3,-1).transpose(1,0,2)
    print('weights',avg(.6),avg(0),'expected total',2*rho*avg(0,1))
    for lab,y in zip(('temporal','spatial','flat'),(T,X,F)):
        print(lab,'failures',int(y[:,6].sum()))
        for col,name in zip([2,3,4,5,7,8],['N','at t','at x','amplitude','t RMSE','x RMSE']):
            print(name,*ci(y[:,col]))
    for k,ref in [(3,avg(.6)/avg(0)),(4,avg(0)/avg(.6))]:
        a,c=T[:,k],X[:,k]; ratio=a.mean()/c.mean()
        delta,half=ci(a-c)
        # Paired delta-method interval for the ratio of means.
        err=ci((a-ratio*c)/c.mean())[1]
        print('counts',k,'gap',delta,half,'ratio',ratio,err,'target',ref,
              'pass',np.sign(ref-1)*delta>half and abs(ratio/ref-1)<.05)
    print('flat count gap',*ci(F[:,3]-F[:,4]))
    print('grand total gap',*ci(T[:,2]-X[:,2]))
    g,h=ci(T[:,5]-X[:,5])
    print('amplitude gap',g,h,'pass',g>h and abs(g/.04595871-1)<.05)
    print('flat J0',j0(2),'pass',abs(F[:,5].mean()-j0(2))<.01)
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        path=tmp+'/lib.so'
        subprocess.run(['g++','-std=c++17','-O3','-shared','-fPIC','count_path.cpp','-o',path],check=True)
        lib=ct.CDLL(path);lib.amplitude.argtypes=[ct.c_int,ct.c_void_p];lib.amplitude.restype=ct.c_double
        rows=[sample(lib,j,i) for j in range(8) for i in range(3)]
        np.savetxt('count.dat',rows,fmt='%.13g')
        stats(np.loadtxt('count.dat'))
