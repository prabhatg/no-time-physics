"""Free stress vertices and U(1) exchange amplitudes. Time is index 3."""
import numpy as np
from itertools import combinations,permutations
from math import pi
h=.25;m=.1;beta=2.
def q(p):return 2*np.sin(p/2)
def f(p):return 1-q(p)**2/6
def K(p,im):return m*m+h*(6*(1-np.prod(f(p))) if im else q(p)@q(p))
def on(v,im):
    a=K(v,im)/(h*(f(v).prod() if im else 1))
    return np.r_[v,2j*np.arcsinh(np.sqrt(a)/2)]
def charge(a,b,im):
    j=2*h*np.sin((a+b)/2)
    if im:
        cc=np.zeros(4,complex)
        u,v=f(a),f(b)
        for perm in permutations(range(4)):
            for i,k in enumerate(perm):
                cc[k]+=u[list(perm[:i])].prod()*v[list(perm[i+1:])].prod()/24
        j=j*cc
    return j
def vertex(a,b,im):
    j=charge(a,b,im)
    Q=q(b-a)
    dh=K(b,im)-K(a,im)
    assert abs(Q@j-dh)<1e-9
    T=np.outer(j,j)/(2*h)-np.eye(4)*(K(a,im)+K(b,im))/2
    assert np.linalg.norm(T@Q-(j*dh/(2*h)-Q*(K(a,im)+K(b,im))/2))<1e-9
    return j
def photon(Q,im):
    M=np.zeros((4,4),complex)
    for i,j in combinations(range(4),2):
        k,l=set(range(4))-{i,j}
        u,v=Q[k]**2,Q[l]**2
        w=1-(u+v)/12+u*v/48 if im else 1
        x=np.zeros(4,complex)
        x[i]=Q[j];x[j]=-Q[i]
        M+=beta*w*np.outer(x,x)
    assert np.linalg.norm(M@Q)<1e-9
    return M
def exchange(a,b,c,d,im):
    u,v=vertex(a,c,im),vertex(b,d,im)
    Q=q(c-a)
    assert max(abs(u@Q),abs(v@Q))<1e-9
    M=photon(Q,im)
    A=[u@np.linalg.solve(M+t*np.outer(Q,Q),v) for t in (1.,3.)]
    assert abs(A[0]-A[1])<1e-9 and abs(A[0].imag)<1e-9
    return A[0].real
if __name__=='__main__':
    rng=np.random.default_rng(186)
    for im in [False,True]:
        for a,b in rng.normal(size=(100,2,4)):vertex(a,b,im)
        print('improved',im,'r E1 E2 direct crossed sum dPx dPx/Px dPy dPt/i')
        for r in pi/np.array([4,8,16,32,64,128]):
            P=np.array([on(v,im) for v in r*np.array([[2,1,0],[0,1,0],[1,2,0],[1,0,0]])])
            assert np.max(abs(P[0]+P[1]-P[2]-P[3]))<1e-12
            assert max(abs(K(p,im)) for p in P)<1e-12
            a,b,c,d=P
            x,y=exchange(a,b,c,d,im),exchange(a,b,d,c,im)
            J=np.array([charge(p,p,im)/(2*h) for p in P])
            miss=np.array([1,1,-1,-1])@J
            print(*('%.10g'%(s if abs(s)>1e-13 else 0) for s in [r,a[3].imag,b[3].imag,x,y,x+y,
                miss[0].real,miss[0].real/J[0,0].real,miss[1].real,miss[3].imag]))
            assert abs(miss[0])>1e-10 and abs(x+y)>1e-9
