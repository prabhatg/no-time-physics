"""One low charged branch, two realizations. Bare matter; static vacuum."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from math import pi,sqrt,sin,cos
from itertools import product
alpha=1/137.035999206
t=.5
I=np.eye(2)
x=np.array([[0,1],[1,0]])
y=np.array([[0,-1j],[1j,0]])
z=np.diag([1.,-1.])
beta=np.kron(z,I)
al=[np.kron(x,j) for j in (x,y,z)]
G=np.kron(y,I)
T=np.eye(4)
def terms(p):
    return [G]*3+[a*sin(k)-G*cos(k) for a,k in zip(al,p)]
def Q(p):
    return sum(terms(p))
for p in product([0,.35,pi],repeat=3):
    for u in terms(p): assert np.allclose(u@u,T)
    q=Q(p)
    val=sum(sin(k)**2 for k in p)+sum(1-cos(k) for k in p)**2
    assert np.allclose(q@q,val*T) and ((val==0)==(p==(0,0,0)))
def Bstats(r):
    B=np.diag([t,1,1,1,1])
    for i in range(3): B[i,i+1]=B[i+1,i]=-r
    S=np.zeros_like(B)
    S[3,4]=S[4,3]=S[4,4]=1.
    b,V=np.linalg.eigh(B)
    v=V[:,0]
    currents=r*V.T@S@v
    h=sum(currents**2/(b[0]+b))
    assert abs(currents[0])<1e-16 and abs(h-r*r*v[3]**2/(b[0]+1))<1e-19
    c2=2*b[0]*h
    # axial gap comparison using the doubled spectrum with |Q|=2 sin(p/2)
    def gap(w):
        R=2*r*sin(w/2)*S
        H=np.block([[B,R],[R,-B]])
        return np.linalg.eigvalsh(H)[5]
    assert abs(gap(.5)-b[0]-4*h*sin(.25)**2)<1.e-14+.03*4*h*sin(.25)**2
    photon=4*pi*alpha*1.75*r**4
    print('B',r,'rest %.10f threshold-current 0 heavy-current %.10g h %.10g c2/r8 %.9f photon %.8g eta %.8g max/rest %.8g'%(b[0],abs(r*v[3]),h,c2/r**8,photon,photon**2/c2,2*sqrt(3)*photon/b[0]))
    print("B axial edge bandwidth %.8g"%(gap(pi)-b[0]))
    return h
def red(E,r):
    sigma=f=ds=0
    for s in (-1,1):
        a=E-s
        den=a*(a*a-2*r*r)
        sigma+=12*r*r*(a*a-r*r)/den
        f+=2*r**4*s/den
        ds-=12*r*r*((a*a-r*r)**2+(a*r)**2+r**4)/den**2
    return sigma,f,ds
def full(r,moved=False):
    # Explicit 148x148 independent Hamiltonian and current
    mat=np.zeros((37,4,37,4),complex)
    J=np.zeros_like(mat)
    mat[0,:,0,:]=t*beta
    i=1
    for s in (-1,1):
        for j,u in enumerate(terms((0,0,0))):
            for k in range(i,i+3): mat[k,:,k,:]=s*T
            for k,l in [(0,i),(i,i+1),(i+1,i+2)]:
                mat[k,:,l,:]=mat[l,:,k,:]=r*T
            mat[0,:,i+2,:]=mat[i+2,:,0,:]=r*s*u
            if j==3: J[0,:,i+2,:]=J[i+2,:,0,:]=r*s*al[0]
            if moved:
                mat[i,:,i+1,:]=mat[i+1,:,i,:]=r*u
                mat[0,:,i+2,:]=mat[i+2,:,0,:]=r*s*T
                if j==3:
                    J[0,:,i+2,:]=J[i+2,:,0,:]=0
                    J[i,:,i+1,:]=J[i+1,:,i,:]=r*al[0]
            i+=3
    J=J.reshape(148,148)
    E,V=np.linalg.eigh(mat.reshape(148,148))
    assert E[71]<-.75 and E[76]>.75 and np.max(abs(E+E[::-1]))<1e-12
    pos=V[:,74:76]
    neg=V[:,72:74]
    L=pos.conj().T@J@neg
    j=np.linalg.svd(L,compute_uv=False)
    assert abs(j[0]-j[1])<1e-13
    H=V.conj().T@J@pos
    w=np.sum(abs(H)**2,axis=1)/2
    a=E[74]-E
    w[74:76]=0
    a[74:76]=1.
    d2=np.zeros_like(J)
    for s,i in [(-1,12),(1,30)]:
        d2[0:4,i*4:i*4+4]=d2[i*4:i*4+4,0:4]=r*s*G
    if moved:
        d2*=0
        for i in [10,28]:
            d2[i*4:i*4+4,i*4+4:i*4+8]=d2[i*4+4:i*4+8,i*4:i*4+4]=r*G
    bare=np.trace(pos.conj().T@d2@pos).real/4
    h=bare+sum(w/a)
    return E[74],np.linalg.norm(pos[:4])**2/2,j.mean(),h,abs(bare)+sum(abs(w/a))
def Cstats(r):
    b=brentq(lambda e:e-red(e,r)[0]-t,0,t,xtol=1e-15)
    sigma,f,ds=red(b,r)
    Z=1/(1-ds)
    c2=b*Z*f*f/t
    F=Z*t/b
    E,w,j,h,budget=full(r)
    assert abs(E-b)+abs(w-Z)+abs(j-Z*abs(f))<1e-12
    assert abs(h-c2/(2*b))<5e-15
    def weight(omega):
        s,F,_=red(1j*omega,r)
        return ((F/r**4)**2/((omega+1j*s)**2+t**2)).real
    coef=quad(lambda a:weight(a)**2/pi,0,np.inf,epsabs=1e-10)[0]
    K=coef*r**16
    photon=4*pi*alpha*K
    print('C',r,'gap %.10f Z %.10f j %.10g c2/r8 %.9f cancellation %.9g'%(b,Z,j,c2/r**8,budget/(c2/(2*b))))
    print('C K4term/r16 %.10g eta %.9g max/rest %.9g hyperfine %.10g'%(coef,photon**2/c2,2*sqrt(3)*photon/b,1/3+F/4))
    print("C F %.10g"%F)
    print('C conditional mid/origin %.9g normalized hyperfine loss %.8g'%((1-Z)/Z,(1-F)/4))
    # Control: change input t, leaving the hidden network and M fixed.
    def change(x):
        return brentq(lambda e:e-red(e,r)[0]-t*np.exp(x),0,.6,xtol=1.e-15)
    step=1.e-5
    slope=np.log(change(step)/change(-step))/(2*step)
    def deficit(m):return 2*b*b*(1-b/t)/(m*m-b*b)
    l,u=deficit(1+sqrt(2)*r),deficit(1-sqrt(2)*r)
    assert l<=1/F-1<=u and abs(slope-F)<2.e-9
    print('log-slope %.10f deficit bracket %.8g %.8g %.8g'%(slope,l,1/F-1,u))
    E1,w1,j1,h1,_=full(r,True)
    assert abs(E1-b)+abs(w1-Z)<1.e-12 and abs(h-h1)<1.e-14
    print('moved F %.9g Jratio %.9g'%(j1*j1/c2,j1/j))
    return F
if __name__=='__main__':
    for r in (.01,.025,.05):
        Bstats(r)
        Cstats(r)
    print('C limiting integral %.10g'%quad(lambda w:((4*(3*w*w-1)/(1+w*w)**3)**2/(w*w+t*t))**2/pi,0,np.inf)[0])
