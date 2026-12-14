"""Exact reachable dark state test and exploratory local defect certificate."""
from monitor import *

def cyclic(A,V):
    while True:
        M=V.row_join(A*V); piv=M.rref()[1]
        if len(piv)==V.cols:return V
        V=M[:,list(piv)]

for n in (2,3,4):
    H,k,X=graph(n);d=len(k);I=sp.eye(d);A=sp.Matrix(H.astype(int))
    P=sp.diag(*[int(j==1) for j in k])
    B=cyclic(A,I[:,[0,d-1]])
    v=P*A*I[:,0]; R=cyclic(P*A*P,v)
    excess=B.row_join(R).rank()-B.cols
    print('N, bright rank, issuance rank, excess',n,B.cols,R.cols,excess)
    if n<4:
        assert excess==0
        continue
    assert excess>0
    ns=A.col_join(I[[0,d-1],:]).nullspace()
    D=next(u for u in ns if u.dot((P*A*P)**3*v))
    assert A*D==sp.zeros(d,1) and D[0]==D[-1]==0
    coeff=[D.dot((P*A*P)**j*v) for j in range(4)]
    assert coeff==[0,0,0,-2]
    print('zero mode',list(D),'norm squared',D.dot(D),'overlap coefficients',coeff)
    # Independent modular rank certificate of a nonzero cyclic determinant.
    p=1009
    for b in (0,1,2,8):
        M=8*H.astype(np.int64)+np.diag([b*int(0 in x) for x in X])
        v=np.eye(d,dtype=np.int64)[:,0]; columns=[]
        for i in range(d):
            columns.append(v);v=(M@v)%p
        det=int(sp.Matrix(np.array(columns).T).det(method='domain-ge'))%p
        print('edge shift',b,'/8, det modulo',p,det)
        assert (b==0)==(det==0)
    M=8*A+sp.diag(*[int(0 in x)-int(7 in x) for x in X])
    ns=M.col_join(I[[0,d-1],:]).nullspace()
    T=P*M*P
    coeff=next(c for u in ns if (c:=[u.dot(T**j*P*M*I[:,0]) for j in range(4)])[3])
    print('opposed detuning, null dimension and scaled overlap',len(ns),coeff)
    assert len(ns)==5 and coeff[:3]==[0,0,0]
# Two-particle issue vector in (01,02,03,12,13) is (a,ib,-c,-c,-id).
# One-bit dephasing leaves half the combined 03 and 12 weight in the dark mode.
g=sp.symbols('g',positive=True)
G=sp.Matrix([[0,-1,0,0],[1,-g/2,-2,0],[0,1,-g/2,-1],[0,0,2,-g/2]])
M=sp.kronecker_product(G,sp.eye(4))+sp.kronecker_product(sp.eye(4),G)
leak=sp.factor(-g*M.inv(method='DM')[10,0])
assert leak.subs(g,1)==sp.Rational(76,873)
print('single site leak N=2',leak)
