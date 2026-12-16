from z3 import *
x,y,t,z,a,b,c,d=Reals('x y t z a b c d')
def check(k,*cs):
 s=SolverFor('QF_NRA');s.add(*cs);assert s.check()==unsat
 print(k,'unsat')
check('nonzero denominator',t>=0,t<=1,a>0,b>0,x>=0,x<=1-t,t*t+x*a+(1-t-x)*b<=0)
check('field redefinition',x>0,y>0,z>0,x/y!=x*z/(y*z))
check('kinetic contact',a>0,b>0,a+b<=0)
check('ratio gate',a>0,b>0,100*b>a,b/a<=1/100)
import sympy as S
A0=S.eye(2)
sigma=[S.Matrix([[0,1],[1,0]]),S.Matrix([[0,-S.I],[S.I,0]]),S.diag(1,-1)]
g=[S.diag(1,1,-1,-1)]+[S.kronecker_product(S.I*sigma[1],s) for s in sigma]
sign=[1,-1,-1,-1]
t,a,b,c,d=S.symbols('t a b c d')
L=[a,b,c,d]
R=(1-t)*g[0]-sum((sign[i]*L[i]*g[i] for i in range(4)),S.zeros(4))
for i in range(4):
 for j in range(4):assert g[i]*g[j]+g[j]*g[i]==(2*sign[i] if i==j else 0)*S.eye(4)
N=0
for i in range(4):
 for j in range(4):
    u=(g[j]*(R+S.eye(4))*g[i])[:2,:2]
    v=-(g[j]*(-R+S.eye(4))*g[i])[2:,2:]
    N+=sign[i]*sign[j]*S.trace(u*v)/2
N=N.expand()
print('crossed',N)
print('constant',N.subs({x:0 for x in L}),'l2',sum(sign[i]*N.coeff(L[i],2) for i in range(4))/4)
assert S.expand(N-2*(a*a-b*b-c*c-d*d)-4*a*(t+1)-2*t*t-4*t+4)==0
Q,m,X,K=S.symbols('Q m X K')
assert S.cancel((1/(a+Q)+1/(a-Q))**1-2*a/(a*a-Q*Q))==0
assert S.cancel((t*t+a*(1-t))/(t*t+b*(1-t))-1-(a-b)*(1-t)/(t*t+b*(1-t)))==0
# A change of source normalization leaves the width only when both external vertices change.
assert S.cancel((m*K)**2/(X*K**2)-m**2/X)==0
print("exact numerator and renormalization checks")
