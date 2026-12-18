from flint import arb as R, ctx
from z3 import Reals, SolverFor
import numpy as np
ctx.prec=160
pi=R.pi()
eps=R('.001')
def lines(K,J,theta,Phi):
    q=theta/pi
    F=K*(theta.cos()*(Phi/J).cos()).acos()/pi
    return K*q,K*(1-2*q)/4,F
K,J=96,16
theta=(R(3)/5).asin()
phi=pi/2
h,b,f=lines(K,J,theta,phi)
def show(tag,*nums):
    print(tag,*['%.9f'%float(n) for n in nums])
show("H B F",h,b,f)
assert abs(2*h+4*b-K)<R('1e-40')
assert abs(lines(K,J,theta,0*pi)[2]-h)<R('1e-40')
# Compare interferences as relative phases of the neutral Fock configurations.
def energies(k,theta):
    x=np.array([[0,1],[1,0]])
    I=np.eye(2)
    W=np.cos(k)*I-1j*np.sin(k)*x
    a=np.cos(theta); c=-1j*np.sin(theta)*I
    U=np.block([[a*W,c],[c,a*W.conj().T]])
    assert np.max(abs(U.conj().T@U-np.eye(4)))<1e-12
    E=np.sort(-np.angle(np.linalg.eigvals(U)))
    return E[0],E[3]
def compare(k,j,th,Phi):
    neg,pos=energies(0,float(th))
    _,quarter=energies(np.pi/2,float(th))
    lower,upper=energies(float(Phi/j),float(th))
    turns=k*np.array([pos-neg,quarter-pos,upper-lower])/(2*np.pi)
    assert max(abs(turns-np.array([float(l) for l in lines(k,j,th,Phi)])))<1e-9
compare(K,J,theta,phi)
for j in [32,80]:
    new=lines(K,j,theta,phi)
    show("J' F' gap",j,new[2],new[2]-f)
    assert abs(new[2]-f)>2*eps
    r=R(j)/J
    assert abs(lines(K,j,theta,phi*r)[2]-f)<R('1e-40')
a=lines(K,J,theta,2*phi)[2]
v=lines(K,80,theta,6*phi)[2]
show("extra flux Ftarget Frival gap",a,v,v-a)
assert abs(v-a)>2*eps
for j in range(1,2001):
    k=K+4*j; th=theta*K/k
    h1,b1,f1=lines(k,J,th,phi)
    assert abs(h-h1)<R('1e-40') and abs(b+j-b1)<R('1e-40')
    if j==1:
        show("K+4 Theta H B F F'-F",k,th,h1,b1,f1,f1-f)
        assert abs(f1-f)>2*eps
    n=round(float(f1-f))
    if abs(f1-f-n)<eps:
        compare(k,J,th,phi)
        show("wrapped rival K theta H B F F'-F-n",k,th,h1,b1,f1,f1-f-n)
        break
else: print("no wrapped rival")
# every ideal record fitting the same measurement is within twice the error of the target
H,B,F=[t+R(0,2*eps) for t in (h,b,f)]
k=2*H+4*B
t=H*pi/K
N=phi/((F*pi/K).cos()/t.cos()).acos()
for name,u in [('K',k),('J',N),('theta',t),('MT',t*K),('ML',t*J)]:
    show(name+" bounds",u.lower(),u.upper())
assert abs(k-K)<R('.013') and abs(N-J)<R('.5')
def check(tag,want,*conds):
    s=SolverFor('QF_NRA')
    s.add(*conds)
    r=str(s.check())
    print(tag,r);assert r==want
T,Q,A,J1,J2,X,Y=Reals('T Q A J1 J2 X Y')
check("layers", "unsat",T==2*X+4*Y,X*500<=1,X*500>=-1,Y*500<=1,Y*500>=-1,T*T>=1)
check("coin alias","sat",T==96,Q>0,Q<.5,A>0,A<.5,T*Q==(T+4)*A,(T+4)*(1-2*A)==T*(1-2*Q)+4)
check("ruler","unsat",J1>0,J2>0,J1!=J2,X*J1==1,X*J2==1)
check("windings","sat",J1>0,J2>0,J1!=J2,X*J1==1,X*J2==5)
check("extra flux","unsat",J1>0,J2>0,X*J1==1,X*J2==5,Y*J1==2,Y*J2==6)
# Extra precision cost. Binary ±1 quadratures with Hoeffding union over 2*3*K settings.
delta=R('.004')
assert R(2).sqrt()*delta < (2*pi*eps).sin()
for phase in [h,b,f]:
    assert phase/K+eps*2<R('.5')
M=1500000
fail=12*K*(-M*delta**2/2).exp()
assert fail<R('.01')
show("binary samples per quadrature, total, failure bound",M,6*K*M,fail)
