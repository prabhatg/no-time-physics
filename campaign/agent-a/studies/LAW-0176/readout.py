"""Primary state checks. Character integration, full rank reduced loop state and measured cost."""
import numpy as np
from math import pi,log,exp
from itertools import product
from scipy.special import exp1
from collections import Counter
paths=[r.split() for r in open('paths.dat')]
for d in (1,2,3):
    p=.2
    def probs(x):return np.r_[1-x,np.full(d*d,x/(d*d))]
    def H(x):
        w=probs(x)
        return -np.log(w)@w
    dh=(H(p+.000001)-H(p-.000001))/.000002
    assert abs(dh-log(4*d*d))<1.e-9
    print('rep, entropy, derivative',d,'%.10f %.8f'%(H(p),dh))
    # Weyl integration formula on maximal torus, exact Fourier frequencies fit grid
    z=np.exp(2j*pi*np.arange(19)/19)
    X=np.array(list(product(z,repeat=max(1,d-1))))
    if d>1:X=np.column_stack([X,1/np.prod(X,axis=1)])
    measure=np.ones(len(X))
    for i in range(d):
        for j in range(i):
            measure*=abs(X[:,i]-X[:,j])**2
    measure/=measure.sum()
    t=X.sum(1)
    for phi in [0,.7,1.4]:
        w=.4*(np.exp(1j*phi) if d==1 else (2*np.cos(phi)+d-2)/d)
        a=((1+np.sqrt(1-4*abs(w)**2))/2)**.5
        b=w/a
        P=abs(a+b*t.conj())**2
        assert abs(P@measure-1)<1e-12
        assert abs((P*t)@measure-w*(1+(d==2)))<1.e-12
        if d==1:assert abs((P*t*t)@measure)<1e-12
print('T detector n prep blind q=0, q=1, q=2 visibilities per available pair (all paths), normalized large Wilson, planted normalized loop, area proxy')
for T in (20,30,40):
    for j in (0,1):
        Y=[x for x in paths if int(x[0])==T and int(x[2])==j]
        q=sum(len(x)-5 for x in Y)
        n=sum(int(x[4])*(int(x[4])-1)//2 for x in Y)
        angles=np.array([float(y) for x in Y for y in x[5:]])
        assert len(angles)==q
        # zero phase controller, keep no-decision preparations, shift on the observed ensemble
        pplus=.5+.12*np.cos(angles)
        print(T,j,n,len(Y),sum(len(x)==5 for x in Y),'%.5f %.5f 0 %.7f %.7f %.7f'%(.6,.24*q/n,2*q/(15*n),2/15,log(15/2)/T**2),
              'mean P+ selected %.7f'%pplus.mean())
    cells=np.array([sum(int(x[4])//2 for x in paths if int(x[0])==T and int(x[1])==j) for j in range(32)])
    w=2-6*cells*exp1(1/(2*pi))/(pi*T*T)
    print('W +/- SEM %.9f %.9f'%(w.mean(),w.std(ddof=1)/np.sqrt(len(w))))
for d in (2,4):
    x=np.loadtxt(f'cells{d}2.dat')
    y=np.loadtxt(f'cells{d}3.dat')
    print('cell',d,'Poisson prob of hit %.7f'%(4.5*exp(-3)*(x[:,0].mean()+(d==4)*y[:,0].mean())))
for d in (2,4):
    L=open('sample.log').read().split('d n hit SEM '+str(d)+' 2 ')[1].split('pure gauge')[0]
    print(d,Counter(l.split()[-1] for l in L.splitlines() if l.endswith(('pass','fail'))))
