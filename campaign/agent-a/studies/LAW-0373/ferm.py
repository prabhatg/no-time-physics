"""Spin trace and finite three-body rates in parent mass units."""
import numpy as np
from numpy.polynomial.legendre import leggauss

I = np.eye(4)
T = np.diag([1.,1.,-1.,-1.])
X = np.array([[0,0,0,1],[0,0,1,0],[0,-1,0,0],[-1,0,0,0.]])
Z = np.array([[0,0,1,0],[0,0,0,-1],[-1,0,0,0],[0,1,0,0.]])
P = np.array([1.,0.,0.])
def sq(x):
    return x[0]**2-x[1:]@x[1:]
def sl(x):
    return x[0]*T-x[1]*X-x[2]*Z
def phase(s,x):
    ep,eq=x*(1+s)/2,(1-s)/2
    c=1-(2*ep+2*eq-1)/(2*ep*eq)
    assert abs(c)<1
    p=ep*np.array([1.,0.,1.])
    q=eq*np.array([1.,np.sqrt(1-c*c),c])
    k=P-p-q
    assert k[0]>0 and max(abs(sq(r)) for r in [p,q,k])<1e-14
    return p,q,k
def vertex(a,b,z):
    return T*(a[0]+b[0])+z*sl(a+b)/2
def matrix(p,q,k,z=1,d=0,contact=True):
    r,h=p+k,q+k
    # Incoming antifermion propagates momentum -h.
    left=(vertex(p,r,z)+1j*d*k[0]*T)@sl(r)/sq(r)
    right=sl(-h)@(vertex(-h,-q,z)+1j*d*k[0]*T)/sq(h)
    parent=(4*P[0]*(P[0]-k[0])-2)/(sq(P-k)-1)
    return left+right+I*(parent+(-1-z if contact else 0))
def trace(p,q,A):
    return np.trace(sl(p)@A@sl(q)@T@A.conj().T@T).real/2
def density(s,t,d=0):
    F=(2+s-t)/(2*s)+(2+t-s)/(2*t)+1-2/(s+t)
    J=d*(s+t)/2*(1/s-1/t)
    return (1-s-t)*(F*F+J*J)
print('s x scaled_density leading relative_shift')
for s in (.1,.01,.001,.0001):
    for x in (.25,.5,.75):
        t=1-x*(1+s)
        p,q,k=phase(s,x)
        assert abs(sq(p+k)-s)<1e-14 and abs(sq(q+k)-t)<1e-14
        for d in [0,1]:
            target=density(s,t,d)
            for u,v in [(p,q),(q,p)]:
                base=matrix(u,v,k,d=d)
                assert abs(trace(u,v,base)/target-1)<1e-8
                for z in [-2,0,3]:
                    # Test every external spin by projection onto both massless legs.
                    diff=sl(u)@(matrix(u,v,k,z,d)-base)@sl(v)
                    assert np.max(np.abs(diff))<1e-8
        H=16*s*s*(1+s)*trace(p,q,matrix(p,q,k))
        expected=4*x*(1+x)**2
        print(s,x,'%.8f %.8f %.8f'%(H,expected,H/expected-1))
        if s==.1 and x==.5:
            wrong=trace(p,q,matrix(p,q,k,0,0,False))
            print('contact omitted, ratio %.9f'%(wrong/density(s,t)))
            assert abs(wrong/density(s,t)-1)>.01

def windows(delta,lo,hi,n,reciprocal):
    y,w=leggauss(n)
    x=(hi+lo)/2+(hi-lo)*y/2
    if reciprocal:
        s=4*delta/(3+y[:,None])
        jac=4*delta/(3+y[:,None])**2
    else:
        s=delta*(3+y[:,None])/2
        jac=delta/2
    t=1-x*(1+s)
    assert np.min(t)>0 and np.min(1-s-t)>0
    def integ(f):
        return w@(jac*(1+s)*f)@w*(hi-lo)/2
    def B(x):return x*x/2+2*x**3/3+x**4/4
    leading=(B(hi)-B(lo))/(8*delta)
    full=integ(density(s,t))
    parent=integ((1-s-t)*(2-2/(s+t))**2)
    other=integ(density(s,t,1))
    return np.array([full,full/leading,parent/leading,other/full])
print('delta xlo xhi rate_over_Gamma0G full/leading parent/leading gradient/full')
for delta in [.01,.001,.0001]:
    hits=0
    for lo,hi in [(.25,.375),(.375,.625),(.625,.75)]:
        a=windows(delta,lo,hi,16,False)
        b=windows(delta,lo,hi,32,True)
        assert max(abs(a/b-1))<1e-9
        print(delta,lo,hi,'%.8f %.9f %.8e %.9f'%tuple(b))
        hits+=int(abs(b[1]-1)>.01)
        if delta==.0001:
            assert b[2]<1e-5
            if lo==.25:assert b[3]>1.10
    if delta==.01:assert hits>=1
    if delta==.0001:assert hits==0
print('all checks passed')
