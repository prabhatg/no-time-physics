"""Passive countermodels and positive-axis check. All tolerances explicit."""
import numpy as np
from scipy.linalg import expm
import sympy as S
import z3 as Z
R,I=S.Rational,S.I
z=S.Symbol('z')
h=1/(z*z+z/4+2)
def hidden(d=0):
    b=z*z+1+d*z
    return b/((z*z+1+z/4)*b-R(1,4))
g=hidden()
def report(q,damper=0):
    a,b=[S.cancel(x.subs(z,q)) for x in (h,hidden(damper))]
    u,v=S.cancel(a+b),S.cancel(a-b)
    C=S.cancel((v/u)**2)
    mod=lambda w:S.sqrt(S.cancel(w*S.conjugate(w)))
    delta=mod(C-1)
    inflation=2*(2*R(1,100)+R(1,10000))/(1-R(1,100))**2
    lower=delta-mod(C)*inflation
    print('z',q,'extra damping',damper,'diagonal',u,'flipped cross',v)
    print('closure',C,'|C-1| %.9f lower %.9f'%(delta,max(0,lower)))
    assert inflation < R(1,10)
    if q==-I and not damper: assert b==0 and C==1
    elif not damper: assert lower>R(1,10)
    return complex(u), complex(v)
K=np.array([[2.,0,0],[0,1,.5],[0,.5,1]])
D=np.diag([.25,.25,0])
F=np.block([[np.zeros((3,3)),np.eye(3)],[-K,-D]])
assert np.max(np.real(np.linalg.eigvals(F)))<0
B=np.array([[1.,1.],[1.,-1.],[0.,0.]])
Cout=np.hstack([B.T,np.zeros((2,3))])
Cin=np.vstack([np.zeros((3,2)),B])
for q in (-I,-I/2,1):
    u,v=report(q)
    T=Cout@np.linalg.solve(complex(q)*np.eye(6)-F,Cin)
    assert np.max(abs(T-[[u,v],[v,u]]))<1.e-12
report(-I,R(1,1000))
for dur in [1,12]:
    A=F-np.eye(6)
    err=Cout@np.linalg.solve(-A,expm(A*dur)@Cin)
    mx=np.max(abs(err))
    bound=2*(dur+1)*np.exp(-dur)
    print('duration',dur,'max error %.9f bound %.9f pass'%(mx,bound),bool(mx<.001))
    assert mx<bound and (dur!=12 or bound<.001)
# Dynamic connection extension. Supply local drive and receiver diagonal blocks.
for sigma in [-1,1]:
    U=S.Matrix([[1,1],[1,sigma],[0,0]])/8
    V=S.Matrix([[1,1],[0,0],[0,0]])/8
    W=U-V
    stiff=S.diag(2,2,2,1,1)
    stiff[3,4]=stiff[4,3]=R(1,2)
    damp=S.diag(1,1,R(1,4),R(1,4),0)
    for mat,off in [(stiff,V-W),(damp,W)]:
        mat[2:,:2]=off
        mat[:2,2:]=off.T
    minors=lambda m:[m[:j,:j].det() for j in range(1,m.rows+1)]
    assert min(minors(stiff))>0 and min(minors(damp[:4,:4]))>0 and damp[4,:]==S.zeros(1,5)
    L=z*z*S.eye(5)+z*damp+stiff
    E=L[:2,2:]*L[2:,2:].inv()*L[2:,:2]
    assert S.cancel(E[0,0]-(h+(z-1)**2*g)/64)==0
    assert S.cancel(E[1,1]-E[0,0])==0
    assert S.cancel(E[0,1]-(h+sigma*(z-1)**2*g)/64)==0
    print('bridge sign',sigma,'stiffness minors',minors(stiff),'damping on four',minors(damp[:4,:4]))
    print('bridge x64 cross at 1, -i, 2',*[S.cancel(64*E[0,1].subs(z,q)) for q in (1,-I,2)])
print('Z3',Z.get_version_string())
def check(name,conds,want,show=()):
    solver=Z.SolverFor('QF_NRA')
    solver.set(timeout=10000)
    solver.add(*conds)
    result=solver.check()
    print(name,result)
    assert str(result)==want
    if show: print([(str(x),str(solver.model().eval(x))) for x in show])
x,y,c,d=Z.Reals('x y c d')
check('flipped sign',[x==1,y*y==x*x,y!=x],'sat',[x,y])
check('orthogonal match',[x==1,y==1,c==0,c*c<=x*y],'sat',[x,y,c])
check('independent vectors fail closure in positive 2D',
    [(x*y-c*d)!=0,(x*x+c*c)*(d*d+y*y)==(x*d+c*y)**2],'unsat')
check('two positive modules fail flipped closure',
    [x>0,y>0,(x-y)**2==(x+y)**2],'unsat')
check('fixed common direction forces ratio',[x!=0,x*y==c*x*x,y!=c*x],'unsat')
check('bridge invisible',[x==1,(x-1)**2*d==0,d==1],'sat',[x,d])
