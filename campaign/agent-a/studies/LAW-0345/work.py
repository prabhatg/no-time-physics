import numpy as np
from numpy.linalg import norm,solve,eigh
from scipy.integrate import quad_vec
from math import comb,factorial,exp,pi
def weight(w):
    return abs((1-np.exp(2*(1j*w-1)))/(1-1j*w))**8
def pulse(t,j):
    # The 4-fold box convolution is a cubic spline multiplied by exp(-t).
    return exp(-t)*sum((-1)**i*comb(4,i)*sum(comb(j,l)*(-1)**(j-l)*(t-2*i)**(3-l)/factorial(3-l)
        for l in range(j+1)) for i in range(5) if t>=2*i)
def rel(a,b):
    return norm(a-b)/norm(b)
Q=np.linalg.qr(np.random.default_rng(345).normal(size=(3,3)))[0]
w=np.array([.5,1.,2.,4.])
Z=weight(w)
U=np.vstack([np.eye(3),np.zeros(3)])
drives=[*np.eye(3),*((np.eye(3)[i]+np.eye(3)[j])/np.sqrt(2) for i,j in [(0,1),(1,2),(0,2)])]
def works(P,j):
    amp=quad_vec(lambda t:pulse(t,j)*np.exp(1j*w*(8-t)),0,8,points=[2,4,6],epsabs=1e-13)[0]
    readings=[norm(amp*(P@v))**2/2 for v in drives]
    assert norm(amp*(P@np.zeros(3)))==0
    A=np.diag(2*np.array(readings[:3]))
    for (i,l),e in zip([(0,1),(1,2),(0,2)],readings[3:]):
        A[i,l]=A[l,i]=2*e-(A[i,i]+A[l,l])/2
    return A,max(readings),sum(readings)
print('angle defect passes errors_j3_G4_X all_pass integral_max_error max_work total_work')
with open('work.dat','w') as f:
    print('angle j row m1 m2 m3',file=f)
    for angle in [0,.001,.1,.5]:
        P=U@Q
        P[[2,3]]=np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])@P[[2,3]]
        def exact(weight):
            return P.T@(weight[:,None]*P)
        readings=[works(P,j) for j in range(4)]
        A,B,C,D=[v[0] for v in readings]
        err=0
        for j,(mat,_,_) in enumerate(readings):
            err=max(err,rel(mat,exact(Z*w**(2*j))))
            for i,row in enumerate(mat):
                print(angle,j,i,*['%.14g'%v for v in row],file=f)
        assert err<1e-8
        K=solve(A,B)
        defect=rel(B@K,C)
        lam,V=eigh((K+K.T)/2)
        nu=np.sqrt(lam)
        G=V@np.diag(np.sin(4*nu)/nu)@V.T
        X=V@np.diag(.5/nu)@V.T
        errors=[rel(C@K,D),rel(G,exact(np.sin(4*w)/w)),rel(X,exact(.5/w))]
        print(angle,'%.10g'%defect,defect<1e-6,*['%.10g'%v for v in errors],max(errors)<.01,
              '%.3g'%err,'%.10g'%max(v[1] for v in readings),'%.10g'%sum(v[2] for v in readings))
print('rival freq work_deviation pass X_change Y_change')
for k in (2,4,6,8,10):
    for freq in (10.**(-k),10.**k):
        delta=max(abs(1e-8*(weight(freq)*freq**(2*j)/weight(1)-1)) for j in range(3))
        print('%.0e %.7g'%(freq,delta),delta<1e-6,'%.7g %.7g'%(1e-8*(1/freq-1),1e-8*(freq-1)))
with open('filter.dat','w') as f:
    print('J cutoff omega X_err Y_err',file=f)
    print('J cutoff max_time errors_X_Y passes_X_Y bound')
    for J in [12,20,28]:
        s=np.exp(np.arange(-J,J+1)*.5)
        omega=np.logspace(-2,2,121)[:,None]
        for cutoff in (14,4):
            factor=abs(1-np.exp(-cutoff+1j*omega*cutoff/s))**2
            # low drive s exp(-st), high drive has compensating terminal kick
            low=factor*s*s/(omega**2+s**2)
            high=factor*omega**2/(omega**2+s**2)
            ex=(low/s).sum(axis=1)/pi*omega[:,0]-1
            ey=(high*s).sum(axis=1)/pi/omega[:,0]-1
            for a,b,c in zip(omega[:,0],ex,ey):
                print(J,cutoff,'%.12g %.12g %.12g'%(a,b,c),file=f)
            e1,e2=abs(ex).max(),abs(ey).max()
            q=exp(-2*pi**2)
            alias=4*q/(1-q)
            trunc=(100+.01)*exp(-J*.5)/(pi*(exp(.5)-1))
            bound=alias+trunc+(1+alias)*(2*exp(-cutoff)+exp(-2*cutoff))
            assert max(e1,e2)<bound
            print(J,cutoff,'%.8g %.8g %.8g'%(cutoff/min(s),e1,e2),sum(abs(ex)<.01),sum(abs(ey)<.01),'%.8g'%bound)
