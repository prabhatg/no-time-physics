"""Independent visible phase test. Synthetic constant slabs. Units of 0369."""
import numpy as np
from numpy import pi
from scipy.linalg import expm_frechet
from numpy.polynomial.legendre import leggauss
L=40.
D=np.diag([1.,-1.,1.,1.])
light=np.array([[1.,1.],[1.,-1.],[0.,0.],[0.,0.]])/np.sqrt(2)

def dagger(U):
    return U.conj().swapaxes(-1,-2)

def gen(w,m,k):
    w=np.atleast_1d(w)
    K=np.zeros((len(w),4,4),complex)
    Q=K.copy()
    K[:,1,2]=k
    K[:,2,1]=-k
    if m:
        K[:,3,:2]=m*np.array([.1,.05])
        K[:,:2,3]=-m*np.array([.1,.05])
        K[:,3,3]=-1j*m*m/(2*w)
        Q[:,3,3]=1j*m*m/(2*w*w)
    else:
        Q[:,:2,:2]=.5j*np.outer([.2,.1],[.2,.1])
        K+=Q*w[:,None,None]
    return L*K,L*Q

def pair(U,dU):
    A=D@U@D
    return A@U,A@dU+(D@dU@D)@U

def solve(w,m,k=1e-4):
    K,Q=gen(w,m,k)
    a,V=np.linalg.eigh(-1j*K)
    B=dagger(V)
    U=(V*np.exp(1j*a[:,None,:]))@B
    i,j=a[:,:,None],a[:,None,:]
    loewner=np.exp(.5j*(i+j))*np.sinc((i-j)/(2*pi))
    return pair(U,V@((B@Q@V)*loewner)@B)

def slope(U,dU):
    return np.trace(np.linalg.solve(U[...,:2,:2],dU[...,:2,:2]),axis1=-2,axis2=-1).imag

def decomposition(w,m):
    v=m*m/(2*w)
    c=m*np.sqrt(.05)/2
    r=np.hypot(v,2*c)
    e=2*c*c/(r*(r+v))
    de=2*v*c*c/(w*r**3)
    z=np.exp(-1j*L*r)
    dz=1j*L*v*v/(w*r)*z
    t=z-1
    P=(1+e*t)**2+.6*e*(1-e)*t*t
    Pe=2*(1+e*t)*t+.6*(1-2*e)*t*t
    Pz=2*(1+e*t)*e+1.2*e*(1-e)*t
    return np.array([2*L*v*e/w,(Pe*de/P).imag,(Pz*dz/P).imag])

def printrow(*xs):
    print(' '.join('%.8f'%x for x in xs))

for m in [30,100]:
    a=decomposition(pi,m)
    u,v=solve(pi,m,0)
    assert abs(slope(u,v)[0]-a.sum())<1e-7
    u,v=solve(pi,m)
    K,Q=gen(pi,m,1e-4)
    q,r=pair(*expm_frechet(K[0],Q[0]))
    assert abs(slope(u,v)[0]-slope(q,r))<1e-7
    s=slope(q,r)
    light_sum=np.trace(q[:,:2].conj().T@r[:,:2]).imag
    correction=np.trace((np.linalg.inv(q[:2,:2])-q[:2,:2].conj().T)@r[:2,:2]).imag
    hidden=(np.conj(q[2:,:2])*r[2:,:2]).imag.sum(axis=1)
    assert abs(light_sum+correction-sum(hidden)-s)<1e-8
    y=abs(q@light)**2
    print('M',m,'slow weight fast sum_no_gravity full full_minus_no_gravity')
    printrow(*a,a.sum(),s,s-a.sum())
    print('  light_input correction hidden_gravity hidden_heavy photon_contrast')
    printrow(light_sum,correction,*hidden,y[1,0]-y[1,1])
    if m==30:
        assert abs(a[2]-(s-2))<.01 and abs(s-a.sum())<.001
        assert abs(s-2.839014)<1e-5 and abs(y[1,0]-y[1,1]-.537191)<1e-5

def scan(m,f,n):
    lo,hi=1/(1+5*f),1/(1-5*f)
    panels=max(32,int(np.ceil(L*m*m*(hi-lo)/(6*pi))))
    node,wts=leggauss(n)
    num=np.zeros(9)
    M=np.zeros((2,2,2),complex)
    for start in range(0,panels,256):
        ix=np.arange(start,min(panels,start+256))
        y=lo+(hi-lo)/panels*(ix[:,None]+(1+node)/2)
        w=pi/y.ravel()
        wt=np.tile(wts,len(ix))*np.exp(-.5*((w/pi-1)/f)**2)/y.ravel()**2
        U,dU=solve(w,m)
        probs=abs(U@light)**2
        assert abs(probs.sum(axis=1)-1).max()<1e-10
        num+=wt@np.column_stack((np.ones_like(w),slope(U,dU),probs[:,1,:],
                                 probs[:,3,:],w,probs[:,3,:]*(m*m/(2*w[:,None]))))
        for j,Z in enumerate((U,dU)):
            M[j]+=np.einsum('i,ijk->jk',wt,Z[:,:2,:2])
    M/=num[0]
    return np.r_[num[1]/num[0],slope(*M),abs(np.linalg.det(M[0])),
                 num[2:6]/num[0],num[7:9]/num[6]]

print('mass width avg_slope slope_of_avg abs_det_avg photon+- photon-+ heavy+- heavy-+ extra_energy_ratio+- extra_energy_ratio-+')
for m in [0,30]:
    for f in [1e-5,1e-4,1e-3,.1]:
        p=scan(m,f,10)
        q=scan(m,f,16)
        assert abs(p-q).max()<1e-7
        printrow(m,f,*q)
        if m and f==1e-5:assert q[0]>2.7
        if m and f==1e-3:assert abs(q[0]-2)<.01 and abs(q[3]-q[4]-.5376)<.01
        if m and f==.1:assert max(abs(q[3]-.776925),abs(q[4]-.222267))<1e-5
