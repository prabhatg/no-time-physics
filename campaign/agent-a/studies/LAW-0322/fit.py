from induce import *
from scipy.special import expit
def fit(X,y):
    n,d=X.shape
    theta=np.linalg.lstsq(X,y,rcond=None)[0]
    r=y-X@theta
    R=1-r@r/(y@y-y.mean()**2*n)
    V=np.linalg.inv(X.T@X)
    cov=V@((X.T*r**2)@X)@V*(n/(n-d))
    return theta,cov,R
def reg(A,n):
    one=np.ones(len(A));S=A[:,7]
    X=np.c_[n*one,A[:,2:6]]
    for i in (9,11,13,14):
        y=A[:,i]
        theta,cov,R=fit(X,y)
        d=theta[1]
        ratios=theta[2:]/d
        J=(np.eye(5)[2:]-np.outer(ratios,np.eye(5)[1]))/d
        errors=np.sqrt(np.diag(J@cov@J.T))
        J=np.eye(5)[2:]-np.outer([-2,1,0],np.eye(5)[1])
        test=J@theta/np.sqrt(np.diag(J@cov@J.T))
        scores=[]
        for H in [one[:,None],np.c_[one,A[:,8]],np.c_[one,S],X]:
            k=2048
            v=np.linalg.lstsq(H[:k],y[:k],rcond=None)[0]
            r=y[k:]-H[k:]@v
            tr=y[:k]-H[:k]@v
            scores.extend([1-r@r/(y[k:].var()*k),k*np.log(tr@tr/k)+2*len(v)])
        print('fit',n,i,'intercept/N slope0 SEboth ratios SE Z R2 testR2 AIC',fmt([*theta[:2],*np.sqrt(np.diag(cov))[:2],*ratios,*errors,*test,R,*scores]))
def shift(A,n):
    pilot=np.loadtxt('pilot.dat')
    for i in (13,14):
        r=pilot[(pilot[:,0]==n)&(pilot[:,1]==i)][0,3:].reshape(-1,2)
        x=A[:,:7];u=np.ones(len(A))/len(A);v=softmax(-A[:,i])
        for j in (7,8):
            p=softmax(-.05*A[:,j]);q=softmax(-.05*A[:,j]-A[:,i])
            def center(w):return w[:,None]*(x-w@x)
            def row(y):return np.r_[y.sum(0),np.linalg.norm(y,axis=0)*np.sqrt(len(x)/(len(x)-1))]
            def ent(w):return -xlogy(w,w).sum()
            def infl(w):return -w*(np.log(w)+ent(w))
            err=np.linalg.norm(infl(p)-infl(q))
            print('shift',n,i,j,'ESS base with raw, deltaS SE',fmt([ess(p),ess(q),ess(v),ent(q)-ent(p),err]))
            a=center(q)-center(p);b=center(v)-center(u)
            def effect(x0,y0):
                return list(map(lambda t:pair(t,x0,y0),x.T))
            obs=np.array(effect(p,q))
            print('baseline',fmt(p@x))
            print('response shift SE',fmt(obs.ravel()))
            print('BD alone fixed matter shift SE',fmt(np.ravel(effect(v,q))))
            print('interaction shift SE',fmt([*((q-p)-(v-u))@x,*np.linalg.norm(a-b,axis=0)]))
            if j==7:
                ok=abs(obs[:,0]-r[:,0])<=np.maximum(.3*abs(r[:,0]),3*np.hypot(obs[:,1],r[:,1]))
                print('forecast pass',*ok.astype(int))
                gate=abs(r[:,0])>3*r[:,1]
                print('direction correct/eligible',sum(gate&(obs[:,0]*r[:,0]>0)),sum(gate))
                if i==13:sectors(A,n,p,q)
def sectors(A,n,p,q):
    f=A[:,0];g=A[:,17]
    # Top positive eigenvalue / n converted to a phase at the count rate.
    vals=[A[:,15],A[:,16],g]
    for b in (1,.5):
        vals+=[(1+4*(1-b)*np.sin(g/(2*n))**2/b**2)**-12,(1+(g/(b*n))**2)**-12]
    print('SJ escape purity freq echo1/stochastic half/stochastic (on, change,SE)',fmt([v for a in vals for v in [q@a,*pair(a,p,q)]]))
    print('support min max',int(min(A[:,18])),int(max(A[:,18])))
    w=2*f
    # Use the same neutral string x=3k,y=2. On adds k times normalized comparability.
    for k in (.375,1):
        a=3*k+k*w
        c=-a-2+np.logaddexp(np.hypot(a-2,.2),-np.hypot(a-2,.2))
        r=softmax(np.log(q)+c)
        print('color fixed background',k,fmt(pair(f,q,r)))
    # Second test lets both neutral and active costs see the central weight.
    for k in (.375,1):
        def l(z):
            a=k*(2+(1+z)*w)
            return -a-2+np.logaddexp(np.hypot(a-2,.2),-np.hypot(a-2,.2))
        r=softmax(np.log(q)+l(1)-l(0))
        print('color shared background',k,fmt(pair(f,q,r)))
for n in (30,50,80):
    A=np.loadtxt('test%d.dat'%n)
    reg(A,n);shift(A,n)
