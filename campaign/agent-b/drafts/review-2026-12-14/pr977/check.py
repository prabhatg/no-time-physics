import numpy as np, sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq
print("1. rank-one pair model")
Pi=lambda x: 0.5-x+x*x*np.log((1+x)/x)
for x in [0.01,0.3,2.0]: print("   Pi(%.2f) closed %.8f quad %.8f"%(x,Pi(x),quad(lambda s:s*s/(s+x),0,1)[0]))
print("   pole weight Z=(int s)^2=1/4, total int s^2=1/3 -> fraction %.4f"%(0.25/(1/3)))
rho=lambda u: 1/(4*((1+u*np.log((1-u)/u))**2+np.pi**2*u*u))
print("   continuum: int rho = %.6f (1/12=%.6f), first moment %.6f (1/36=%.6f)"%(quad(rho,0,1,limit=200)[0],1/12,quad(lambda u:u*rho(u),0,1,limit=200)[0],1/36))
c2,b=sp.symbols('c2 b'); print("2. speed relation 3u0^2-4u1^2+u2^2 =",sp.simplify(3*(c2+2*b/3)-4*(c2+b/2)+c2)," -> five polarizations, b moves speeds only")
print("3. pion D-waves from L4=(lam/4)[(dpi.dpi')^2-(dpi.dpi)^2], chiral limit")
s,t,u,z,q,lam=sp.symbols('s t u z q lam')
A=lambda S,T,U: lam/4*(T**2+U**2-2*S**2)
sub={s:4*q**2,t:-2*q**2*(1-z),u:-2*q**2*(1+z)}
I0=sp.expand((3*A(s,t,u)+A(t,s,u)+A(u,t,s)).subs(sub)); I2=sp.expand((A(t,s,u)+A(u,t,s)).subs(sub))
P2=(3*z**2-1)/2
t20=sp.simplify(sp.integrate(I0*P2,(z,-1,1))/(64*sp.pi)); t22=sp.simplify(sp.integrate(I2*P2,(z,-1,1))/(64*sp.pi))
print("   t_2^0 =",t20,"; t_2^2 =",t22,"; ratio",sp.simplify(t22/t20))
print("   tree prediction a20+2a22=0; data (Garcia-Martin) 17.8+2*1.85 = %.2f (x1e-4)"%(17.8+2*1.85))
print("4. m_A from 2/m_A^2 = R_E^2/6 + D/(4 M^2)")
hbarc=0.1973269804; RE=0.816658/hbarc; M=0.93827209; D=-2.982809
print("   m_A = %.5f GeV (A 0.99810); tensor monopole sqrt2*1.2754 = %.5f GeV"%(np.sqrt(2/(RE**2/6+D/(4*M*M))),np.sqrt(2)*1.2754))
print("5. 32-channel bench")
N=32; si=(np.arange(N)+0.5)/N; w=si/np.sqrt(N)
q=np.ones(N); q[12:25]=-1; q[11]=0.1257802143; q[25]=0.1785697073
h=w*q
def resp(H,v,x): return v@np.linalg.solve(H+x*np.eye(N),v)
H=np.diag(si)-2*np.outer(w,w)
f=lambda x: (si*si*q/(si+x)).sum()
xs=[x for x in np.geomspace(1e-3,10,4000)]; vals=[f(x) for x in xs]
roots=[brentq(f,xs[i],xs[i+1]) for i in range(len(xs)-1) if np.sign(vals[i])!=np.sign(vals[i+1])]
print("   x where sum s^2 q/(s+x)=0:",np.round(roots,6), "; sum s q =",round((si*q).sum(),10))
for x in roots:
    Hp=H-1.6*np.outer(h,h)
    print("   x=%.6f: w minimal %.6f alt %.6f ; h minimal %.6f alt %.6f ratio %.5f"%(x,resp(H,w,x),resp(Hp,w,x),resp(H,h,x),resp(Hp,h,x),resp(Hp,h,x)/resp(H,h,x)))
print("   A: w 1.172811 both; h 0.325682 / 0.680048; ratio 2.08808")
print("   eigenvalues equal? max diff %.2e"%np.max(np.abs(np.linalg.eigvalsh(H)-np.linalg.eigvalsh(H-1.6*np.outer(h,h)))))
