from route import *
from induce import pair
from scipy.optimize import brentq
def routeRuler(w):
    # Independent matrix element of the hopping generator and a Gaussian kick
    worst=0
    for r in [1,3]:
        H=chain(w,split=r)
        X,_,i,j,b,_=links(1+3*r)
        E,V=np.linalg.eigh(H)
        a=np.repeat(np.sqrt(w)/r,r)
        d=X@np.repeat(w/r,r)
        q=V[i,0]*V[j,0]
        A=np.bincount(b,q*np.exp(-(d[i]-d[j])**2))/np.bincount(b,q)
        Wt=np.sqrt(-np.log(A))
        R=np.bincount(b,-2*H[i,j])/np.bincount(b)
        # Infer a from R times incident dual lengths relative to a.
        # Independent absolute determination only on uniform interior bonds.
        v=(np.r_[0,a]+np.r_[a,0])/2
        known=np.sqrt(v[:-1]*v[1:])/a
        measured=np.sqrt(Wt/(R*known))
        worst=max(worst,max(abs(measured.reshape(3,r).sum(1)-np.sqrt(w))))
    return worst
def data():
    Y=np.loadtxt('host.dat');p=Y[:,3]
    err=max(routeRuler(w) for w in W)
    print('length max error',fmt([err]))
    assert err<1e-9
    for N,a in ((2,1),(1,2)):
        Wt=N*a;R=N/a
        assert np.sqrt(Wt/R)==a and np.sqrt(Wt*R)==N
        print('W ratio length lapse',Wt,R,a,N)
    # Two fixed outer probes with either orientation and an order-dependent middle length
    for n in [30,50,80]:
        A=np.loadtxt('test%d.dat'%n)
        weight=softmax(-.05*A[:,7]-A[:,13])
        f=A[:,0];x,idx=np.unique(f,return_inverse=True)
        for sign in [1,-1]:
            def row(w):
                z=[]
                for a,b in [(0,0),(1,0),(0,sign),(1,sign)]:
                    z.append(eig(chain(w,[a,0,b]))[3])
                return z[0]+z[3]-z[1]-z[2]
            d=np.array([row([1,2*v,1]) for v in x])[idx]
            assert min(sign*d)>0
            joint=softmax(np.log(weight)+d)
            print('n sign D min max mean, isolated shift f and SE',n,sign,fmt([min(d),max(d),weight@d,*pair(f,weight,joint)]))
    # A small realistic perturbation of a phase count: sign tests at unit weights
    for j in (.5,1):
        k=j*(j+1)/2
        def F(u,b):
            w=np.array([1,u,1])
            return -.5*eig(color(w,j,b))[3]
        h=1e-5
        print('string k, slope',fmt([k,((F(1+h,1)-F(1-h,1))-(F(1+h,0)-F(1-h,0)))/(2*h)]))
    # action-only control yields static response 0 for scalar count cost
    print('mass-1 signal planning, five SE per arm at unit Gaussian amplitude noise',
          fmt([2*25/(p@Y[:,25])**2]))
if __name__=='__main__':data()
