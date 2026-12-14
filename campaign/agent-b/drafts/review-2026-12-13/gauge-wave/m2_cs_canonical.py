"""Canonical Chern-Simons couplings k_abc = C_IJK v_a v_b v_c for the bicubic, v_0 = h/sqrt3 (graviphoton), v_e = e (tangent),
with N(h)=1, G = N_I N_J - N_IJ, N_I e^I = 0, e.G.e = 1. These set the two-derivative, alpha-free odd mixing of a null gauge pump."""
import sympy as sp
X=sp.symbols('X0:2')
def run(Cd,c,ratio):
    N=sum(Cd.get(tuple(sorted((i,j,k))),0)*X[i]*X[j]*X[k] for i in range(2) for j in range(2) for k in range(2))/6
    t=sp.Matrix([ratio,1]);h=t/sp.cbrt(N.subs(dict(zip(X,t))));sub=dict(zip(X,h))
    NI=sp.Matrix([sp.diff(N,x) for x in X]).subs(sub);NIJ=sp.hessian(N,X).subs(sub);G=NI*NI.T-NIJ
    e=sp.Matrix([NI[1],-NI[0]]);e=e/sp.sqrt((e.T*G*e)[0])
    def k(u,v,w): return sp.simplify(sum(Cd.get(tuple(sorted((i,j,l))),0)*u[i]*v[j]*w[l] for i in range(2) for j in range(2) for l in range(2)))
    v0=h/sp.sqrt(3)
    rho=(sp.Matrix(c).T*e)[0]/(sp.Matrix(c).T*h)[0]
    return [sp.nsimplify(sp.simplify(x)) for x in (k(v0,v0,v0),k(v0,v0,e),k(v0,e,e),k(e,e,e),rho)]
Cb={(0,0,1):3,(0,1,1):3}
for r in [1,2,3]:
    k000,k00e,k0ee,keee,rho=run(Cb,[36,36],r)
    print(f'bicubic {r}:1  k000={k000}  k00e={k00e}  k0ee={k0ee}  keee={keee}  (sign of e fixed by e=(N_2,-N_1)); rho={rho}  keee*rho={sp.nsimplify(sp.simplify(keee*rho))}')
print('k000 = 2/sqrt3, k00e = 0 and k0ee = -1/sqrt3 hold for any cubic prepotential (special geometry); only keee is geometry-specific.')
