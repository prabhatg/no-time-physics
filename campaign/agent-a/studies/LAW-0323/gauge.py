"""Measure the tagged edge and integrate uniform Z2 link signs independently."""
from grow import *
from itertools import product
import sympy as sy
from scipy.linalg import block_diag
from flint import arb,ctx
ctx.prec=160
ten=[(8,4,2,9,7,6,0,5,3,1),(6,4,9,1,8,7,5,3,0,2)]
seven=[(3,2,6,5,0,4,1),(3,6,1,5,0,4,2)]
z=sy.symbols('z')
def links(p):
    C=adj(p);assert (C@C==0).all()
    return C[C.sum(1)>0][:,C.sum(0)>0]
def poly(M):
    A=sy.Matrix(M);return sy.Poly((sy.eye(A.rows)+z*A*A.T).det(method='berkowitz'),z)
def phase(M):
    a,b=map(lambda i:np.where(M.sum(1)==i)[0][0],(4,5))
    q=int(M[a]@M[b])
    j=np.where((M.sum(0)==2)&(M[a]*M[b]==1))[0][0]
    tag=M.copy();tag[a,j]=-1
    # single edge enters each squared minor at most linearly in cos angle
    effect=(poly(tag)-poly(M)).as_expr()/4
    print('common receivers, I+ I-, slope',q,(9+2*q)/8,(9-2*q)/8,effect)
    H=lambda J:np.linalg.det(np.eye(len(J))+.25*J@J.conj().T).real
    for theta in (0,np.pi/2,np.pi):
        def rot(t):
            J=M.astype(complex);J[a,j]=np.exp(1j*t)
            return J
        J=rot(theta)
        # independent endpoint rephasings
        G=np.exp(.37j*np.arange(4))[:,None]*J*np.exp(-.71j*np.arange(6))
        assert abs(H(G)-H(J))<1e-10
        fund=H(block_diag(J,J.conj()))
        adjoint=H(block_diag(M,rot(2*theta),rot(-2*theta)))
        assert abs(fund-H(J)**2)<1e-9
        assert abs(H(J)-H(M)-(2-2*np.cos(theta))*float(effect.subs(z,.25)))<1e-10
        print('angle/pi survival U1 SU2f SU2a',fmt([theta/np.pi,1/H(J),1/fund,1/adjoint]))
    return effect
def average(M):
    # Independent enumeration via exact integer Gram matrices, grouped by traces
    i,j=np.nonzero(M)
    X=np.zeros((8192,4,6),dtype=np.int64)
    X[:,i,j]=1-2*((np.arange(8192)[:,None]>>np.arange(13))&1)
    B=X@X.transpose(0,2,1)
    def tr(T):return np.trace(T,axis1=1,axis2=2)
    C=B@B;t=tr(B);u=tr(C);v=tr(B@C);w=tr(C@C)
    # Newton identities through degree four.
    q=np.c_[np.ones_like(t),t,(t*t-u)//2,(t**3-3*t*u+2*v)//6,
             (t**4-6*t*t*u+3*u**2+8*t*v-6*w)//24]
    N=sy.Poly(0,z);D=sy.Poly(1,z)
    for row in sorted(Counter(map(tuple,q))):
        c=int(((q==row).all(1)).sum())
        assert c%512==0 and min(row)>=0
        P=sy.Poly(sum(int(x)*z**k for k,x in enumerate(row)),z)
        idx=np.where((q==row).all(1))[0][0]
        assert P==poly(X[idx])
        N=N*P+D*(c//512);D=D*P
    avg=N.eval(sy.Rational(1,4))/(16*D.eval(sy.Rational(1,4)))
    print('average',len(Counter(map(tuple,q))),avg,float(avg))
    return N,D,avg
if __name__=='__main__':
    for ps in [seven,ten]:
        assert signature(adj(ps[0]))==signature(adj(ps[1]))
        for p in ps:print('neutral',*p,poly(links(p)).as_expr())
    A,B=map(links,ten)
    assert poly(A)==poly(B)
    aa,bb=phase(A),phase(B)
    assert all(u>0 for u in sy.Poly(aa-bb,z).coeffs())
    a,b,u=average(A);c,d,v=average(B)
    diff=a*d-b*c
    assert min(diff.coeffs())>0 and u>v
    print('difference cross polynomial powers and min coeff',diff.terms()[-1][0][0],diff.degree(),min(diff.coeffs()))
    print('all coefficients ascending',*reversed(diff.all_coeffs()))
    def num(q):return arb(int(q.p))/int(q.q)
    prob=num(u)/(num(u)+num(v))
    assert prob>arb(1)/2
    print('A conditional on Z2 survival',prob.str(14))
