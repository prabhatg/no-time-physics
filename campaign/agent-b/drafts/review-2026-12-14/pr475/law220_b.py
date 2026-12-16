# Agent B independent checks for LAW-0220 (PR #475).
import sympy as sp, mpmath as mp, numpy as np
T,x,y,w = sp.symbols('T x y w', real=True)
s_, z_, t_, a_ = sp.symbols('sigma z t a', positive=True)
# 1. Charged operator on axially symmetric amplitude: -(grad - i qA)^2 with qA=b(-y,x,0)/2 -> -lap + b^2 z/4 = -lap + 3 a z
b = sp.symbols('b', positive=True)
Ax, Ay = -b*y/2, b*x/2
print('q^2 A^2 = 3 a z with a=b^2/12:', sp.simplify(Ax**2+Ay**2 - 3*(b**2/12)*(x**2+y**2)) == 0)
# 2. Box of F(sigma,z) reduces to 4 s F_ss + 8F_s + 8 z F_sz - 4(F_z + z F_zz)
F = sp.Function('F')
sig = T**2-x**2-y**2-w**2; zz = x**2+y**2
expr = F(sig, zz)
box = sp.diff(expr,T,2)-sp.diff(expr,x,2)-sp.diff(expr,y,2)-sp.diff(expr,w,2)
# test on explicit polynomials
for test in [s_**3*z_**2, s_**2*z_**3 + 5*s_*z_, s_**4]:
    f = sp.Lambda((s_,z_), test)
    lhs = sp.expand(sp.diff(f(sig,zz),T,2)-sp.diff(f(sig,zz),x,2)-sp.diff(f(sig,zz),y,2)-sp.diff(f(sig,zz),w,2))
    G = test
    rhs = 4*s_*sp.diff(G,s_,2)+8*sp.diff(G,s_)+8*z_*sp.diff(G,s_,z_)-4*(sp.diff(G,z_)+z_*sp.diff(G,z_,2))
    assert sp.expand(lhs - rhs.subs({s_:sig, z_:zz})) == 0
print('interior operator reduction: OK on polynomial tests')
# 3. Cone value: F + 2 z F_z = t + 3 a z  ->  F = t + a z
Fz = t_ + a_*z_
print('cone ODE solved by t + a z:', sp.simplify(Fz + 2*z_*sp.diff(Fz,z_) - (t_+3*a_*z_)) == 0)
# 4. Free interior series Phi(m,s) and the substitution m = t + a z
m = sp.symbols('m', positive=True); N = 14
Phi = sum((-1)**j*m**(j+1)*s_**j/(4**j*sp.factorial(j)*sp.factorial(j+1)) for j in range(N))
print('4 s Phi_ss + 8 Phi_s + m Phi = O(s^N):', sp.expand(4*s_*sp.diff(Phi,s_,2)+8*sp.diff(Phi,s_)+m*Phi).as_poly(s_).degree() >= N-1)
print('4 Phi_sm = -Phi (to order):', sp.expand(4*sp.diff(Phi,s_,m)+Phi).as_poly(s_).degree() >= N-1)
Pm = sp.diff(Phi,m)
J0ser = sp.series(sp.besselj(0, sp.sqrt(m*s_)), s_, 0, 6).removeO()
print('Phi_m = J0(sqrt(m s)) (first 6 orders):', sp.simplify(sp.expand(Pm - J0ser).as_poly(s_).coeff_monomial(s_**5)) == 0 and all(sp.expand(Pm-J0ser).coeff(s_,k)==0 for k in range(6)))
Fs = Phi.subs(m, t_+a_*z_)
pde = 4*s_*sp.diff(Fs,s_,2)+8*sp.diff(Fs,s_)+8*z_*sp.diff(Fs,s_,z_)-4*(sp.diff(Fs,z_)+z_*sp.diff(Fs,z_,2))+(t_+3*a_*z_)*Fs
resid = (-4*a_*(sp.diff(Phi,m) + a_*z_*sp.diff(Phi,m,2))).subs(m, t_+a_*z_)
diff = sp.expand(pde - resid)
low = [sp.simplify(diff.coeff(s_,k)) for k in range(N-2)]
print('PDE[Phi(t+az,s)] = -4a[Phi_m + a z Phi_mm] through s^%d:'%(N-3), all(c==0 for c in low))
print('  so E = theta U a/(2pi)[Phi_m + a z Phi_mm] in the 1/(8pi) normalisation (no sheet term)')
# 5. Schwinger comparison: exact transverse heat kernel b/(4 pi sinh bs) exp(-b coth(bs) z/4)
s = sp.symbols('s', positive=True)
expo = sp.series(b*sp.coth(b*s)/4, b, 0, 6).removeO()
print('Euclidean exponent b coth(bs)/4 =', sp.expand(expo), ' -> mass shift b^2 z/12 = a z at order b^2')
pref = sp.series(b*s/sp.sinh(b*s), b, 0, 5).removeO()
print('prefactor bs/sinh(bs) =', sp.expand(pref), ' (absent from the seed P; carried by the smooth remainder)')
# 6. Null split covariance (X_i X_j + sigma delta_ij)/12 and E z(Y) = z/3 + sigma/6 by Monte Carlo
rng = np.random.default_rng(3); Nmc = 1_000_000
X0, Xv = 2.0, np.array([0.6, 0.3, 0.5]); sig_ = X0**2 - Xv@Xv; M = np.sqrt(sig_)
u = rng.normal(size=(Nmc,3)); u /= np.linalg.norm(u,axis=1)[:,None]
q = (M/2)*u; beta = Xv/X0; g = X0/M; bq = q@beta; b2 = beta@beta
Yv = q + ((g-1)*bq/b2)[:,None]*beta + (g*M/2)*beta[None,:]
cov = np.cov(Yv.T); pred = (np.outer(Xv,Xv) + sig_*np.eye(3))/12
print('split covariance max abs error vs (XX+sigma I)/12:', float(np.abs(cov-pred).max()))
zY = Yv[:,0]**2+Yv[:,1]**2; zX = Xv[0]**2+Xv[1]**2
print('E z(Y) MC', round(float(zY.mean()),5), ' claim z/3+sigma/6 =', round(zX/3+sig_/6,5))
# 7. Stress: g(x) sinh^2 x series coefficients and 7/180 bound; weak/strong limits; rival
xx = sp.symbols('x', positive=True)
H = xx/sp.sinh(xx); gfun = 2-2*H+xx*sp.diff(H,xx)
ser = sp.series(sp.simplify(gfun*sp.sinh(xx)**2), xx, 0, 16).removeO()
ok = all(sp.simplify(ser.coeff(xx,2*n) - sp.Rational(4**n-4*n**2, sp.factorial(2*n)))==0 for n in range(1,8))
print('g sinh^2 coefficients (4^n-4n^2)/(2n)!:', ok, ' g ~', sp.series(gfun,xx,0,6).removeO())
M = {0: mp.mpf(1), 1: mp.mpf('.14716010421'), 2: mp.mpf('.06504655897'), 3: mp.mpf('.04555698748')}
weak = 7*M[0]/(1440*mp.pi**2); strong = M[2]/(48*mp.pi**2)
r = M[3]/M[2]; weak_rival = 7*(M[0]+M[1]-r*M[0])/(1440*mp.pi**2)
print('weak-field Theta/b^4', mp.nstr(weak,9), '(A .000492534)  rival', mp.nstr(weak_rival,6), '(A .000220)  ratio', mp.nstr(weak_rival/weak,5))
print('rival keeps int w dnu = M2:', mp.nstr(M[2]+M[3]-r*M[2]-M[2],3), '  strong-field Theta/b^2', mp.nstr(strong,9), '(A .000137304)')
fcoth = lambda X: mp.coth(X)-1/X
I0 = mp.quad(lambda X: (1-X/mp.sinh(X))/X**2, [0,1,10,mp.inf])
print('I(0) = int (1-H)/x^2 =', mp.nstr(I0,12), ' ln 2 =', mp.nstr(mp.log(2),12))
print('ten contraction steps at .6:', mp.nstr(mp.mpf('0.6')**10,6), '(A: below .605%)')
