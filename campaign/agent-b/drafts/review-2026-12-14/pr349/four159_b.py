"""Agent B check of LAW-0159's four-field model W = D(U+C) + h(V + B[n=4]) + h^2[n=6]:
critical point, W value, Hessian determinant, and survival under a random small
R-preserving perturbation (terms of R-charge 2 mod n built from D:2, h:-2, U:0, V:4)."""
import sympy as sp, itertools, random
D,h,U,V=sp.symbols('D h U V'); Bc,Cc=sp.Rational(3,7),sp.Rational(-5,11)
X=[D,h,U,V]
for n in (4,6,10):
    W=D*(U+Cc)+h*(V+(Bc if n==4 else 0))+(h**2 if n==6 else 0)
    sol={D:0,h:0,U:-Cc,V:(-Bc if n==4 else 0)}
    grad=[sp.diff(W,v).subs(sol) for v in X]
    H=sp.hessian(W,X).subs(sol)
    # R-allowed monomials up to total degree 3 (charges mod n), excluding those already present
    ch={D:2,h:-2,U:0,V:4}
    rng=random.Random(n); pert=0
    for e in itertools.product(range(4),repeat=4):
        if 0<sum(e)<=3 and sum(c*k for c,k in zip(e,ch.values()))%n==2%n:
            pert+=sp.Rational(rng.randint(-9,9),1000)*sp.prod([v**k for v,k in zip(X,e)])
    Wp=W+pert
    eqs=[sp.diff(Wp,v) for v in X]
    nsol=sp.nsolve(eqs,X,[sol[v] for v in X])
    Wval=Wp.subs(dict(zip(X,list(nsol))))
    print(f'n={n}: grad at point {grad}, W={W.subs(sol)}, det Hessian={H.det()}; '
          f'perturbed critical point (D,h,U,V)={[round(float(t),6) for t in nsol]}, W={float(Wval):.2e}')
