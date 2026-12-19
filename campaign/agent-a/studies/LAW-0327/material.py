from chains import abelian,setup
from source import *
from scipy.linalg import eigh,norm
from scipy.optimize import brentq
def experiment(n,fn):
    T,V,Cas,N=fn(n,np.ones(n-1))
    mask=np.eye(len(N))
    if Cas is not None:
        c,U=eigh(Cas.toarray())
        mask=U[:,abs(c)<1e-8]
        assert max(norm(Cas@mask),norm(Cas@(T@mask)),norm(Cas@(V@mask)))<1e-9
    M=mask.T@((N@((-1.)**np.arange(n)))[:,None]*mask)
    T=mask.T@(T@mask);V=mask.T@(V@mask)
    def spec(m=.3,s=0.,scale=1.):
        H=(np.exp(-s)*T+np.exp(s)*V+m*M)*scale
        e,q=eigh(H,subset_by_index=(0,2))
        assert min(np.diff(e))>1e-7
        P=scale*(np.exp(-s)*T-np.exp(s)*V)
        p=q[:,:2].T@P@q[:,:2]
        return e[1]-e[0],abs(p[1,0])/(e[1]-e[0]),p[1,1]-p[0,0]
    gap,z,t=spec()
    h=1e-5
    assert abs((spec(s=h)[0]-spec(s=-h)[0])/(2*h)+t)<1e-6
    print(fn.__name__,n,'gap, ratio, pressure difference',gap,z,t)
    for u in [0,.3,.6,.9]:
        ratio=fields(1)[-1]/fields(u)[-1]
        for kind,lo,hi in [('scale',1.,1.1),('m',.3,1.),('s',-.4,0.)]:
            def read(y):return spec(**{kind:y})
            if (read(lo)[0]-gap*ratio)*(read(hi)[0]-gap*ratio)>0:
                print('unbracketed',u,kind);continue
            y=brentq(lambda p:read(p)[0]-gap*ratio,lo,hi,xtol=1e-13)
            e,r,_=read(y)
            print('heldout',u,kind,y,e/(gap*ratio)-1,r/z-1)
            assert abs(e/(gap*ratio)-1)<1e-10
            if kind=='scale':assert abs(r/z-1)<1e-6
if __name__=='__main__':
    for fn in [abelian,setup]:
        for n in (4,6):experiment(n,fn)
