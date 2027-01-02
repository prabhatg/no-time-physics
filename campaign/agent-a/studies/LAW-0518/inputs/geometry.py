"""Frozen flat backgrounds. u=sqrt(a). All distance integrals in c/H100."""
import json
import numpy as np
from scipy.optimize import brentq
from scipy.stats import chi2, norm
from numpy.polynomial.chebyshev import chebinterpolate
from numpy.polynomial.legendre import leggauss
g,w=leggauss(96)
U,D=1/np.sqrt([1090.9,1060.9])
b=.75*.02236/.00002472
def out(key,*args): print(key,*('%.10g'%a for a in args))

class Curve:
    def __init__(self,kind='record',wm=.143,angle=301.471):
        self.wm,self.c,self.kind=wm,wm-.02236,kind
        def constraint(v):
            self.v=v
            return np.pi*self.integral(U,1)/self.integral(0,U,True)-angle
        self.v=brentq(constraint,.001,5,xtol=1e-14)
        self.rd=self.integral(0,D,True)
        self.h=self.P(1)**.5
        self.R=wm**.5*self.integral(U,1)
        self.x=self.c/self.v
        assert abs(constraint(self.v))<1e-8
    def P(self,u):
        y=self.v*u**6/self.c
        f=2*np.sqrt(y)/(1+y) if self.kind=='record' else (u**(-.6) if self.kind=='roll' else 1)
        return .0000418+self.wm*u**2+self.v*u**8*f
    def integral(self,l,r,sound=False):
        width=np.asarray(r-l)[...,None]
        u=np.asarray(l)[...,None]+(1+g)*width/2
        h=self.P(u)
        if sound: h*=3*(1+b*u*u)
        return np.sum(w*width*u/np.sqrt(h),axis=-1)
    def I(self,z): return self.integral((1+z)**(-.5),1)
    def H(self,z): return 100*np.sqrt(self.P((1+z)**(-.5)))*(1+z)**2
    def bao(self,z,kind):
        dm,dh=self.I(z)/self.rd,100/self.H(z)/self.rd
        return np.select([kind=='DM_over_rs',kind=='DH_over_rs',kind=='DV_over_rs'],
                         [dm,dh,(dm**2*dh*z)**(1/3)],default=np.nan)
    def cmb(self,alt):
        R,L,B,r,s,t=(1.7493,301.462,.02239,.47,-.66,-.34) if alt else (1.7502,301.471,.02236,.46,-.66,-.33)
        err=np.array([(self.R-R)/(.00465 if alt else .0046),0,(.02236-B)/.00015])
        return np.linalg.solve(np.linalg.cholesky([[1,r,s],[r,1,t],[s,t,1]]),err)

def sn(survey):
    with open(survey+'.json') as f: d=json.load(f)
    G=np.zeros((19,19))
    i,j=np.triu_indices(19)
    G[i,j]=G[j,i]=d['upper']
    L=np.linalg.cholesky(G).T
    def whiten(fun,N=18):
        def mu(q):
            z=np.expm1((1+q)*d['logmax']/2)
            return 5*np.log10(fun(z)/z)
        a=chebinterpolate(mu,N)
        return L@np.r_[1.,-a[1:],np.zeros(18-N)]
    for om,target in [d['direct'][:2],(.315,d['direct'][2])]:
        def I(z):
            return ((1+om*((1+z[:,None]*(1+g)/2)**3-1))**(-.5)@(w/2))*z
        r=whiten(I)
        assert abs(r@r-target)<1e-6
    return d['n']-1,whiten

def evaluate(key,r,df,verbose):
    sq=np.array([u@u for u in r])
    out(key+'_chi2_L_X_Q',*sq)
    if verbose:
        out(key+'_p_abs',*chi2.sf(sq,df))
        for j in (0,2):
            diff=r[1]-r[j]
            distance=np.linalg.norm(diff)
            delta=sq[1]-sq[j]
            Z=(distance**2-delta)/(2*distance)
            out(key+'_vs_'+('L' if j==0 else 'Q')+'_delta_D_Z_pnull_pX_power',
                delta,distance,Z,norm.sf(Z),norm.sf(distance-Z),norm.cdf(distance-norm.ppf(.99)))
    return sq

def main():
    cases=[(.143,301.471),(.142,301.471),(.144,301.471),(.143,301.462)]
    data={s:sn(s) for s in ['Dovekie','Unite']}
    z,y=np.loadtxt('desi_mean.txt',usecols=(0,1),unpack=True)
    kind=np.loadtxt('desi_mean.txt',usecols=2,skiprows=1,dtype=str)
    L=np.linalg.cholesky(np.loadtxt('desi_cov.txt'))
    for wm,angle in cases:
        verbose=(wm,angle)==cases[0]
        out('wm_angle',wm,angle)
        models=[Curve(k,wm,angle) for k in ['Lambda','record','roll']]
        for p in models: out(p.kind+'_v_h_rd_R',p.v,p.h,2997.92458*p.rd,p.R)
        X=models[1]
        x=X.x
        out('x0_zcross_w0_localwa',x,x**(-1/3)-1,-(1+3*x)/(2+2*x),-3*x/(1+x)**2)
        if verbose:
            for t in (0,.25,.5,1,2):
                u=x*(1+t)**3
                out('z_w_H_L_X_Q',t,-(1+3*u)/(2+2*u),*[p.H(t) for p in models])
        cmb=np.array([p.cmb(angle==301.462) for p in models])
        out('CMBgeometry_chi2',*(cmb**2).sum(axis=1))
        bao=np.array([np.linalg.solve(L,y-p.bao(z,kind)) for p in models])
        scores=evaluate('BAO',bao,13,verbose)
        if verbose: assert abs(scores[1]-9.589111883)<1e-6
        for s,(df,whiten) in data.items():
            res=np.array([whiten(p.I) for p in models])
            sq=evaluate(s,res,df,verbose)
            if verbose:
                out(s+'_raw_LCDMfit',*json.load(open(s+'.json'))['direct'])
                err=max(abs(r@r-u@u) for r,u in zip(res,[whiten(p.I,14) for p in models]))
                out('max_chi2_change_14_to_18',err)
                assert err<1.e-5
            out('geometry_sum_'+s,*(sq+scores+(cmb**2).sum(axis=1)))
if __name__=='__main__':main()
