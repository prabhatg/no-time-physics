from flat import *
import sys
def check(row,angles):
    L,T=4,16
    theta=np.array(angles[:3])
    u=angles[3]
    vals=row[2:].reshape((3,9,12))
    pred=np.zeros_like(vals)
    for i in range(3):
        m=2 if i==1 else 1
        def g(v):
            p=(theta+pi*np.array(v))/L
            E,d=line(p)
            if i==2:E=np.arccosh(np.cosh(E)+.5*np.sum(np.sin(p/2)**2)/d)
            w=(2*pi*np.arange(T*m)+u*m)/(T*m)
            t=np.arange(9)
            return (np.exp(1j*t[:,None]*w)/(d*(np.cosh(E)-np.cos(w)))).mean(axis=1)
        o=g([0,0,0])
        for k,n in enumerate([rays[0],*rays[3:],*rays[1:3]]):
            j=[0,2,5,8,10][k]
            if k>=3 and i==2:continue
            a,b=g(n),g(-np.array(n))
            pred[i,:,j]=(a*b.conj()).real
            pred[i,:,j+1]=(.5*(a+b)).real
            if k in [1,2]:pred[i,:,j+2]=(.5*(a+b)*o.conj()).real
    err=abs(vals-pred)
    print('field',int(row[0]),'gauge residual',f'{row[1]:.2g}','maximum absolute discrepancy',f'{err.max():.2g}')
    assert err.max()<1e-6
for row,a in zip(np.loadtxt(sys.argv[1]),[(.4,-.35,.8,1.25),(1.75,-1.25,1.45,-2.2),(3.03,1.51,-.77,.45)]):
    check(row,a)
