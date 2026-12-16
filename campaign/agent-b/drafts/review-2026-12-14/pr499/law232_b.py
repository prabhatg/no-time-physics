# Agent B independent checks of LAW-0232 (written from the stated equations, not A's code)
from fractions import Fraction as F
import sympy as sp
p=F(86543123993,10**13); r=1-2*p
def solve(yL,yR,n):
    x=(p/r)*((yL**3-1)+(yR**3-1))
    e=[p*y**(n-2)*(x-3*y+3*y*y) for y in (yL,yR)]
    # differentiate: unknowns x', yL', yR'; e' = -n e
    X,a,b=sp.symbols('X a b')
    eqs=[sp.Eq(X,sp.Rational(1)*(p/r)*3*(yL**2*a+yR**2*b))]
    for y,yp,ei in ((yL,a,e[0]),(yR,b,e[1])):
        eqs.append(sp.Eq(X,(-n*ei*y**(2-n)+ei*(2-n)*y**(1-n)*yp)/p+3*yp-6*y*yp))
    sol=sp.solve(eqs,[X,a,b],dict=True)[0]
    xp=F(str(sol[X])); ys=[F(str(sol[a])),F(str(sol[b]))]
    out=[]
    for y,yp,ei in zip((yL,yR),ys,e):
        N=y+yp
        R=(4*x+xp+2*x*yp/y)/(y*N)
        trace=(4-n)*ei*y**(-n)/p+3*(1/N+3/y-4)
        Rf=4*x+xp; Df=-x-xp/2
        rel=(1/y)**2*Rf-2*(1/y)*(1/N-1/y)*Df
        out.append(dict(e=ei,N=N,R=R,trace=trace,rel=rel))
    return x,xp,out
x,xp,o=solve(F(1),F(1003,1000),4)
print("x =",float(x)," x' =",float(xp))
for side,d in zip("LR",o):
    print(side,"e=%.7e N=%.8f R/s=%+.8e trace-R=%s center-rel-R=%s"%(float(d['e']),float(d['N']),float(d['R']),d['trace']-d['R'],d['rel']-d['R']))
# local null average identity R=3N-4D0 (symbolic Ricci)
Ric=sp.Matrix(4,4,lambda i,j: sp.Symbol('R%d%d'%(min(i,j),max(i,j))))
eta=sp.diag(-1,1,1,1); u=sp.Matrix([1,0,0,0])
D0=(u.T*Ric*u)[0]
ks=[sp.Matrix([1]+[s if k==j else 0 for k in range(3)]) for j in range(3) for s in (1,-1)]
Nn=sum((k.T*Ric*k)[0] for k in ks)/6
Rs=sum(eta[i,i]*Ric[i,i] for i in range(4))
print("R-(3N-4D0) =",sp.simplify(Rs-(3*Nn-4*D0)))
# Fierz-Pauli massive mode: linear Ricci scalar vanishes given dh=d(tr h)
k=sp.symbols('k0:4'); h=sp.Matrix(4,4,lambda i,j: sp.Symbol('h%d%d'%(min(i,j),max(i,j))))
kk=sp.Matrix(k); ku=eta*kk  # k^mu
divh=h*ku  # k^mu h_{mu nu}
trh=sum(eta[i,i]*h[i,i] for i in range(4))
Rlin=-(ku.T*h*ku)[0]+(kk.T*eta*kk)[0]*trh   # R_lin(k) = -k^mu k^nu h_mu_nu + k^2 h
# impose k^mu h_mu nu = k_nu h  (FP constraint): then k^mu k^nu h = k^2 h
print("FP: R_lin given constraint =",sp.simplify((-(ku.T*(kk*trh))[0]+(kk.T*eta*kk)[0]*trh)))
