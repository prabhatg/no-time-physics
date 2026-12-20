"""Independent adaptive flight and a piecewise unitary ambiguity."""
import numpy as np
from scipy.integrate import quad_vec
from scipy.stats import binom
from itertools import product
m,M=.0656413936337,1.25114250128
a=np.array([0.,(2*m)**2,(m+M)**2])
l,r=1.98**2,2.02**2
z=np.array([4.,5,6,7,8,5,8,7,6,5,4,7])**2
h=np.array([1.,-2,3,-4,5,-6])
v=np.r_[np.eye(6)[0],np.eye(6)[0]-2*h/(h@h)]/np.sqrt(2)
def flight(s,g0):
    # Linear real semicircle shift plus the exact neutral divided difference.
    g=g0*np.sqrt((s-a)*(12-s)/((4-a)*8))
    det=(4-s)*(1+.01*np.sum(z*v*v/((z-4)*(z-s)))-sum(g0/np.sqrt((4-a)*8)))
    u=np.sqrt(g/sum(g))
    # Eigenphase of a rank-one scatterer. Two orthogonal modes transmit trivially.
    w=np.eye(3)+((det+1j*sum(g))/(det-1j*sum(g))-1)*np.outer(u,u)
    assert np.linalg.norm(w.conj().T@w-np.eye(3))<1.e-12
    return (abs(w)**2).ravel()
def average(g,tol):
    A,err=quad_vec(flight,l,r,epsabs=tol*(r-l),epsrel=0,points=[4.],args=(g,))
    return A.reshape(3,3)/(r-l),err/(r-l)
def branches(A):
    p,q,r=1-A.diagonal()
    b=(p+r-q)/(2*p)
    assert abs(b-A[2,0]/(1-A[0,0]))<1.e-10
    return b
def circ(A):
    # Columns denote input. Cyclic permutation and its transpose reverse the loop.
    x,y,z=A[2,0],A[1,0],A[2,1]
    t=min(x,y,z)
    weights=np.array([1-x-y-z+t,x-t,y-t,z-t,2*t])
    assert weights.min()>-1.e-11 and abs(weights.sum()-1)<1.e-12
    perm=[[0,1,2],[2,1,0],[1,0,2],[0,2,1],[2,0,1]]
    C=sum(w*np.eye(3)[:,p] for w,p in zip(weights,perm))
    assert np.max(abs((C+C.T)/2-A))<1.e-11
    return C[0,2]/(1-C[0,0]),C[2,0]/(1-C[0,0])
def outer(d):
    # Any physical input may leak independently up to 0.003.
    v=[]
    for gain in [.98,1.02]:
        for err in product([-.002,.002],repeat=3):
            for leak in product([0,.003],repeat=3):
                p,q,r=(d-err)/gain-leak
                assert p>0
                v.append((p+r-q)/(2*p))
    return max(0,min(v)),min(1,max(v))
for k in [1,.1,4]:
    for ctrl in [False,True]:
        g0=k*np.array([.04,.00944,.03056] if ctrl else [.04,.022,.018])
        A,e=average(g0,1.e-11)
        B,_=average(g0,1.e-8)
        assert np.max(abs(A-B))<1.e-10 and e<1.e-10
        d=1-A.diagonal()
        bounds=outer(d)
        print(k,'ctrl' if ctrl else 'ref','dP dL dM fraction outer-low high circulating-low high',
              *(f'{x:.10f}' for x in [*d,branches(A),*bounds,*circ(A)]))
        if k==1 and not ctrl:
            print('piece widths identity PM PL LM cycle',*(f'{x:.10f}' for x in [
                1-d.sum()/2+A[1,2],A[0,2]-A[1,2],A[0,1]-A[1,2],0,2*A[1,2]]))
            def adjust(b,k): return b*k/(1-b+b*k)
            null=.02+.98*adjust(bounds[1],1.1)
            alt=.98*adjust(.76404,.9)
            for n in [20,50,100,200,500]:
                threshold=next(i for i in range(n+2) if binom.sf(i-1,n,null)<=.05)
                print(n,threshold,'size power',*(f'{binom.sf(threshold-1,n,p):.9f}' for p in [null,alt]))
C,_=average(np.array([.04,.022,.018]),1.e-11)
p,q,r=1-C.diagonal()
lower=1-(q+.002)/(p-.002-1.02*.003)
upper=(r+.002)/(p-.002-1.02*.003)
print('general row-capacity bound with errors and leakage',f'{lower:.10f}',f'{upper:.10f}')
assert upper < .76404
s=np.sqrt(C.diagonal())
cos=(s.sum()-1)/2
u=np.sqrt((s-cos)/(1-cos))
i,j,k=u
cross=np.array([[0,-k,j],[k,0,-i],[-j,i,0]])
R=cos*np.eye(3)+(1-cos)*np.outer(u,u)+np.sqrt(1-cos**2)*cross
assert np.max(abs(R@R.T-np.eye(3)))<1.e-10
assert np.max(abs(R.diagonal()**2-C.diagonal()))<1.e-10
print('constant orthogonal rotation, transpose fractions',f'{R[2,0]**2/p:.10f}',f'{R[0,2]**2/p:.10f}')
