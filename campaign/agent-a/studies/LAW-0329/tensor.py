"""Timelike two-particle cuts. Signature -+++. Covariant response indices lowered."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.stats import qmc
from flint import arb,ctx
import sympy as sp
eta=np.diag([-1.,1,1,1]);pi=np.pi
def cuts(mu,M,v):
    beta=np.sqrt(1-4*mu**2/M**2);p=M*beta/2
    xi0=1/6+mu**2/(3*M**2)
    z,w=leggauss(8);theta=2*np.pi*np.arange(16)/16
    z,t=np.meshgrid(z,theta);w=np.tile(w/32,len(theta))
    a=np.sqrt(1-z*z)
    d=p*np.array([0*z,a*np.cos(t),a*np.sin(t),z]).reshape(4,-1).T
    boost=np.eye(4)
    boost[:2,:2]=np.array([[1,v],[v,1]])/np.sqrt(1-v*v)
    Q=M*boost[:,0]
    P=eta+np.outer(eta@Q,eta@Q)/M**2
    x=(Q/2+d@boost.T)@eta;y=(Q/2-d@boost.T)@eta
    out=[]
    for xi in [0,1/6,xi0,1/3,2*xi0]:
        # Direct stress matrix element
        T=-(x[:,:,None]*y[:,None,:]+y[:,:,None]*x[:,None,:])/2
        T+=.5*(((x@eta)*y).sum(1)-mu**2)[:,None,None]*eta
        T+=xi*M**2*P
        assert np.abs(T@Q).max()<1e-10
        N=(T.reshape(-1,16).T*w)@T.reshape(-1,16)
        outer=lambda s:np.einsum(s,P,P)
        pp=outer('ij,kl->ijkl')
        A=p**4*((outer('ik,jl->ijkl')+outer('il,jk->ijkl'))/15-2*pp/45)
        pred=A.reshape(16,16)+M**4*(xi-xi0)**2*pp.reshape(16,16)
        assert abs(pred-N).max()<1e-9
        out.append(N)
    eig=np.linalg.eigvalsh(out[0]-out[2])
    assert abs(eig[:-1]).max()<1e-9 and np.max(abs(out[0]-out[-1]))<1e-9
    print('mass M velocity optimum rank1eig mirror discrepancy for 1/3',mu,M,v,xi0,eig[-1],abs(out[0]-out[-2]).max())

def deriv():
    # Equal-time spacelike distinct points. D_ij = squared interval.
    a,b,c=sp.symbols('a b c',positive=True)
    def box(f,s,t,u):
        return 8*(f.diff(s)+f.diff(t))+4*(s*f.diff(s,2)+t*f.diff(t,2)+(s+t-u)*f.diff(s,t))
    C3=8/(a*b*c)
    for s,t,u in [(a,c,b),(a,b,c),(b,c,a)]:C3=sp.factor(box(C3,s,t,u))
    def one(f):return 8*f.diff(a)+4*a*f.diff(a,2)
    C2=sp.factor(one(one(2/a**2)))
    print('Wick via invariant derivatives',C2,C3)
    assert C2==384/a**4 and C3.subs({a:1,b:1,c:1})==6144
    return sp.lambdify((a,b,c),C3,'numpy')

def evaluate(points,exact=None):
    v=points-np.roll(points,-1,axis=-2)
    s=((v@eta)*v).sum(-1)
    assert np.all(s>0)
    H=2*(np.eye(4)-4*v[...,None]*(v@eta)[...,None,:]/s[...,None,None])/s[...,None,None]**2
    tr=lambda x:np.trace(x,axis1=-1,axis2=-2)
    C2=8*tr(H@H)
    C3=64*tr(H[...,0,:,:]@H[...,1,:,:]@H[...,2,:,:])
    if exact:
        assert np.allclose(C2,384/s**4,rtol=1e-12)
        assert np.allclose(C3,exact(*np.moveaxis(s,-1,0)),rtol=1e-12,atol=1e-8)
    return np.c_[C2,C3]

def probes():
    f=deriv()
    P=np.array([[0.,0,0,0],[0,1,0,0],[0,.5,np.sqrt(.75),0]])
    def ratio(R):return R[3]/np.sqrt(np.prod(R[:3]))
    for X in [P,np.array([P[0],P[1],2*P[1]])]:
        B=evaluate(X[None],f)[0]
        print('shape',*B,'normalized',ratio(B))
    for h in [.01,.04,.08]:
        vals=[]
        for i in range(16):
            x=qmc.Sobol(d=12,scramble=True,seed=32903+i).random_base2(12)
            q=evaluate(P+h*(2*x.reshape(-1,3,4)-1),f)
            vals.append(ratio(q.mean(0)))
        print('half width, ratio and block SE',h,np.mean(vals),np.std(vals,ddof=1)/4)
        assert min(vals)>0
    for b in [[1.],[1.,1.],[1.,-1.],[1.,2.]]:
        print('relative couplings',*b,'stress ratio',np.sqrt(2/3)*sum(t**3 for t in b)/sum(t*t for t in b)**1.5)
    ctx.prec=160
    z=arb(4)/11
    gate=-8+48*z*z+64*z**3
    assert gate>0
    print('sign bound, magnitude',gate.str(18),(arb(2)/3).sqrt().str(18))
    # Shared Bernoulli variable, extra independent Gaussian readout noise allowed.
    prob=(1-1/np.sqrt(7))/2
    skew=(1-2*prob)/np.sqrt(prob*(1-prob))
    assert abs(skew-np.sqrt(2/3))<1e-12
    print('classical mimic probability and ratio',prob,skew)
if __name__=='__main__':
    for mu in [0,1]:
        for M in [3.,6.]:
            for v in [0,.65]:cuts(mu,M,v)
    probes()
