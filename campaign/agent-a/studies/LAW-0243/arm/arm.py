"""Exact finite-chain calibration, optical holdout and first-turn certificate."""
import itertools
import sympy as s
import numpy as np
from scipy.linalg import expm
from flint import arb as A, ctx
import z3 as z
ctx.prec=192
M=s.diag(3,4,3,4)
D=s.Matrix([[-1,1,0,0],[0,-1,1,0],[0,0,-1,1]])
K=12*D.T*D
V=s.Matrix.hstack(s.ones(4,1),s.Matrix([-6,-3,2,6]),s.Matrix([16,-12,-12,9]),s.Matrix([-1,2,-3,1]))
W=V.T*M*V
F=s.diag(0,2,7,12)
assert W==s.diag(14,300,2100,50) and K*V==M*V*F
launch=D.row(0).T
read=D.row(2).T
ell=s.Matrix([-1,0,0,1])
imp=[(read.dot(col)*launch.dot(col))/W[i,i] for i,col in enumerate(V.columnspace())]
assert imp==[s.Rational(x,25) for x in (0,1,-7,6)]
print('omega_squared',*F.diagonal(),'norms',*W.diagonal(),'impulse',*imp)
assert (ell.T*K.pinv()*ell)[0]==s.Rational(1,4)
for d in [20,14]:
    rows=[]
    for S,T in itertools.product([-1,1],repeat=2):
        if d==14 and S!=T:continue
        a=s.Matrix([0,1,s.Rational(S,d),s.Rational(T,4)])
        X=V*a
        bonds=D*X
        assert min(bonds)>0 and (s.ones(1,4)*M*X)[0]==0
        L=sum(bonds)
        b=[s.factor(F[j,j]*W[j,j]*a[j]**2) for j in range(1,4)]
        I=X.dot(M*X)
        assert sum(b)==X.dot(K*X)
        assert I==sum(b[i-1]/F[i,i] for i in range(1,4))
        R=(ell.T*(K-6*M).inv()*M*X)[0]/L
        assert R==(-3-7*a[2]+a[3]/3)/L
        assert R<0
        w=A(6).sqrt()*A(str(L))/1000
        # q=6. Read an external optical signal at the driving frequency.
        u=-X-6*(K-6*M).inv()*M*X
        assert u[3]-u[0]==L*(-1-6*R)
        y=w.sin()/w-1-6*A(str(R))+(1-w.cos())*A(str(u[0]/L))
        assert abs(y-(w.sin()/w+(A(str(u[3]))-A(str(u[0]))*w.cos())/A(str(L))))<A('1e-40')
        assert y>0
        print('d S T bonds L B I R6 Y',d,S,T,*bonds,L,sum(b),I,R,'%.10f'%float(y))
        rows.append((L,b,I,R,y))
    assert all(x[1:3]==rows[0][1:3] for x in rows)
    for r,t in itertools.combinations(rows,2):
        if d==14:assert t[0]==r[0]
        else:assert max(t[0],r[0])*399>min(t[0],r[0])*401
        assert max(t[4],r[4])*99>min(t[4],r[4])*101
        assert max(t[3]**2,r[3]**2)*99>min(t[3]**2,r[3]**2)*101
# Z3 verifies uniqueness or nonuniqueness under explicit equalities.
def check(tag,*constraints,expect=z.unsat):
    sol=z.SolverFor('QF_NRA')
    sol.add(*constraints)
    sol.set(timeout=6000)
    res=sol.check()
    assert res==expect
    print(tag,res)
s1,t1,s2,t2,x,u,v=z.Reals('s t r h x u v')
signs=[a*a==1 for a in (s1,t1,s2,t2)]
distinct=z.Or(s1!=s2,t1!=t2)
span=lambda d,a,b:12-7*a/d+b/2
residue=lambda d,a,b:-3-7*a/d+b/12
check('no negative bond',*signs,z.Or(60-28*s1+15*t1<=0,100-25*t1<=0,80+21*s1+20*t1<=0))
check('phase-free ambiguity',*signs,span(20,s1,t1)!=span(20,s2,t2),expect=z.sat)
check('separated echo',*signs,distinct,399*span(20,s1,t1)<=401*span(20,s2,t2),399*span(20,s2,t2)<=401*span(20,s1,t1))
check('one signed coordinate still ambiguous',*signs,s1==s2,distinct,expect=z.sat)
check('equal span different response',*signs,span(14,s1,t1)==span(14,s2,t2),residue(14,s1,t1)!=residue(14,s2,t2),expect=z.sat)
check('absolute response and length',12-7*s1+2*t1==12-7*s2+2*t2,-3-7*s1+t1/3==-3-7*s2+t2/3,distinct)
check('timing scale',u>0,v>0,x>0,u*x==v*x,u!=v)
# First nontrivial extremum. Cover [0, .63] by interval evaluations.
wa=[A(x).sqrt() for x in (2,7,12)]
def f(t,n):
    return sum(a*w**n*(w*t+A.pi()*n/2).cos()/25 for a,w in zip([1,-7,6],wa))
for k in range(6300):
    ball=A(2*k+1,1)/20000
    if k<1000:assert f(ball,2)<0
    elif k<6000:assert f(ball,1)<0
    else:assert f(ball,2)>0
lo=A(62092127384)/10**11
hi=A(62092127385)/10**11
assert f(lo,1)<0 and f(hi,1)>0
ball=A(124184254769,1)/(2*10**11)
cy=ball*wa[0]/(2*A.pi())
assert cy>A(1)/8 and cy<A(2)/8
assert f(ball,0)<-A('.0858') and f(ball,0)>-A('.0859')
print('turn tLo tHi periods velocity',*('%.11g'%float(y) for y in [lo,hi,cy,f(ball,0)]))
# Independent first-order propagation in exact dimensionless time at display samples.
O=s.zeros(4,4)
H=O.row_join(s.eye(4)).col_join((-M.inv()*K).row_join(O))
for t in [0.,.001,.1,.5,float(ball),1.,2.5,5.]:
    q0=np.array(O[:,0].col_join(M.inv()*launch),float)
    state=expm(np.array(H,float)*t)@q0
    assert abs(state[7,0]-state[6,0]-float(f(A(t),0)))<1e-9
print('direct propagation verified')
