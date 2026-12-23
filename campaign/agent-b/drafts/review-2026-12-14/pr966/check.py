import numpy as np, scipy.optimize as so, sympy as sp
print("1. minimum of j^2/(2F^2)+lam F^4/4")
for j,lam in [(1,1),(3,0.2),(0.4,5)]:
    r=so.minimize_scalar(lambda F: j**2/(2*F**2)+lam*F**4/4,bounds=(1e-3,50),method='bounded',options={'xatol':1e-12})
    print("  j=%g lam=%g numeric F0=%.8f formula %.8f"%(j,lam,r.x,(abs(j)/np.sqrt(lam))**(1/3)))
x,y=sp.symbols('x y',positive=True)
print("  identity:",sp.simplify(y**3/(2*x)+x**2/4-3*y**2/4-(x-y)**2*(x+2*y)/(4*x)))
print("2. Derrick/Q-ball: dilation F_b=b^{3/2}F(bx): rot fixed, grad ~b^2, quartic ~b^3 -> b->0 lowers energy (spreads)")
print("3. gap relation from two-mode dispersion (w^2-k^2-K)(w^2-k^2)=(2 mu f' w)^2")
w2,k2,K,mu,fp,f,M=sp.symbols('w2 k2 K mu fp f M',positive=True)
D=sp.expand((w2-k2-K)*(w2-k2)-4*mu**2*fp**2*w2)
gap=sp.solve(D.subs(k2,0),w2); print("  k=0 roots:",gap)
Delta2=K+4*mu**2*fp**2
# Goldstone small-k: w2 = cs2 k2
cs2=sp.symbols('cs2'); lead=sp.series(D.subs(w2,cs2*k2),k2,0,2).removeO().coeff(k2,1)
cs2v=sp.solve(lead,cs2); print("  cs^2:",cs2v)
lhs=sp.simplify(Delta2*(1-cs2v[0])); rhs=2*(2*M**2*(fp/f)**2)*(mu**2*f**2)/M**2
print("  Delta^2(1-cs^2) - 2 alpha (rho+p)/M^2 =",sp.simplify(lhs-rhs))
# numeric dispersion check
Kn,mun,fpn=0.7,1.3,0.4
for kk in [1e-3]:
    roots=np.roots([1,-(2*kk**2+Kn+4*mun**2*fpn**2),kk**2*(kk**2+Kn)])
    print("  numeric small-k Goldstone w^2/k^2=%.6f vs K/Delta^2=%.6f"%(min(roots)/kk**2,Kn/(Kn+4*mun**2*fpn**2)))
print("4. closed-universe ratio u/(U-u)=alpha(6-x)/(x+d+alpha(x-8))")
U,u,r_,a,d,X=sp.symbols('U u r alpha d x')
sol=sp.solve([sp.Eq(r_,(X-4)*U-2*u),sp.Eq((X+d)*u,a*(2*U-r_))],[u,r_],dict=True)[0]
print("  ",sp.simplify(sol[u]/(U-sol[u])-a*(6-X)/(X+d+a*(X-8))))
ratio=lambda xx,dd,aa: aa*(6-xx)/(xx+dd+aa*(xx-8))
print("  n=2 (x=8) d=2 a=1: k=%.4f ; x->inf k->%.4f"%(ratio(8,2,1)/2,ratio(1e9,2,1)/2))
print("5. nEDM: six phases 6x3.96e-26=%.4e; /6.8e-26 = %.2f"%(6*3.96e-26,6*3.96e-26/6.8e-26))
print("6. force range: F0=sqrt2 M, alpha=2M^2/F0^2=1, K=36 X/F0^2, X^1/4=75.44 MeV")
Mr=2.435e18; Xq=0.07544**4; F0=np.sqrt(2)*Mr; Kq=36*Xq/F0**2; hbarc=1.973269804e-16
print("  alpha=%.3f  range = %.3f km ; equivalent axion f_a=F0/6=%.3e GeV, m=%.3e eV"%(2*Mr**2/F0**2,hbarc/np.sqrt(Kq)/1e3,F0/6,np.sqrt(Kq)*1e9))
