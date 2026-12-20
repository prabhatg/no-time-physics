import numpy as np
from scipy.special import roots_laguerre
for N in [4,8,16,32,64]:
    a,w=roots_laguerre(N)
    b=np.sqrt(2*w/3)*a*(3-a)
    D=np.r_[2*a,6.]
    for A in [1,2,4]:
        l=np.sqrt(6/A)
        K=np.diag(D)
        K[:-1,-1]=K[-1,:-1]=-l*b
        q,U=np.linalg.eigh(K)
        X=np.r_[b/A,0.]@U;Y=l*U[-1]
        h=np.argmin(abs(q-6))
        assert abs(q[h]-6)<1e-10 and abs(X[h])<1e-10
        assert abs((X[h]+.01*Y[h])**2-6e-4/(A+2))<1e-12
        assert abs(q.sum()-D.sum())<1e-9 and abs((q*q-D*D).sum()-48/A)<1e-8
        errs=[]
        def logdet(s):return (np.log(s+q)-np.log(s+D)).sum()
        for s in [1,4,16]:
            direct=1-l*l*np.sum(b*b/(s+2*a))/(s+6)
            errs.append(abs(np.exp(logdet(s))-direct))
        assert max(errs)<1e-10
        def heat(t):return (np.exp(-t*q)-np.exp(-t*D)).sum()
        def thermal(t):
            def f(p):return t*np.log(-np.expm1(-np.sqrt(p+.25)/t))
            return (f(q)-f(D)).sum()
        values=[thermal(t) for t in [.5,1,2]]
        assert max(values)<0 and logdet(.25)<0
        q[q<1e-11]=0
        def pot(r):return np.array([X*X,X*Y])@np.exp(-np.sqrt(q)*r)
        print('N A logdet heat(.1,1) F(.5,1,2) XX XY at .1,1,4',N,A,*['%.9g'%v for v in [logdet(.25),heat(.1),heat(1),*values,*pot(.1),*pot(1),*pot(4)]])
