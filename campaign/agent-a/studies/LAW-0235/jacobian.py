import sympy as S
u,v,n,h,c=S.symbols('u v n h c', positive=True)
y=[u,v];N=[n,h]
X=c*(u**3+v**3-2)
D=(X+6*c-3*c*(n*u*u+h*v*v))/2
t=S.Matrix([12-3/l-9/b+2*X/b**2-2*D/(b*l) for b,l in zip(y,N)])
K=S.diag(*[l*b**3 for b,l in zip(y,N)])*t.jacobian(N)
G=S.diag(*[l*b**3/3 for b,l in zip(y,N)])*t.jacobian(y)
for i in range(2):
    for j in range(2):
        a=y[i];b=y[j];w=N[i]/a
        assert S.cancel(K[i,j]-3*c*a**2*b**2-int(i==j)*a*a*(3+2*D/a)/w)==0
        assert S.cancel(G[i,j]-c*a**2*b**2*(2*w+2*N[j]/b-1)-int(i==j)*a*a*w*(3-(4*X-2*D/w)/(3*a)))==0
print('Eight partials equal the longitudinal pencil entries after row scaling')
assert (G-G.T).applyfunc(S.simplify)==S.zeros(2)
assert (K-K.T).applyfunc(S.simplify)==S.zeros(2)
T=t.subs({n:1,h:1})
J=T.jacobian(y)
P=v*v*T[1]
assert S.factor(P-9*v*(v-1)-c*((2-v)*(u**3+v**3-2)+3*v*(u**2+v**2-2)))==0
assert S.cancel(J[0,1]-J[0,0]*J[1,1]/J[1,0]+J.det()/J[1,0])==0
assert S.cancel(G.subs({n:1,h:1}).det()-u**3*v**3*J.det()/9)==0
print('Symmetric K,G. det G = u^3 v^3 det(dT/dy) / 9 when n=h=1')
d,e,tau=S.symbols('d e tau')
sol=S.solve([tau-9*d-9*c*(d+e),-9*e-9*c*(d+e)],(d,e))
p=c/(1+2*c)
assert S.cancel((tau-3*sol[d])/(tau+3*sol[d])-(2+p)/(4-p))==0
print('Small-load gamma = (2+p)/(4-p)')
