"""Five-parameter harmonic star. Positions and displacements in units h=a/4."""
import numpy as np
from math import pi,sqrt
from scipy.linalg import eigh
from itertools import product
def out(t,*xs):print(t,*('%.10g'%x for x in xs))
h=5.658e-10/4; rho=5323.; cl=299792458.; v=.001
C11,C12,C44=126.,44.,67.7
G=9.02e12
E=rho*(h*2*pi*G)**2/4e9
zeta=.54
Delta=E*zeta**2
T=np.array([s for s in product([-1,1],repeat=3) if np.prod(s)>0],float)
def strain(A):
    return np.array([A[0,0],A[1,1],A[2,2],A[1,2]+A[2,1],A[2,0]+A[0,2],A[0,1]+A[1,0]])
C=np.diag([C11]*3+[C44]*3+[E]*3)
C[:3,:3]+=(1-np.eye(3))*C12
def decompose(d,sign):
    e=strain(d.T@(T*sign)/4)
    return np.r_[e,d.mean(axis=0)+sign*zeta*e[3:]]
def matrix(q):
    K=np.zeros((6,6),complex)
    D=np.zeros(6,complex)
    for a,s in enumerate([1,-1]):
        phase=np.exp(1j*s*T@q)
        R=np.array([decompose(phase[:,None]*w[1-a]-w[a],s) for w in np.eye(6).reshape(6,2,3)]).T
        K+=R.conj().T@C@R
        D+=(C11+2*C12)*R[:3].sum(axis=0)
    return K,D
if __name__=='__main__':
    I=np.eye(3)
    out('E Delta C44_clamped',E,Delta,C44+Delta)
    for S in [I,np.array([[0,0,0],[0,0,1],[0,0,0.]]),np.array([[0,1,0],[-1,0,0],[0,0,0.]])]:
        a=decompose(T@S.T-zeta*strain(S)[3:],1)
        assert max(abs(a[:6]-strain(S)))<1e-14 and np.linalg.norm(a[6:])<1e-14
        out('calibration energy twice',a@C@a)
    K,D=matrix(np.zeros(3))
    assert np.linalg.norm(D)<1e-13 and np.allclose(np.linalg.eigvalsh(K),[0]*3+[4*E]*3)
    for name,q,target in [('X',[pi/2,0,0],[2.385]*2+[7.14]*2+[8.17]*2),('L',[pi/4]*3,[1.87]*2+[6.63,7.27]+[8.55]*2)]:
        K,D=matrix(np.array(q))
        pred=np.sqrt(np.linalg.eigvalsh(K)/rho*1e9)/(2*pi*h*1e12)
        out(name+' THz',*pred)
        err=abs(pred/target-1)
        out(name+' max_relative pass',max(err),int(max(err)<=.05))
    minimum=1.e6
    for q in product(np.linspace(.01,pi/2,7), repeat=3):
        if min(q)==pi/2: # G=(111), equivalent to the translational origin
            assert np.max(abs(np.linalg.eigvalsh(matrix(np.array(q))[0])[:3]))<1e-10
            continue
        minimum=min(minimum,np.linalg.eigvalsh(matrix(np.array(q))[0])[0])
    assert minimum>0
    out('grid min',minimum)
    C0=np.zeros((3,3))
    for k in [(1,0,0),(1,1,0),(1,1,1),(1,2,3)]:
        n=np.array(k)/np.linalg.norm(k)
        scale=.0002
        K,_=matrix(scale*n)
        speeds=np.sqrt(np.linalg.eigvalsh(K)[:3]*1e9/rho)/scale
        expected=np.linalg.eigvalsh(C44*I+(C12+C44)*np.outer(n,n)+(C11-C12-2*C44)*np.diag(n*n))
        assert max(abs(speeds/np.sqrt(expected*1e9/rho)-1))<1.e-6
        out('speeds '+str(k),*speeds)
        q=2*pi*G*h/cl*v*n
        K,D=matrix(q)
        ev,U=eigh(K)
        # f sampled at each star. D=elastic contribution. mass lapse force is i q times rest energy.
        L=1j*np.tile(q,2)*rho*cl**2*1e-9
        def budget(F):return np.sum(abs(F.conj()@U[:,3:])**2/ev[3:])/2
        # D u is Fourier trace of stress at q; D.conj() is force vector for a +q tone
        actual=budget(L+D.conj())/(Delta*v**4)
        goal=2*(1-sum(n**4))
        out('direction '+str(k)+' elastic mass combined predicted',budget(D.conj())/(Delta*v**4),budget(L)/(Delta*v**4),actual,goal)
        assert abs(actual-goal)<1.e-5
    m=G*4.135667696e-15
    strength=4/5*Delta*1.e9/rho*v**4
    out('m_meV tilt m2/s2 tuned integrated comparison',m*1e3,strength,.0050760736731*strength/(5000**2)*(.02/m)**2)
