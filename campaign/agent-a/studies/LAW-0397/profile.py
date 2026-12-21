"""Conditional effective theta/v in units a=J=hbar=1. See ions.md."""
import numpy as np
from scipy.io import loadmat
from scipy.special import ndtr, logsumexp
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.stats import chi2, norm
from flint import arb,ctx
import json
ctx.prec=160
D=loadmat('GroundStateBetas.mat',simplify_cells=True)['databulk']
target=json.load(open('target.json'))
def folded(x,L,N=51,left=17):
    # a=left, b=a+L. Distances refer to cuts, with sites at half integers.
    w=np.pi/(2*N)
    cot=lambda y:w/np.tan(w*y)
    f=1/(cot(x)-cot(x-L)+cot(2*left+x+L)-cot(2*left+x))
    A,B,T=np.tan(w*left),np.tan(w*(left+L)),np.tan(w*(left+x))
    assert np.allclose(f,(B*B-T*T)*(T*T-A*A)/(2*(B-A)*(A*B+T*T)*w*(1+T*T)))
    return f
def ring(x,L,P):
    w=np.pi/P
    return np.sin(w*x)*np.sin(w*(L-x))/(w*np.sin(w*L))
def fit(x,y,s):
    w=sum((x/s)**2)
    t=sum(x*y/s**2)/w
    u=w**-.5
    cost=sum(((y-x*t)/s)**2)
    return t,u,cost
def balls(x,y,s):
    # Recompute elementary likelihood and the free integral by Arb on the
    # same binary64 geometry. This does not enclose the DMRG calculation.
    a,b,r=[list(map(arb,map(float,v))) for v in [x,y,s]]
    w=sum((i/j)**2 for i,j in zip(a,r))
    t=sum(i*j/k**2 for i,j,k in zip(a,b,r))/w
    u=1/w.sqrt()
    c=lambda v:sum(z*z for z in [(i-v*j)/k for i,j,k in zip(b,a,r)])
    F=((t/u/arb(2).sqrt()).erf()+((8-t)/u/arb(2).sqrt()).erf())/2
    out=[t,u,c(4),c(t),-c(t)/2+(F*u*(2*arb.pi()).sqrt()/8).log()]
    assert all(v.rad()<arb('1e-26') for v in out)
    return list(map(float,out))
def score(L,extra=0,scale=1):
    block,=[b for b in D if b.shape==(L+1,4)]
    j,y,s,se=block[1:-1].T
    j=j-17
    assert np.array_equal(j,np.arange(1,L)) and np.array_equal(s,se)
    s=np.hypot(s*scale,extra*y)
    x=folded(j,L)
    t,u,c4,c,free=balls(x,y,s)
    assert np.allclose(fit(x,y,s),[t,u,c])
    common=-np.log(s*np.sqrt(2*np.pi)).sum()
    independent=sum(np.log((ndtr((4*L-y)/s)-ndtr(-y/s))/(4*L)))
    sq=lambda v:np.sum(((v-y)/s)**2)
    obj=lambda P:sq(4*ring(j,L,P))
    res=minimize_scalar(obj,method='bounded',bounds=(13,102),options={'xatol':1e-10})
    p=min([13,102,res.x],key=obj)
    mass,err=quad(lambda P:np.exp((obj(p)-obj(P))/2),13,102,points=[p],epsabs=1e-12)
    assert err < 1.e-6*mass
    lring=-obj(p)/2+np.log(mass/89)
    numerical=np.asarray(target[str(L)]['beta'])
    tc=sq(numerical)
    print('cut',L,'extras',extra,scale,'theta/v %.7f se %.7f fixed %.6f free %.6f P %.6f cP %.6f target %.6f'%(t,u,c4,c,p,obj(p),tc))
    z=np.array([-c4/2,free,lring,independent-common,-tc/2])+common
    print('lnZ fixed free P independent projected',' '.join('%.5f'%v for v in z))
    print('pass5 fixed free P(approx) projected',int(chi2.sf(c4,L-1)>.05),int(chi2.sf(c,L-2)>.05),int(chi2.sf(obj(p),L-2)>.05),int(chi2.sf(tc,L-1)>.05))
    if extra or scale!=1:return
    level=norm.isf(.025/(L-1))
    print('95sim maxlower minupper %.6f %.6f; max z fixed %.4f projected %.4f'%(max((y-level*s)/x),min((y+level*s)/x),max(abs(y-4*x)/s),max(abs(y-numerical)/s)))
    print('projected beta free factor %.6f se %.6f chi2 %.6f'%fit(numerical,y,s))
    if L==12:
        # Sensitivity to a shift of boundaries, geometry length, and doubled normalization.
        print('center',*(format(v,'.6f') for v in [y[5],s[5],4*x[5],numerical[5]]))
        print('shifted slopes',*[format(fit(folded(j,L,left=i),y,s)[0],'.5f') for i in (16,18)])
        print('doubled fixed chi2 %.6f'%sq(8*x))
        print('reflection pair 1,11 conservative z %.6f'%(abs(y[0]-y[-1])/(s[0]+s[-1])))
        print('prior doubled logZ free, independent %.5f %.5f'%(common-c/2+np.log(u*np.sqrt(2*np.pi)*(ndtr((16-t)/u)-ndtr(-t/u))/16),sum(np.log((ndtr((8*L-y)/s)-ndtr(-y/s))/(8*L)))))
if __name__=="__main__":
    for L in (6,8,10,12):score(L)
    score(12,scale=2)
    for r in [.1,.2]:score(12,extra=r)
