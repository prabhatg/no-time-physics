# Agent B independent checks of LAW-0255 (#548): virial identity, pressure fractions, union-bound radii,
# front-spreading gap, transport identity.
import sympy as sp
y,p,g,lap,grad2,f,s,S,th,k1,k2,k3=sp.symbols('y p g lap grad2 f s S theta k1 k2 k3',real=True)
fy=y**3*(1-y**4)/4
# d/dt(y p) - div(y grad y) + g y p with p_t = lap + f - g p, div(y grad y)=grad2 + y lap
virial=p**2+y*(lap+fy-g*p)-(grad2+y*lap)+g*y*p
Theta=4*(1-y**4)**2-32*p**2+32*grad2
print("virial identity residual:", sp.simplify(4-Theta-(4*y**8+32*virial)))
# U' = -32 f ?
U=(1-y**4)**2; print("U' + 32 f residual:", sp.simplify(sp.diff(U,y)+32*fy))
# moments: energy 1 -> pressure (4N-3)/3, M >= 5N/6
N,M,G,P=sp.symbols('N M G P')
sol=sp.solve([P-G+4*(M-N), 1+2*G+5*N-6*M-1],[P,G],dict=True)[0]
press=sol[P]-(1-2*M+N)-sol[G]/3
print("mean pressure:", sp.simplify(press), "  G =", sol[G])
c=sp.Rational(1,16)
Fb=lambda Nv: (sp.Rational(5,6)*Nv-c)**2/(Nv-2*c*sp.Rational(5,6)*Nv+c**2)
print("F at N=3/4:", sp.nsimplify(Fb(sp.Rational(3,4))), " at N=1:", sp.nsimplify(Fb(1)))
dF=sp.diff(Fb(N),N); print("dF/dN sign on [3/4,1]:", [float(dF.subs(N,v)) for v in (0.75,0.85,1.0)])
import mpmath as mp
for Fv,lab in ((81/173,'P>=0'),(1369/2073,'P=1/3')):
    print(lab,"radius needed at n=9.2e-9:", (3*Fv/(4*mp.pi*9.2e-9))**(1/3.))
# front spreading: theta_free = d/ds log prod(1+s k_i); Jensen gap formula
ks=[k1,k2,k3]; tf=sum(k/(1+s*k) for k in ks)
print("theta_free = dlog(area):", sp.simplify(sp.diff(sp.log(sp.prod([1+s*k for k in ks])),s)-tf))
mu=(k1+k2+k3)/3; K=3*mu
gap=K/(1+s*K/3)-tf; claim=sum(s*(k-mu)**2/((1+s*mu)**2*(1+s*k)) for k in ks)
print("gap formula residual:", sp.simplify(gap-claim))
# transport: D(16S^2+U) with DS = box y - theta S, box y = f - g p, DU = U' S
DS=(fy-g*p)-th*S
print("transport residual:", sp.simplify(32*S*DS+sp.diff(U,y)*S-(-32*th*S**2-32*g*S*p)))
# plane front trace deficit 96 I sqrt(1-s^2): check 4-Theta = 4 y^8 + 32(Y'^2 ... ) integrated -> uses I; skip (A's Lean)
# Acceleration of the level-set congruence u = dy/S (flat, signature +--- ; checked in 1+2 dims):
# u^nu d_nu u_mu = h_mu^nu d_nu ln S, i.e. a = transverse gradient of ln S, because d^nu y d_nu d_mu y = (1/2) d_mu (S^2).
t,x1,x2=sp.symbols('t x1 x2',real=True); Y=sp.Function('Y')(t,x1,x2)
X=[t,x1,x2]; eta=sp.diag(1,-1,-1)
d=[sp.diff(Y,v) for v in X]; du=[sum(eta[i,i]*d[i]*d[i] for i in range(3))][0]
Sx=sp.sqrt(du)
u=[d[m]/Sx for m in range(3)]
acc=[sp.simplify(sum(eta[n,n]*u[n]*sp.diff(u[m],X[n]) for n in range(3))) for m in range(3)]
lnS=[sp.diff(sp.log(Sx),v) for v in X]
Dln=sum(eta[n,n]*u[n]*lnS[n] for n in range(3))
pred=[lnS[m]-u[m]*Dln for m in range(3)]
print("acceleration = transverse grad ln S residuals:", [sp.simplify(acc[m]-pred[m]) for m in range(3)])
