from z3 import *
import sympy as sy
from scipy.special import jv
from math import pi,sin
import cmath
count=[0,0]
def check(tag,*cs,yes=False):
    s=Solver()
    s.set(timeout=8000)
    s.add(*cs)
    r=s.check()
    print(tag,r)
    assert r==(sat if yes else unsat)
    count[int(yes)]+=1
for n in range(2,25):
    b=Ints(' '.join('x%d'%i for i in range(n)))
    check('retarded permutation '+str(n),Distinct(b),*[And(v>=0,v<=i) for i,v in enumerate(b)],Or(*[v!=i for i,v in enumerate(b)]))
i,j,k=Ints('i j k')
check('adjoint makes loop',i<j,j<k,k>i,i==0,j==1,k==2,yes=True)
a,b,c=Ints('a b c')
for n in (1,2,3):
    check('angle survival '+str(n),a==c,b==-c,Abs(a)+Abs(b)+Abs(c)<=n,c!=0,yes=n==3)
t,r,h,p=Reals('t r h p')
check('no scaling',t>=10,3*(4-t)+8>=0)
check('boundary',t==10,3*(4-t)+8==-10,yes=True)
check('unscaled rescue',t==12,12-t>=0,yes=True)
check('nonpower',p>=0,p<=1,h>0,h<1,p**3*h**4>p**2)
check('smallness',p>=0,p<=1,h>0,h<1,p**2<=h**12,p**3>h**8)
check('work',r>0,3*r*6+3*r*9+3*r*8!=69*r)
check('gap',p>0,4*r>=3*p,r<=0)
check('collapse for t>20',t>20,3*(4-t)+8>=-40)
check('no gap rival',p==1,r==0,yes=True)
for ff in (1,2,3,4,5,6):
    check('window '+str(ff),r>0,t>0, t==r, t*ff==r*(ff+1))
check('contact',r>=0,r+2==-4)
check('bounded occupancy',p>=0,p<=1,h>=-1,h<=1,Or(4+6*p+6*p*h<0,4+6*p+6*p*h>16))
check('visibility .24',p>0,p<12/100,25*6*p==6*(4+6*p))
check('second harmonic',p>0,6*p==0)
check('phase blind rival',p==0,6*p==0,yes=True)
print('exclusions and controls',count)
# A=1-W on a chain, long phase U20 = e^(i phi), all other transports identity.
z=sy.symbols('z',nonzero=True)
A=sy.Matrix([[1,0,0,0],[-1,1,0,0],[9*z,-1,1,0],[-16,9,-1,1]])
G=A.inv()
print('A det',A.det(),'inverse 30',G[3,0])
assert A.det()==1 and (G*A)==sy.eye(4)
for g in [0,1,2]:
    f=sy.factor((sy.eye(4)*g+A.T.subs(z,1/z)*A).det())
    print('g',g,'two-sided',f,'zero',f.subs(z,1),'pi',f.subs(z,-1))
    assert (f.subs(z,1)==f.subs(z,-1))==(g==0)
# Record contrast with ideal conditioning on preparation only. Check coefficients via an independent Fourier sum.
for q in range(5):
    amp=sum((1j)**n*jv(n,.5)*(-1j)**(n+q)*jv(n+q,.5)*
            cmath.exp(1j*pi*((n+q)**2-n*n)/4) for n in range(-28,29))
    W=jv(q,sin(q*pi/4))**2
    assert abs(abs(amp)**2-W)<1e-12
    lo,hi=4/16,(4+12*W)/16
    assert 0<=lo<=hi<=1
    print('q, W, min, max, V',q,*['%.12f'%x for x in (W,lo,hi,(hi-lo)/(hi+lo))])
# Exact constant terms of the derivative moments on the incoming angle torus.
u,v,w=sy.symbols('u v w',nonzero=True)
def si(t): return (t-1/t)/(2*sy.I)
P= -si(u)+18*si(v)+9*si(w*v/u)
for j,tgt in enumerate([1,0,203,-243*si(w)]):
    res=sy.expand(P**j).coeff(u,0).coeff(v,0)
    assert sy.simplify(res-tgt)==0
    print(j,res)
s,t=sy.symbols('s t')
I=sy.eye(4)
W=I-A
J=sy.zeros(4)
for i in range(4):
    for j in range(i):
        J[i,j]=z if (i,j)==(2,0) else 1
adj=J.T.subs(z,1/z)
f=(I-s*W-t*adj).det().expand()
assert f.subs(t,0)==1
coef=-f.diff(t).subs(t,0).expand().coeff(s,2)
print('bridge',coef)
assert sy.expand(coef-(W*W*adj).trace())==0
# Verify closed displacement algebra and coherence loss for two distinct amplitudes.
from math import exp
for err in (0,.01,.1):
    def action(a):
        z=0
        phase=0
        for u in [a/2,-.5j,-(1-err)*a/2,.5j][::-1]:
            phase+=(u*complex(z).conjugate()).imag
            z+=u
        if err==0: assert abs(phase-.5*a.real)<1e-12
        return z
    assert abs(action(2j)-action(-2j)-2j*err)<1e-12
    print('error, overlap',err,format(exp(-abs(action(2)-action(-2))**2/2),'.12f'))
