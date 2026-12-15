import sympy as S
import numpy as np
import z3 as z
from itertools import product
q=S.Matrix(S.symbols('q0:4'))
a=S.Matrix(S.symbols('a0:4'))
H=S.Matrix(4,4,lambda i,j:S.Symbol('h%d%d'%(min(i,j),max(i,j))))
def op(h):
    return q.dot(q)*(h-S.eye(4)*h.trace())-(h*q)*q.T-q*(h*q).T+q*q.T*h.trace()+S.eye(4)*q.dot(h*q)
D=q*a.T+a*q.T
assert op(D).expand()==S.zeros(4)
assert (op(H)*q).expand()==S.zeros(4,1)
print('symbolic operator and source Ward identities')
# For every momentum on an even torus measure the rank and a full pure-gauge basis.
def calc(Q,V):
    h=Q*0
    m=np.eye(4)
    def K(h):
        return Q@Q*(h-m*h.trace())-np.outer(h@Q,Q)-np.outer(Q,h@Q)+np.outer(Q,Q)*h.trace()+m*(Q@h@Q)
    cols=np.column_stack([K(m[i:i+1].T@m[j:j+1]+m[j:j+1].T@m[i:i+1]).ravel() for i in range(4) for j in range(i+1)])
    return np.linalg.matrix_rank(cols,tol=1e-9),max(np.linalg.norm(K(np.outer(V,v)+np.outer(v,V))) for v in m)
for name,r in [('center',1.),('staggered',.5)]:
    # q_mu = sin(r k_mu)/r. Reflection and permutation covariance.
    p=np.pi*np.array([.0,.25,.5,-.25])
    rank,mist=calc(np.sin(r*p)/r,p)
    assert mist>1e-5
    print(name,'residual using continuum gauge at test momentum','%.8f'%mist)
    ranks={0:0,6:0}
    for k in product(range(-3,3),repeat=4):
        qv=np.sin(np.array(k)*r*np.pi/3)/r
        rank,err=calc(qv,qv)
        assert err<1e-9
        ranks[rank]+=1
    print(name,'6^4 rank histogram',ranks)
    assert ranks[0]==(16 if r==1 else 1)
    for eta in [-.2,0,.2]:
        v=np.sqrt(1+eta/2)
        # Equal |k|. v below is the slope in the limit, E/k the finite step reading.
        k=np.pi/8
        ax=np.arcsinh(np.sin(r*k))/(r*k)
        mixed=np.arcsinh(v*np.sqrt(2)*np.sin(r*k/np.sqrt(2)))/(r*k)
        print('eta, axial and diagonal speeds, E/k',eta,1,'%.9f %.9f %.9f'%(v,ax,mixed))
Q,A,H,U,t,r=z.Reals('Q A H U t r')
# Q=q², A=q·a, H=trace h, U=q·h q, t=a·h q.
s=z.SolverFor('QF_NRA')
s.add(2*Q*t-2*Q*H*A-2*(Q*t+A*U)+2*H*A*Q+2*A*U!=0)
assert s.check()==z.unsat
print('Z3 metric variation',s.check())
s=z.SolverFor('QF_NRA')
s.add(r!=0,1+r/2==1)
assert s.check()==z.unsat
print('Z3 broken shear equality',s.check())
