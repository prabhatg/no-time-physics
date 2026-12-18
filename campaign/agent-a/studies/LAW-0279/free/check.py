from flint import arb as A,ctx
import numpy as np
import z3 as z
from itertools import product
ctx.prec=172
def check(label,*expr,want=z.unsat):
    s=z.SolverFor("QF_NRA")
    s.add(*expr)
    res=s.check()
    print(label,res)
    assert res==want
a,b,c,x,y,d,n,m,r=z.Reals("a b c x y d n m r")
check("missing-cone",a*a+x*x==1,b*b+y*y==1,c*c+d*d==1,x*b==0,a*y==0,
      a*b==n*c,x*y==-n*d,n*n==1,x*x+y*y+d*d>0,a*a+b*b+c*c>0)
check("negative-weight",r>0,r*r==x*x+y*y+d*d+m*m,r+d<0)
check("missing-gap",m>0,n*n+m*m==1,a*a<=1,(n*a)**2>=1)
check("wrong-coin",m>0,n>0,m<=1,n<=1,n*n+m*m>1,want=z.sat)
check("speed-control",m==0,n*n+m*m==1,n==1,a==1,n*a==1,want=z.sat)
I=np.eye(2,dtype=complex)
P=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
def sample(k,m):
    W=I
    for t,h in zip(k,P):
        W=W@(np.cos(t)*I-1j*np.sin(t)*h)
    n=np.sqrt(1-m*m)
    U=np.block([[n*W,-1j*m*I],[-1j*m*I,n*W.conj().T]])
    assert np.max(abs(U.conj().T@U-np.eye(4)))<1e-12
    return U
nodes=[]
for h in product(range(4),repeat=3):
    k=np.array(h)*np.pi/2
    U=sample(k,0)
    for s in [1,-1]:
        if np.max(abs(U-s*np.eye(4)))<1e-12:
            nodes.append((s,h))
for s in [1,-1]:
    group=[t for u,t in nodes if u==s]
    assert len(group)==8
    print("nodes in pi/2",s,group)
def show(*args):print(*(v.str(10) if isinstance(v,A) else v for v in args))
def case(p,tag,m):
    n=(1-m*m).sqrt()
    if tag==0:
        c=p.cos()
        dc=-p.sin()
        z=A(0)
        k=np.array([float(p),0,0])
    else:
        s,t=(p/A(3).sqrt()).sin(),(p/A(3).sqrt()).cos()
        c=t**3-tag*s**3
        dc=-A(3).sqrt()*(t*t*s+tag*s*s*t)
        z=t*t*s*tag+s*s*t
        k=tag*np.ones(3)*float(p)/np.sqrt(3)
    E=(n*c).acos()
    R=(1-(n*c)**2).sqrt()
    assert R>0
    v=-n*dc/R
    w=(1+n*z/R)/2
    assert 0<w<1
    U=sample(k,float(m))
    D=(U.conj().T-U)/(2j)
    pos=(np.eye(4)+D/float(R))/2
    assert np.max(abs(U@pos-np.exp(-1j*float(E))*pos))<1e-11
    assert np.max(abs(pos@pos-pos))<1e-11
    assert abs(pos[0,0]-float(w))<1e-11
    err=E/(p*p+m*m).sqrt()-1
    show(m,p,tag,E,v,w,err)
    if m==p and p==A(1)/1000:assert abs(err)<A('.001')
    return E
print("m, |k|, axis=0 or diagonal sign, E, radial speed, upper up weight, relative energy error")
case(A(0),0,A(3)/5)
for i in [10,100,1000]:
    p=A(1)/i
    for j,m in enumerate([A(0),p,A(3)/5]):
        e,f,g=[case(p,t,m) for t in [0,1,-1]]
        assert f>g
        if j==0:
            gap=(f-g)/p**2
            assert A('.38')<gap<A('.39')
            show('massless gap/(k.k)',gap)
        if j==1 and i==1000:
            assert all(abs(t/(p*A(2).sqrt())-1)<A('.001') for t in [e,f,g])
