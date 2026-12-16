from sympy import symbols, diag, zeros, simplify, Matrix, integrate, pi, Rational as F, expand
from flint import arb as A, ctx
import z3 as z

# Null basis u,v,x,y with form uv-x^2-y^2. Primitive boosts have
# determinant one. Build the infinitesimal Poincare matrices from
# skew matrices contracted with inverse metric, identify each stabilizer.
r=symbols('r', positive=True)
Q=diag(0,0,-1,-1)
Q[0,1]=Q[1,0]=F(1,2)
M=diag(r,1/r,1,1,1)
assert M[:4,:4].T*Q*M[:4,:4]==Q
gen=[]
for i in range(4):
    for j in range(i+1,4):
        m=zeros(5);a=zeros(4);a[i,j]=1;a[j,i]=-1
        m[:4,:4]=Q.inv()*a
        assert m[:4,:4].T*Q+Q*m[:4,:4]==zeros(4)
        gen.append(m)
    m=zeros(5);m[i,4]=1
    gen.append(m)
for name,axes,dim,power in [('group',[0,1,2,3],10,0),('line',[0],5,3),('hyperplane',[0,2,3],7,3)]:
    # Preserve affine subspace and all translations therein
    C=Matrix([[g[i,j] for g in gen] for i in range(4) if i not in axes for j in axes+[4]])
    U=Matrix.hstack(*(g.reshape(25,1) for g in gen))
    T=Matrix.hstack(*((M*g*M.inv()).reshape(25,1) for g in gen))
    B=Matrix.hstack(*C.nullspace()) if C.rows else diag(*([1]*10))
    assert B.cols==dim
    coeff=(U*B).gauss_jordan_solve(T*B)[0]
    assert simplify(coeff.det()-r**power)==0
    print(name,'dimension',dim,'det Ad boost',coeff.det())

def check(label,*conds):
    S=z.Solver()
    S.add(*conds)
    result=S.check()
    assert result==z.unsat
    print(label,result)
q,h=z.Reals('q h')
check('invariant unmarked determinant',q>1,q**3==1)
check('positive mark density boost',q>1,h>0,(q*h)**2*q!=q**3*h**2)
a,b=z.Reals('a b')
check('disjoint projected annuli',a>=1,a<2,b>=1,b<2,q>=2,a*q==b)
L,p,t=z.Reals('L p t')
check('line threshold',L>=0,p>0,t>=0,z.Xor(L/p-1>t,p*(1+t)<L))
# Common mean m. Missed lines with deterministic overall gain can
# imitate point-pair shot variance only at efficiency greater than one.
check('missed lines with gain',p>0,p<=1,h>0,p*h==1,2*p*h*h==1)
T,z0,u,x=symbols('T z u x', positive=True)
# For a coordinate-time T diamond, -X dot n = z and u=|X_perp|²/[z(T-z)].
R2=u*z0*(T-z0)
L=simplify((T*T-z0*z0-R2)/(2*(T-z0))-(z0*z0+R2)/(2*z0))
assert simplify(L-T*(1-u)/2)==0
m=simplify(pi*integrate(integrate(expand(L**3/6*z0*(T-z0)),(u,0,1)),(z0,0,T)))
assert m==pi*T**6/1152
print('mean diamond',m)
box=integrate(x*(1-x)*(1-3*x/2+2*x*x/pi-x**3/(4*pi)),(x,0,1))
assert simplify(box-F(1,24)-11/(120*pi))==0
print('mean box',simplify(box))
ctx.prec=120
for name,M in [('diamond',A.pi()/1152),('box',A(1)/24+11/(120*A.pi()))]:
    print(name,'mean, line hit, pair hit',*(v.str(12) for v in (M,1-(-2*M).exp(),1-(-M).exp())))
for i in (1,3,6):
    s=A(10)**(-i)
    prob=1-(-s/4).exp()
    assert s/4-s*s/32<prob<s/4
    print('10^-'+str(i),'turn chance, divided by s^2',prob.str(12),(prob/(s*s)).str(12))
