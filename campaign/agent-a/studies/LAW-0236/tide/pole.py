"""Enclose the angular imaginary pole on a weak screened vacuum shell."""
import sympy as s
from flint import arb as A,arb_series as AS,ctx
from tide import adj,C,direct,dual
import numpy as np
from z3 import Reals,SolverFor,sat,unsat
ctx.prec=168
ctx.cap=2
# Generic source at imaginary frequency under a Wick rotation.
x,y=s.symbols('x y')
lam=s.symbols('d:4')
a,h=s.symbols('a h')
Q=s.Matrix([x,0,y,0])
V=s.Matrix(4,4,lambda i,j:
          sum(Q[l]**2*C(lam,i,l,a,h) for l in range(4)) if i==j
          else -C(lam,i,j,a,h)*Q[i]*Q[j])
assert (V*Q).expand()==s.zeros(4,1)
l=[C(lam,i,2,a,h)*y*y+C(lam,i,0,a,h)*x*x for i in range(4)]
assert s.expand(s.trace(V*V)-sum(i*i for i in l)-2*x**2*y**2*C(lam,0,2,a,h)**2)==0
print('principal Einstein source transverse, off-diagonal exchange checked')
p=A('.0086543123993')
c=p/(1-2*p)
T=A(10)
def bg(u,v,T):
    H=c*((1-u**3+4*(1-u)**3)/(3*u**3)+(1-v**3+4*(1-v)**3)/(3*v**3))
    S=c*(1/u**2+1/v**2-2)
    def eq(b,t):
        d=b-1
        Z=t+d+4*d**3/3
        return (1+4*d**2)*(b*(H-S)-Z+2*d)+2*(Z-b*b*H),Z-2*d,Z
    f,U,W=eq(u,T)
    g,V,Y=eq(v,T*0)
    return [f,g,H-S,H,U,V,W,Y]
def J(u,v):
    a=bg(AS([u,1]),AS([v]),AS([T]))
    b=bg(AS([u]),AS([v,1]),AS([T]))
    return [a[0][1],b[0][1],a[1][1],b[1][1]]
def inv(M):
    a,b,d,e=M
    q=a*e-b*d
    return [e/q,-b/q,-d/q,a/q]
def step(x,y,B):
    f,g=bg(x,y,T)[:2]
    a,b,d,e=B
    return x-a*f-b*g,y-d*f-e*g
u,v=A('.546'),A('1.014')
for _ in range(8):
    u,v=[t.mid() for t in step(u,v,inv(J(u,v)))]
r=A('1e-36')
U,V=u+A(0,r),v+A(0,r)
B=inv(J(U,V))
nx,ny=step(u,v,B)
assert U.contains_interior(nx) and V.contains_interior(ny)
print('interval Newton T=10, bL bR',U,V)
u,v=U,V
# Derivatives with respect to log visible radius first, then convert to local radii.
L=3*T*(1-4*(1-u)**2)
du,dv=B[0]*L,B[2]*L
dl=[A(1),1+du/u-dv/v]
z=[u+du,v+dv/dl[1]]
assert min(z)>0
data=bg(AS([u,du]),AS([v,dv]),AS([T,-3*T]))
assert data[0][1].contains(0) and data[1][1].contains(0)
def hess(i,scale):
    return {(m,t):(-1)**int(m>0)*(data[i+(1 if i==2 else 2)*int(m>0)][0]+(data[i+(1 if i==2 else 2)*int(m>0)][1]/scale if t==1 else 0))
            for m in range(4) for t in range(1,4)}
hub=hess(2,1+du/u)
def block(l,a,h,r,w):
    return [r*C(l,i,2,a,h)+w*C(l,i,0,a,h) for i in range(4)]+[C(l,0,2,a,h)]
def response(x,y,r,w):
    return (sum(x[j]*y[j] for j in range(4))-sum(x[:4])*sum(y[:4])/2+2*w*r*x[4]*y[4])/(2*(r+w))
def evaluate(w):
    diag=[]
    for j,b in enumerate([u,v]):
        H=hess(4+j,dl[j])
        g=[A(1),z[j],b,b]
        l=[x-1 for x in g]
        d=[1/x-1 for x in g]
        X=block(l,0,4,b*b,w)
        W=block(d,1,5,A(1),w)
        G=(response(X,X,b*b,w)+b*b*direct(l,2,0,4,H)+w*direct(l,0,0,4,H))/(b*b*z[j])
        for i,q in [(0,w),(2,A(1))]:
            G+=q*(dual(d,i,1,5,hub)+direct(d,i,1,5,hub))
        diag.append((G+c*response(W,W,A(1),w),W))
    (a,X),(b,Y)=diag
    off=c*response(X,Y,A(1),w)
    return a*b-off**2,b
for w,sign in [('0',-1),('.23329660',-1),('.23329662',1)]:
    det,rr=evaluate(A(w))
    print('w, determinant, RR',w,det,rr)
    assert sign*det>0 and rr<0
q,w,z,b,d=Reals('q w z b d')
def check(name,*claims,expected=unsat):
    s=SolverFor('QF_NRA')
    s.add(*claims)
    state=s.check()
    print(name,state)
    assert state==expected
check('no null Einstein denominator',q>0,w>=0,b>0,q*q*b*b+w<=0)
check('static negative determinant allows indefinite form',b<0,b*z-d*d<0,z>0,expected=sat)
check('bounded growth speed',q>0,z>0,z*z>.23329660*q*q,z*z<.23329662*q*q,
      (z<=.4830078*q)|(z>=.4830080*q))
