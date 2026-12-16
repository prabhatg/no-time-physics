from sympy import Poly,binomial,symbols,series,cancel,gcd
w=symbols('w')
for n in [7,8,10]:
 p=sum(binomial(n,j)*w**j for j in range(5))
 f=p/(1+w)**n
 assert series(f,w,0,6).removeO()==1-binomial(n,5)*w**5
 assert (1/(1+w)**n).diff(w).subs(w,0)==-n
 S=cancel(f/f.subs(w,-w))
 assert cancel(S*S.subs(w,-w))==1
 assert Poly(p,w).count_roots()==0
 # quartic Hurwitz inequalities put all roots strictly in the left half-plane
 a,b,c,d,e=Poly(p,w).all_coeffs()
 assert min(a,b,c,d,e,b*c-a*d,b*c*d-a*d*d-b*b*e)>0
 assert gcd(Poly(p.subs(w,-w),w),Poly(p*(1-w)**n,w)).degree()==0
 print(n,'determinants',b*c-a*d,b*c*d-a*d*d-b*b*e,'uncanceled poles',4)
