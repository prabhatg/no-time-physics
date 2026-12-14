import sympy as s, ast, ambient
from pathlib import Path
P=Path(ambient.__file__).parent
x=s.symbols('s0:26')
p=s.zeros(26,1)
for line in (P/'branches/cubic0111.csv').read_text().splitlines():
    i,j,k,l,c=map(s.Rational,line.split())
    p[i]+=c*x[j]*x[k]*x[l]
a={u:{16:1,21:3,24:1}.get(j,0) for j,u in enumerate(x)}
J=p.jacobian(x).subs(a)
K=s.Matrix.hstack(*J.nullspace())
assert J==J.T and K.shape==(26,15)
F=s.zeros(26,15)
for line in (P/'polar.log').read_text().splitlines():
    if line.startswith('Dp4'):
        _,m,ls=line.split(' ',2)
        for i,n in ast.literal_eval(ls): F[i,int(m)]=s.Rational(n)
A=s.Matrix(list(a.values()))
assert not any(A.T*J)
H=[s.hessian(f,x).subs(a) for f in p]
assert not any(K.T*s.hessian(A.dot(p),x).subs(a)*K)
Piv=list(J.rref()[1])
L=s.eye(26)[:,Piv]*J.extract(Piv,Piv).inv()*s.eye(26)[Piv,:]
ids=[0,1,2,3,4,6,7,8,9,10,11,12,13]
N=s.eye(15)[:,ids]
N[5,4]=-1
N[13,12]=3
N[14,12]=1
D=K*N
assert (K.T*F).rank()==2 and not any(K.T*F*N) and D.rank()==13
z=s.Matrix(s.symbols('z0:13'))
b=D*z
Q=s.Matrix([(b.T*h*b)[0]/2 for h in H])
c=(L*(F*N*z-Q)).applyfunc(s.expand)
assert not any((J*c-F*N*z+Q).applyfunc(s.expand))
q3=p.xreplace(dict(zip(x,b)))
nonlin=s.Matrix([(b.T*h*L*Q)[0] for h in H])-q3
assert not any((K.T*nonlin).applyfunc(s.expand))
if __name__=='__main__':
    from itertools import combinations_with_replacement
    with open('vectors.txt','w') as fp:
        for n in (1,2):
            for inds in combinations_with_replacement(range(13),n):
                m=s.prod(z[i] for i in inds)
                u=b.applyfunc(lambda r:s.expand(r).coeff(m)) if n==1 else s.zeros(26,1)
                v=c.applyfunc(lambda r:s.Poly(r,*z).coeff_monomial(m))
                d=s.ilcm(*(r.q for r in list(u)+list(v)))
                print(*inds,d,*list(d*u),*list(d*v),file=fp)
                if any(v):print(inds,'scale',d,'c',(d*v).todok())
