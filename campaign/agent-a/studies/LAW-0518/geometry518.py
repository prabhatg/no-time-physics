"""Retrospective conditional geometry: equal acoustic calibration and nuisance grid."""
from pathlib import Path
import os, sys
import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm
from numpy.polynomial.legendre import leggauss
from itertools import product
BASE = Path(__file__).resolve().parent
os.chdir(BASE/'inputs')
sys.path.insert(0,str(BASE/'inputs'))
from geometry import sn
g,w=leggauss(160)
U,D=1/np.sqrt([1090.9,1060.9])
mean=np.array([1.7502,301.471,.02236])
sig=np.array([.0046,.0895,.00015])
chol=np.linalg.cholesky([[1,.46,-.66],[.46,1,-.33],[-.66,-.33,1]])
def f(x): return x/(1+x+np.hypot(1,x))
def df(x): return .5*(1-x/np.hypot(1,x))
class Curve:
    def __init__(self,kind,wm,wb,angle):
        self.kind,self.wm,self.wb,self.c,self.angle=kind,wm,wb,wm-wb,angle
        self.b=.75*wb/.00002472
        def resid(logv):
            self.v=np.exp(logv)
            return np.pi*self.integral(U,1)/self.integral(0,U,True)-angle
        # Scan a broad positive bracket; this is numerical branch selection.
        grid=np.linspace(-12,16,113)
        signs=np.array([resid(t) for t in grid])
        inds=np.where(signs[:-1]*signs[1:]<0)[0]
        assert len(inds)==1,(kind,wm,wb,angle,inds)
        i=inds[0]; self.v=np.exp(brentq(resid,grid[i],grid[i+1],xtol=2e-13))
        self.rd=self.integral(0,D,True)
        self.h=np.sqrt(self.P(1.))
        self.R=np.sqrt(wm)*self.integral(U,1)
        self.x=self.c/self.v
        r=np.linalg.solve(chol,(np.array([self.R,angle,wb])-mean)/sig)
        self.cmb=r@r
    def P(self,u):
        x=self.c/(self.v*u**6)
        z={'L':lambda:np.ones_like(u),'old':lambda:2*np.sqrt(x)/(1+x),'new':lambda:f(x)}[self.kind]()
        return .0000418+self.wm*u**2+self.v*u**8*z
    def integral(self,l,r,sound=False):
        width=np.asarray(r-l)[...,None]
        u=np.asarray(l)[...,None]+(1+g)*width/2
        p=self.P(u)
        if sound: p*=3*(1+self.b*u*u)
        return np.sum(w*width*u/np.sqrt(p),axis=-1)
    def I(self,z):return self.integral((1+z)**(-.5),1)
    def H(self,z):return 100*np.sqrt(self.P((1+z)**(-.5)))*(1+z)**2
    def bao(self,z,kind):
        dm,dh=self.I(z)/self.rd,100/self.H(z)/self.rd
        return np.select([kind=='DM_over_rs',kind=='DH_over_rs',kind=='DV_over_rs'],[dm,dh,(dm*dm*dh*z)**(1/3)],default=np.nan)
    def q0(self):
        if self.kind=='new':
            x=self.x; pressure=self.v*(x*df(x)-f(x))
            return (self.wm+self.v*f(x)+3*pressure+2*.0000418)/(2*self.h**2)
        return np.nan
def compare(a,b):
    D=np.linalg.norm(a-b); delta=b@b-a@a
    Z=(D**2-delta)/(2*D)
    return delta,D,norm.logsf(Z)/np.log(10),norm.logsf(D-Z)/np.log(10),norm.cdf(D-norm.ppf(.99))
def main():
    z,y=np.loadtxt('desi_mean.txt',usecols=(0,1),unpack=True)
    kinds=np.loadtxt('desi_mean.txt',usecols=2,dtype=str,skiprows=1)
    L=np.linalg.cholesky(np.loadtxt('desi_cov.txt'))
    data={name:sn(name) for name in ('Dovekie','Unite')}
    records=[]
    for i,j,k in product([-1,0,1],repeat=3):
        wm=.143+i*.001; wb=mean[2]+j*sig[2]; angle=mean[1]+k*sig[1]
        curves=[Curve(t,wm,wb,angle) for t in ('L','old','new')]
        baor=[np.linalg.solve(L,y-p.bao(z,kinds)) for p in curves]
        snr={s:[whiten(p.I) for p in curves] for s,(dfree,whiten) in data.items()}
        baoq=np.array([r@r for r in baor]); cmbq=np.array([p.cmb for p in curves])
        snq={s:np.array([r@r for r in rs]) for s,rs in snr.items()}
        joint={s:cmbq+baoq+ss for s,ss in snq.items()}
        records.append([wm,wb,angle,curves[2].v,curves[2].q0(),baoq[2]-baoq[0],*(snq[s][2]-snq[s][0] for s in data),*(joint[s][2]-joint[s][0] for s in data)])
        if i==j==k==0:
            for p in curves: print(p.kind,'v,h,rd,R,q0:',p.v,p.h,p.rd*2997.92458,p.R,p.q0())
            print('BAO chi2 L,old,new',baoq)
            print('CMB compression chi2 L,old,new',cmbq)
            for s in data:
                print(s,'chi2',snq[s],'joint',joint[s])
            for s,r in [('BAO',baor),*snr.items()]:
                print(s,'new-minus-L, D, log10p_L, log10p_new_toward_L, power:',compare(r[0],r[2]))
            for s,(dfree,whiten) in data.items():
                err=max(abs(r@r-whiten(p.I,14)@whiten(p.I,14)) for r,p in zip(snr[s],curves))
                print(s,'order14 vs 18 max chi2 change',err)
    a=np.array(records)
    for x,col in zip(['wm','wb','angle','v_new','q0_new','BAO_delta','Dovekie_delta','Unite_delta','joint_Dovekie_delta','joint_Unite_delta'],a.T):
        print('grid',x,float(col.min()),float(col.max()))
    # conditional curvature and acceleration are not inferred from this grid
    assert np.all(a[:,4]>0) and np.all(a[:,5:]>0)
if __name__=='__main__':main()
