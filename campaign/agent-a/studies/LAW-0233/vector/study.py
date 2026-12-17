"""Quadratic vector and tensor checks, unit hub lapse, scale B, spatial wave number k."""
import sympy as S
import numpy as np
import scipy.linalg as la
from scipy.optimize import root
import z3 as z

# Check square-root expansion by a matrix series, with simultaneous shift and shear.
# Put both shifts in the instantaneous hub frame. Keep both spatial shears.
N,y,B=S.symbols("N y B",positive=True)
d,u,v,e=S.symbols("d u v e",real=True)
def iso(n,a,w,h,inv):
    shear=S.diag(-1/n**2 if inv else -n**2,1,1)
    b=1/a**2 if inv else a**2
    shear[1,1]=shear[2,2]=b*(1+e**2*h*h/2)
    shear[1,2]=shear[2,1]=(-1 if inv else 1)*b*h*e
    L=S.eye(3)
    L[1,0]=(-1 if inv else 1)*w*e
    return L*shear*L.T if inv else L.T*shear*L
F=iso(N,B*y,d,u,True)*iso(1,B,0,v,False)
D=S.diag(1/N,1/y,1/y)
def coeff(F,n):
    return F.applyfunc(lambda t:t.expand().coeff(e,n))
def syl(A):
    return S.Matrix(3,3,lambda i,j:S.cancel(A[i,j]/(D[i,i]+D[j,j])))
assert (coeff(F,0)-D*D)==S.zeros(3)
M=syl(coeff(F,1))
Q=syl(coeff(F,2)-M*M)
assert S.simplify(S.trace(M))==0
expect=(u-v)**2/(4*y) - B*B*d*d*y/(2*N*(N+y))
assert S.factor(S.trace(Q)-expect)==0
print('symbolic trace coefficient',expect)
# Rank and counterexamples
def check(name,outcome,conditions):
    solver=z.SolverFor('QF_NRA')
    solver.set(timeout=5000)
    solver.add(*conditions)
    result=solver.check()
    assert result==outcome,(name,result)
    print(name,result)
    if outcome==z.sat:
        model=solver.model()
        assert all(z.is_true(model.eval(a,model_completion=True)) for a in conditions)
        print(sorted((str(a),str(model[a])) for a in model))
l,h,r,w,t,k,a,b=z.Reals('l h r w t k a b')
# inverse K has diagonal w+k(l+h), t+k(r+h), off-diagonal kh
check('inverse determinant',z.unsat,[l>0,r>0,h>0,w>0,t>0,k>0,(w+k*(l+h))*(t+k*(r+h))<=(k*h)**2])
check('vector outside two cone bracket',z.unsat,[a>0,(a*(a+1)-2*a*a)*(a*(a+1)-2)>0])
check('relative vector faster',z.sat,[2*a==1,a*(a+1)>2*a*a])
check('tensor cut extra zero',z.sat,[a==1,b==0,l==0,r==1,h==0,a*(l-h)**2+b*(r-h)**2==0])
check('negative inverse shift',z.sat,[l==1,r==1,h==1,k==1,w==-3,t==1,(w+k*(l+h))*(t+k*(r+h))<0])
# Rational witness and direct implicit derivatives in the two leaf variables.
p=S.Rational('.0086543123993')
r=1-2*p
Y=S.Matrix([1,S.Rational('1.003')])
X=p/r*sum(i**3-1 for i in Y)
E=S.Matrix([p*i**2*(X+3*i*i-3*i) for i in Y])
U=S.Matrix([E[j]/p/Y[j]**2 for j in range(2)])
J=S.Matrix(2,2,lambda i,j:3*p/r*Y[j]**2 + ((6*Y[i]-3+2*U[i]/Y[i]) if i==j else 0))
N=Y-J.inv()*(4*U)
assert min(N)>0
for i in [0,1]:
    w=N[i]/Y[i]
    assert w*w<w*(w+1)/2<1
    print('witness index, tensor, vector, vector/matter, hub/matter',i,*('%.12g'%a for a in [w,S.sqrt(w*(w+1)/2),S.sqrt((w+1)/(2*w)),1/w]))
p=float(p)
r=1-2*p
E=np.array(E,dtype=float).reshape(-1)
Y=np.array(Y,dtype=float).reshape(-1)
N=np.array(N,dtype=float).reshape(-1)
D=np.array([[1.,-1.,0.],[0.,-1.,1.]])
def derive(logY,e):
    a=np.exp(logY)
    x=p/r*np.sum(a**3-1)
    U=e/(p*a*a)
    f=x+3*a*(a-1)-U
    J=np.diag(6*a-3+2*U/a)+3*p/r*np.tile(a*a,(2,1))
    return f,J,a,U,x
def go(target,step):
    q=np.log(Y)
    for loga in np.linspace(0,target,max(2,int(abs(target)/step+1)))[1:]:
        density=E*10.**loga
        f=lambda q:derive(q,density)[0]
        jac=lambda q:derive(q,density)[1]*np.exp(q)
        ret=root(f,q,jac=jac,tol=1e-11)
        q=ret.x
        residual,J,a,U,x=derive(q,density)
        n=a-np.linalg.solve(J,4*U)
        if np.max(abs(residual))>1e-9 or min(n)<=0 or x<=0:
            return ('failure',loga,a,n,x,np.max(abs(residual)))
    return ('ok',target,a,n,x,np.max(abs(residual)))
def spectrum(a,n):
    # B=s=1, k is physical wave number/√s at that event.
    c=np.diag([p*a[0]**3/n[0],r,p*a[1]**3/n[1]])
    w=n/a
    speed=np.diag([w[0],1.,w[1]])
    P=np.diag(p*n*a*a)
    W=np.diag(2*p*a**4/(a+n))
    H=D.T@P@D
    masses=la.eigvalsh(H,c)
    assert abs(masses[0])<1e-9 and masses[1]>0
    if np.all(a==1) and np.all(n==1):
        assert np.allclose(masses,[0,1,1/r])
    print('mass eigenvalues squared',*('%.10g'%x for x in masses[1:]))
    for k in [.01,1.,100.]:
        # Schur complement of full 3x3 ADM shift matrix in E_C=0 gauge.
        Q=k*k*c
        Full=Q-Q@np.linalg.solve(Q+D.T@W@D,Q)
        direct=Full[np.ix_([0,2],[0,2])]
        R=np.linalg.inv(np.linalg.inv(W)+D@np.linalg.inv(Q)@D.T)
        assert np.linalg.norm(direct-R)<1e-8*np.linalg.norm(R)
        assert la.eigvalsh(R).min()>0
        V=la.eigvalsh(P,R)
        T=la.eigvalsh(c@speed@speed+H/k**2,c)
        assert min(V)>0 and min(T)>0
        if np.all(a==1) and np.all(n==1):
            assert np.allclose((V-1)*k*k,masses[1:])
            assert np.allclose((T-1)*k*k,masses)
        if k==100:
            vs=np.sort(np.sqrt(w*(w+1)/2))
            ts=np.sort(np.diag(speed))
            rel=max(np.max(abs(np.sqrt(V)/vs-1)),np.max(abs(np.sqrt(T)/ts-1)))
            print('phase velocities k=100 vectors, tensors, max fractional difference, 1% limit',*('%.9g'%s for s in [*np.sqrt(V),*np.sqrt(T),rel]),bool(rel<.01))
print('flat check')
spectrum(np.ones(2),np.ones(2))
for target in [-4,0,2,3,4,6,8]:
    out=go(target,.02)
    other=go(target,.01)
    if out[0]!='ok' or other[0]!='ok':
        print(out,other)
        continue
    _,_,a,n,x,_=out
    assert np.max(abs(a-other[2]))<1e-8 and np.max(abs(n-other[3]))<1e-8
    if target==0:assert np.allclose(a,Y) and np.allclose(n,N)
    print('log10 load, yL yR NL NR H/√s wL wR',target,*('%.10g'%v for v in [*a,*n,np.sqrt(x/3),*(n/a)]))
    spectrum(a,n)
