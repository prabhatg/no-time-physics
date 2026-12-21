import sympy as sp
a,lam,b,H,f,P,k=sp.symbols('a lambda beta H f P k')
print("1. Khronometric G_cosm/G_N = (2-a)/(2+beta+3 lambda) (Blas-Pujolas-Sibiryakov convention)")
sol=sp.solve(sp.Eq((2-a)/(2+3*lam),1-2*a),lam)[0]
print("   At beta=0, G_cosm/G_N = 1-2a = 1+alpha1/2 exactly when lambda =",sp.simplify(sol),"; a=1e-5 gives lambda =",sp.nsimplify(sol.subs(a,sp.Rational(1,10**5))),"(A: 1/99998)")
print("   Away from that branch the relation changes, e.g. lambda=1/399998 gives G_cosm/G_N =",sp.N(((2-a)/(2+3*lam)).subs({a:1e-5,lam:1/399998}),10))
print("2. Clock threshold: delta_k = 5/2 (H-f) + (k-6) P; with H=f, delta_k = (k-6)P, zero at k=6.")
print("   A's record table crosses k=6 between 5 records (5.913) and 6 records (6.139).")
print("3. LAGEOS: |alpha1| < 43 ppm with alpha1=-4a gives a < %.3g, i.e. m=a/4 < %.4g (A 2.6875e-6)"%(43e-6/4,43e-6/16))
