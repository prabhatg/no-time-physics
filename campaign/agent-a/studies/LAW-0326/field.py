"""Trace reversal implemented directly, periodic inversion, high occupation."""
import numpy as np
from scipy.special import logsumexp
from itertools import product
def total(r,t,g=.04,b=3):
    return (1-1/b)*r+np.log1p(b*g*r)/(b*b*g)-t*(g*r/(1+b*g*r))
if __name__=='__main__':
    eta=np.diag([-1.,1,1,1])
    for v in [0,.01,.1,.5,.9]:
        d=1-v*v
        def tensor(r,t,a):
            return np.array([[r,0,0,v*r],[0,(t+a)/2,0,0],[0,0,(t-a)/2,0],[v*r,0,0,v*v*r]])
        def gram(A,B):
            return (2*(A*(eta@B@eta)).sum()-np.trace(A@eta)*np.trace(B@eta))/d
        K=np.array([[gram(tensor(*a),tensor(*b)) for b in np.eye(3)] for a in np.eye(3)])
        assert abs(K-np.array([[d,1,0],[1,0,0],[0,0,1/d]])).max()<1e-10
        cases=0
        for r,t,s,u in product(range(-3,4),repeat=4):
            a,b=r-u,s-t
            A=tensor(r,t,a)
            assert abs(np.array([-v,0,0,1])@A).max()<1e-10
            assert abs(gram(A,tensor(s,u,b))-(d*r*s+r*u+s*t+a*b/d))<1e-10
            if v==0:
                x,y=np.linalg.solve([[0,25],[25,25]],[r,-t])
                assert abs(25*(-x*s+y*u)-(r*s+r*u+s*t))<1e-10
            cases+=1
        print('v',v,'pairs',cases,'density',K[0,0],'static error',abs(1-K[0,0]),'within',abs(1-K[0,0])<=.02)
    for N in [8,16,32,64,128]:
        D=(np.eye(N)-np.roll(np.eye(N),1,axis=1))*N
        L=D.T@D
        G=np.linalg.pinv(L,hermitian=True)
        assert abs(G@np.ones(N)).max()<1e-10
        for k in (1,3):
            r=np.cos(2*np.pi*k*np.arange(N)/N)
            y=G@r
            assert abs(L@y-r).max()<1e-10
            assert abs(y-r/(4*N*N*np.sin(np.pi*k/N)**2)).max()<1e-10
            print('grid',N,k,'relerr',np.linalg.norm(y*(2*np.pi*k)**2-r)/np.linalg.norm(r))
    for w in [-1,0,1]:
        for b in [0,1,2,3,4]:
            def energy(r):
                return total(r,w*r,b=b) if b else r-.02*(1+2*w)*r*r
            z=np.r_[np.arange(1001),1e4,1e6,1e8]
            if b==3:assert np.all(energy(z)>=z/3)
            print('tower',w,b,'E1 E1000 limitProxy logZ',energy(1.),energy(1000.),energy(1e8)/1e8,
                 *[logsumexp(-energy(np.arange(n+1,dtype=float))) for n in (16,64,256,1024)])
    for r in [1,5,10]:
        for b in [3,4]:
            z=.04*r;y=z/(1+b*z)
            x=-y+z/(1+b*z)**2
            h=1e-4
            assert abs((total(r+h,-r,b=b)-total(r-h,-r,b=b))/(2*h)-1-x)<1e-9
            assert abs((total(r,-r+h,b=b)-total(r,-r-h,b=b))/(2*h)+y)<1e-9
            print('tension',r,b,'clock',x,'ruler',y,'x/y2',x/y**2)
