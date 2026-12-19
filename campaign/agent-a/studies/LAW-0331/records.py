import numpy as np
from scipy.optimize import brentq
from response import cell,state,spectrum,predict
from displaced import equilibrium
rng=np.random.default_rng(33103)
def clock(c):
    t,v,r=c
    E,Q=np.linalg.eigh(t+v+r)
    a=np.diag(Q.T@(v-t)@Q)
    assert E[2]-E[1]>1e-5 or np.max(abs(v))+np.max(abs(r))==0
    def gap(L):return np.diff(spectrum(c,L)[:2])[0]
    return gap(1.01)/gap(1),(a[1]-a[0])/(E[1]-E[0])
def marks(expect):
    # columns are baseline and strained preparations
    y=np.array([np.ones_like(expect),expect])
    totals=rng.poisson(1e6*y,size=(4096,*y.shape)).sum(0)
    val=np.log(totals[1]/totals[0])
    se=np.sqrt((1/totals).sum(0))
    assert max(abs(val-np.log(expect))/se)<5
    return totals,val,se
def records():
    samples=[]
    for n in [4,6]:
        for null in [False,True]:
            cs=[cell(j,n,1) for j in (0,1)]
            if null:cs=[(t,v*0,r*0) for t,v,r in cs]
            G,Z=np.array([clock(c) for c in cs]).T
            slope=Z[0]-Z[1]
            a,val,se=marks(np.r_[G,1.01])
            y=val[0]-val[1];err=np.linalg.norm(se[:2])
            print('n null slope exact log difference measured SE rod log SE',n,null,slope,np.log(G[0]/G[1]),y,err,val[2],se[2])
            if null:assert abs(slope)<1e-10 and abs(G[0]-G[1])<1e-10
            else:
                print('inferred log strain linear SE expected',y/slope,err/abs(slope),np.log(1.01))
                def model(L):
                    z=[np.diff(spectrum(c,L)[:2])[0]/np.diff(spectrum(c,1)[:2])[0] for c in cs]
                    return np.log(z[0]/z[1])-y
                print('nonlinear recovered length',brentq(model,.995,1.025))
            # Unknown duration and event density can vary independently
            for factor in [2.,.5]:
                assert np.allclose((G/factor)*factor,G)
                assert np.isclose(1.01*factor/factor,1.01)
            samples.append([n,int(null),*G,*Z,*a.ravel()])
    np.savetxt('readings.dat',samples,fmt='%.16g')
def work():
    cells=[cell(0,6,1.),cell(1,6,.75)]
    S,D,la,Kt,K,Ksep,Kp,J,e=predict(cells,.25)
    print('offset baseline J K shifted K',J,K,K+.01)
    for h in (.04,.02,.01):
        x=h*np.array([-2.,-1.,1.,2.]);L=1+x
        u=np.array([equilibrium(cells,S,l)[0] for l in L])
        weights=L*np.array([-1.,2.,-2.,1.])/(2*h**3)
        base=u+la*L+D/L
        # Initial energy is zero. Integrated reversible work includes the supports.
        B=-.01
        rival=u+(la-B/2)*L+(D-B/2)/L+B
        assert abs(weights@(rival-base))<1e-7
        assert np.max(abs(rival-base+B*x*x/(2*L)))<1e-12
        noise=1e-8
        sd=noise*np.linalg.norm(weights)
        score=weights@base
        print('h J estimate offset cubic maxWork noiseSE single-work SD for 5SE',h,score,weights@rival,weights@(rival+.1*x**3/6),max(abs(base)),sd,abs(score)/(5*np.linalg.norm(weights)))
def controls():
    beta=1.2
    for m in (0.,.3,1.,3.):
        t,v,M=cell(0,2,m)
        for g in [0,1]:
            c=(t,g*v,M)
            S,D,la,Kt,K,Ksep,Kp,J,e=predict([c],beta)
            a=np.sqrt(2)/16*g;t0=1/np.sqrt(2);E=np.hypot(t0,m+a)
            r=np.tanh(beta*E)
            pred=r*(m*(m+a)*E**2-t0**2*(m+2*a)**2)/E**3
            assert abs(pred-K)<1e-10 and abs(K-Kp)<1e-10
            if g==0:
                for L in [.5,.8,1.,1.3,2.]:
                    U,_=equilibrium([c],S,L)
                    assert abs(U+D/L+la*L-r*(np.hypot(t0,m*L)-E)**2/(2*E*L))<1e-10
            print('two-state m gauge K',m,g,K)
if __name__=='__main__':
    controls();records();work()
