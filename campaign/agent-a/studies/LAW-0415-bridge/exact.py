from sympy import Matrix, diag, I, im, Rational as Q, eye, zeros, expand
import z3 as z
def check(label,goal,*constraints):
    s=z.Solver()
    s.set(timeout=5000)
    s.add(*constraints)
    got=s.check()
    print(label,got)
    assert got==goal
    if got==z.sat:
        m=s.model()
        print(sorted((str(k),str(m[k])) for k in m.decls()))
        assert all(z.is_true(m.eval(c)) for c in constraints)
c,s,w,a,b,d,e,f,g,h=z.Reals('c s w a b d e f g h')
check('physical reversal fixed phases',z.unsat,c*c+s*s==1,s==-s,c!=1,c!=-1)
check('pi branch',z.sat,c==-1,s==-s,c*c+s*s==1)
check('record-only CP',z.unsat,w==-w,w!=0)
check('two CP domains same count',z.sat,a==z.RealVal(1)/2,b==1,d==-b,e==a*b,f==a*d,e!=f)
check('finite ratio',z.unsat,e==a*b*d,f==a*c*d,b*f!=c*e)
check('area identity',z.unsat,
    (a*a+b*b+c*c+d*d+e*e+f*f)**2-4*((a*e-b*d)**2+(b*f-c*e)**2+(c*d-a*f)**2)
    !=(a*a+b*b+c*c-d*d-e*e-f*f)**2+4*(a*d+b*e+c*f)**2)
check('one-edge optimum',z.unsat,a>0,b>0,a*a+b*b<2*a*b)
# A local count, then an independent CP-odd state carrying the same value.
U=diag(1,2,3)
for t in [Q(0),Q(1,2),-Q(1,2)]:
    D=Matrix([[1,1,I*t],[0,2,1],[0,0,3]])
    q=(1+I*t)/(1-I*t)
    R=(q*D).applyfunc(expand)
    assert (R*R.H-D*D.H).applyfunc(expand)==zeros(3) and (R.H*R-D.H*D).applyfunc(expand)==zeros(3)
    G=D*D.H
    assert im(G[0,1]*G[1,2]*G[2,0])==-18*t
    assert (U*D).det()==36 and (U*R).det()==36*expand(q**3)
    print('z, weak cycle, phase rival',t,-18*t,expand(q**3))
# Exact finite heavy test at a small mass. Full 4x4 Gram and inverse.
Y=Matrix([[1,1,0],[0,1,0],[0,0,2]])
B=Matrix([[1,I,1]])
F=Y.row_join(zeros(3,1)).col_join(B.row_join(Matrix([[3]])))
G=F*F.H
assert F.det()==6
assert im(G[0,1]*G[1,3]*G[3,0])==-1
x=Y*B.H
L=Y*Y.T-x*x.H/12
assert im(L[0,1]*L[1,2]*L[2,0])==-Q(1,36)
v=B*Y.inv()/3
assert G.inv()[:3,:3]==(Y.inv().T*Y.inv()+v.H*v).applyfunc(expand)==L.inv().applyfunc(expand)
print('finite cycle -1, Schur cycle -1/36, det 6, inverse identity')
# Actual 4-state diagonalization, without a decoupling approximation.
import numpy as np
m,W=np.linalg.eigh(np.array(G,dtype=complex))
V=W[:3,:3]
A=(V*m[:3])@V.conj().T
loss=1-(abs(V)**2).sum(axis=1)
assert abs((A[0,1]*A[1,2]*A[2,0]).imag)>1e-6
assert abs(loss[0]*abs(A[1,2])**2-loss[1]*abs(A[0,2])**2)<1e-13
assert np.linalg.norm((V/m[:3])@V.conj().T+np.outer(W[:3,3],W[:3,3].conj())/m[3]-np.array(L.inv(),complex))<1e-12
print('finite nonunitary test passed')
