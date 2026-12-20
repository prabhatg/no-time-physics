"""Causal-order pulses paired with independent radial/time evaluator."""
import os,subprocess,tempfile
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad
def sample():
    with tempfile.TemporaryDirectory() as folder:
        exe=folder+'/ord'
        subprocess.run(['g++','-std=c++17','-O3','-mpopcnt','-ffp-contract=off','orders.cpp','-o',exe],check=True)
        with open('orders.dat','w') as f:
            subprocess.run([exe],stdout=f,check=True)
    d=np.loadtxt('orders.dat')
    assert len(d)==288 and np.isfinite(d).all()
    return d
def exact(p,m):
    w=np.hypot(p,m)
    def response(t):
        return quad(lambda u:(t-u)*np.sinc(w*(t-u)/np.pi)*np.sin(4*np.pi*u)**2,0,.25,epsabs=1e-13)[0]
    return np.array([response(t/4) for t in range(1,5)])
def averaged(rho,N,Q):
    t=np.arange(N+1)/N
    h=np.where(t<.25,np.sin(4*np.pi*t)**2,0)
    a,w=roots_legendre(Q)
    r=t[:,None]*(a[None,:]+1)/2
    lam=(rho*np.pi/24)*(t[:,None]**2-r*r)**2
    weight=t[:,None]*w[None,:]*np.sqrt(rho/6)*r*r*np.exp(-lam)
    weights=np.stack((weight,weight*lam,weight*(lam**2/2),weight*(lam**3/6)))
    pred=np.empty((5,2,2,4))
    for i,p in enumerate([0,6]):
        z=np.sum(weights*np.sinc(p*r/np.pi),axis=2)
        K=np.array([[1,0,0,0],[3,-4,0,0],[2,-2,0,0],[3,-7,4,0],[5,-25,36,-16]])@z
        for j,k in enumerate(K):
            for l,m in enumerate([0,3]):
                e=h.copy()
                for t0 in range(1,N+1):
                    # both trapezoidal endpoint terms vanish, k(0)=e(0)=0
                    v=k[t0:0:-1]@e[:t0]/N
                    e[t0]-=m*m*v
                    if t0%(N//4)==0:pred[j,i,l,t0//(N//4)-1]=v
    return pred
def main():
    d=sample()
    rng=np.random.default_rng(34219)
    for rho in (256,1024,4096):
        P=averaged(rho,2048,96); Q=averaged(rho,1024,64)
        print('rho max-refinement',rho,'%.6g'%abs(P-Q).max())
        Y=d[d[:,0]==rho]
        print('zero emissions and scale',int((Y[:,3]==0).sum()),'eta',9/np.sqrt(rho))
        Y=Y[:,4:].reshape(96,5,2,2,4)
        norm=lambda x:np.linalg.norm(x,axis=-1)
        samples=rng.integers(96,size=(2000,96))
        for i,p in enumerate((0,6)):
            for l,m in enumerate((0,3)):
                target=exact(p,m); T=norm(target)
                print('p m local',p,m,*['%.8g'%x for x in target])
                for j,label in enumerate('JSDQT'):
                    y=Y[:,j,i,l,:];obs=y.mean(0);std=y.std(0,ddof=1);pred=P[j,i,l]
                    z=(obs-pred)/std*np.sqrt(len(y))
                    noise=norm(std)/T
                    rms=norm(y-target)/T
                    tails=norm(y-obs)/T
                    rev=np.count_nonzero(y[:,-1]*target[-1]<0)
                    vals=[norm(pred-target)/T,norm(obs-target)/T,noise,np.sqrt(np.mean(rms**2)),*np.quantile(np.sqrt((rms[samples]**2).mean(1)),[.025,.975]),np.quantile(tails,.95),tails.max(),max(abs(z))]
                    print(label,'rel biasPred biasObs SD RMSE CI95 p95tail maxTail maxZ flips',*['%.6g'%v for v in vals],rev)
                    print('meanPred meanObs SD z',*['%.7g'%v for v in np.r_[pred,obs,std,z]])
                noise_ratio=norm(Y[:,1,i,l,:][samples].std(1,ddof=1))/norm(Y[:,0,i,l,:][samples].std(1,ddof=1))
                print('S/J paired boot SD ratio 95%','%.6g %.6g'%tuple(np.quantile(noise_ratio,[.025,.975])))
        ratio=norm(Y[:,1,:,1,:].std(0,ddof=1))/norm(Y[:,1,:,0,:].std(0,ddof=1))
        print('S SD(m=3)/SD(m=0) homogeneous then cosine',*['%.6g'%x for x in ratio])
if __name__=='__main__': main()
