"""Exploratory tests requested in the #399 review. Errors of both sample means."""
from score import *
old=np.loadtxt('anchors.dat')
u=np.exp(old[:,0]-old[:,0].max()); u/=sum(u)
for i,energy in enumerate(2*np.arcsinh(np.sqrt([1.,2.])/2)):
    X=gauge[:,i,:,0]
    Y=old[:,1+i*7:8+i*7]
    y=u@Y
    fold=X[:,:7]+X[:,12:5:-1]
    shape=np.cosh((12-np.arange(13))*energy)/np.sinh(12*energy)*np.tanh(6*energy)
    free=y[0]*shape
    s=np.array([np.hypot(jack(X,w,n),shape*jack(Y,u,n)[0]) for n in (16,32)])
    d=np.array([np.hypot(jack(fold,w,n),jack(Y,u,n)) for n in (16,32)])
    print('star',i,'T12 AA anchor and errors',fmt([y[0],jack(Y,u,16)[0],jack(Y,u,32)[0]]))
    print('T12 minus folded T24 AA, errors 16 32, discrepancy')
    for j,e in enumerate(y-w@fold):
        print(j,fmt([e,*d[:,j],e/max(d[:,j])]))
    estimates=[]
    for a in parts[i*2:i*2+2]:
        E,x,b,mass=np.array([list(map(float,r.split()[4:])) for r in a.splitlines()[2:]]).T
        estimates.append((E,mass*x*x*np.tanh(6*E)))
    estimates.append((np.array([energy]),np.array([y[0]*np.tanh(6*energy)])))
    pred=np.array([np.cosh(np.outer(12-np.arange(13),E))@(R/np.sinh(12*E)) for E,R in estimates])
    assert abs(pred[2]-free).max()<1e-13
    print('T24 AA measured A B free freeError16 freeError32 freeDiscrepancy')
    for j,m in enumerate(w@X):
        print(j,fmt([m,*pred[:,j],*s[:,j],(m-free[j])/max(s[:,j])]))
    print('real-time forecast only A B free half(minimum pair gap)')
    for t in [.25,.5,1.,2.]:
        trials=np.array([2*R@np.sin(t*E) for E,R in estimates])
        print(t,fmt([*trials,min(np.diff(sorted(trials)))/2]))
