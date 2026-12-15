"""B check of the LAW-0177 locality/excitation theorem exponents and its loophole.
Inputs (A's statements): parent intensity R, retention p=h^-4/R; detector density weight
p^2 * (8/(3h^4)); remote-pulse insertion difference on a pair shell of measure ~h^4;
integrated action weight p^3; each leg integrates to O(h^2)."""
import sympy as sp
h,p,R,eps=sp.symbols('h p R epsilon',positive=True)
Rsub=h**-4/p
var=sp.simplify(((p**2*h**-4)**2*R**2*h**4).subs(R,Rsub))
print('variance scaling',var,'-> locality needs p=o(h^6)')
E=sp.simplify((p**6*R**3*h**4).subs(R,Rsub))
print('electric bill scaling',E)
print('with p=eps*h^6:',sp.simplify(E.subs(p,eps*h**6)),'-> o(h^10)')
Edrop=sp.simplify(E/p**2)
print('loophole: drop last p (action x 1/p, bill x 1/p^2):',Edrop)
pR=sp.simplify(Rsub.subs(p,p)) 
p12=sp.solve(sp.Eq(h**-4/p,h**-12),p)[0]
print(' at R=h^-12: p =',p12,'; variance',sp.simplify(var.subs(p,p12)),'; bill',sp.simplify(Edrop.subs(p,p12)))
print(' equivalent to bare action coefficient kappa_eff = kappa/p =',sp.simplify(1/p12),'* kappa, i.e. one unit per hidden parent site')
