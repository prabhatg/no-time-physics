import sympy as sp
from itertools import combinations
p=sp.Rational('0.0086543123993'); r=1-2*p; c=p/r
def e(vals,k):
    return sum(sp.prod(cmb) for cmb in combinations(vals,k)) if k>0 else 1
a3,a4=sp.symbols('a3 a4')
l=sp.symbols('l1:5')   # eigenvalues of S
H=[x-1 for x in l]; K=[-h for h in H]
# 1. convention: U2,U3,U4 (dRGT traces) = 2e2, 6e3, 24e4
tr=lambda k: sum(x**k for x in K)
U2=tr(1)**2-tr(2); U3=tr(1)**3-3*tr(1)*tr(2)+2*tr(3)
U4=tr(1)**4-6*tr(1)**2*tr(2)+3*tr(2)**2+8*tr(1)*tr(3)-6*tr(4)
print("U2-2e2,U3-6e3,U4-24e4:",[sp.expand(U2-2*e(K,2)),sp.expand(U3-6*e(K,3)),sp.expand(U4-24*e(K,4))])
print("so a3=3 alpha3, a4=12 alpha4; 1+3alpha3=1+a3, alpha3+4alpha4=(a3+a4)/3")
for (x,y) in [(-1,1),(-1,5)]:
    print(f"  (a3,a4)=({x},{y}): 1+3al3={1+x}, al3+4al4={sp.Rational(x+y,3)}, A=-1-a3={-1-x}, B=a3+a4={x+y}")
# 2. leaf stress polynomial: V - l_i dV/dl_i = -(e1'+A e2'+B e3') of the other three H's
V=e(K,2)+a3*e(K,3)+a4*e(K,4)
A=-1-a3; B=a3+a4
Ho=H[1:]
lhs=sp.expand(V-l[0]*sp.diff(V,l[0])); rhs=sp.expand(-(e(Ho,1)+A*e(Ho,2)+B*e(Ho,3)))
print("leaf stress = -(e1+A e2+B e3) of other three:",sp.simplify(lhs-rhs)==0)
# 3. hub dual: sqrt(g)V(S)=sqrt(f)*V/detS; write in mu=1/l, G=mu-1
mu=sp.symbols('m1:5'); sub={l[i]:1/mu[i] for i in range(4)}
Vt=sp.expand(sp.together(V.subs(sub)*sp.prod(mu)))
G=[m-1 for m in mu]
lhs2=sp.expand(Vt-mu[0]*sp.diff(Vt,mu[0])); Go=G[1:]
At=1-A; Bt=1-2*A+B
rhs2=sp.expand(-(e(Go,1)+At*e(Go,2)+Bt*e(Go,3)))
print("hub dual coefficients 1-A, 1-2A+B:",sp.simplify(lhs2-rhs2)==0)
# 4. C matrix, angular excess coefficient
s=[1-p,-p]; Sig=sum(s)
C=sp.Matrix(2,2,lambda i,j:(s[i] if i==j else 0)+c/3*(s[i]+s[j]+(Sig if i==j else 0)))
print("C_RR == -2p(1-p)/(3r):",sp.simplify(C[1,1]+2*p*(1-p)/(3*r))==0, " C_LL=",sp.N(C[0,0],10))
print("leading angular coefficient 2(1-p)/3 =",sp.N(2*(1-p)/3,10))
Km=sp.eye(2)+c*sp.ones(2,2)
ev=[sp.N(x,15) for x in (Km.inv()*C).eigenvals()]
print("eig K^-1 C:",ev)
lo,hi=min(ev),max(ev)
# need (1-A)*lam in [-p,1-p] for both eigenvalues (one negative, one positive)
bounds=[(-p)/hi,(1-p)/hi,(1-p)/lo,(-p)/lo]
print("1-A in [%.11f, %.11f]  (A: -.00872978858, .99999143302)"%(max(sp.N(-p/hi),sp.N((1-p)/lo)),min(sp.N((1-p)/hi),sp.N(-p/lo))))
# 5. unequal-link lower bound: min_H max(|a-H|,|a-(1+2c/3)H|) = ac/(3+c)
a=1-p; Hs=3*a/(3+c)
print("minimax:",sp.N(abs(a-Hs),12),sp.N(abs(a-(1+2*c/3)*Hs),12),sp.N(a*c/(3+c),12))
# 6. dense core
d,T,bb=sp.symbols('delta T b')
J=1+2*A*d+B*d**2; W=1+A*d
print("2W-J =",sp.factor(sp.expand(2*W-J)))
print("delta(A+B delta) - J/2 at B delta^2=1:",sp.simplify((d*(A+B*d)-J/2).subs(B,1/d**2).subs(a3,-1-A)))
for (x,y) in [(-1,5)]:
    Av=-1-x; Bv=x+y; dv=-1/sp.sqrt(Bv); bv=1+dv
    print(f"  k=4: delta={dv}, K_LL/T={6*(Av+Bv*dv)/bv**3}, G_LL/T={-2*Bv*dv/bv}")
