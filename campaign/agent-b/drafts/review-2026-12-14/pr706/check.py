import numpy as np, sympy as sp
from scipy.special import j0
print("== 1. Weyl/Dicke cancellation in 2D (symbolic)")
O,a,b,l,r0,m2,g2,L=sp.symbols('Omega alpha beta lambda rho0 m2 g2 Lam',positive=True)
rho=r0/O**2
print(" mass coeff sqrt(-g) m^2 =",sp.simplify(O**2*a*rho)," gauge coeff sqrt(-g) g^ac g^bd/g^2 =",sp.simplify(O**2*O**-4/(b*rho))," vacuum =",sp.simplify(O**2*l*rho))
print("== 2. Ordering coefficients C_k on the unit square, independent grid integration")
n=1200; s=(np.arange(n)+.5)/n; U,V=np.meshgrid(s,s,indexing='ij')
u=2*U-1; v=2*V-1; t=(u+v)/2; x=(u-v)/2
def Ck(w,K=9):
    p=w/w.mean(); F=np.ones_like(p); out=[1.0,1.0]
    for k in range(2,K):
        G=p*F/n/n
        F=np.cumsum(np.cumsum(G,0),1)-G/2   # strict-past approximation
        out.append((p*F).mean())
    return np.array(out)
res={}
for name,w in (('flat',np.ones_like(t)),('temporal',(1+3*t*t/5)**2),('spatial',(1+3*x*x/5)**2)):
    C=Ck(w); res[name]=C
    T1=sum((-1)**k*c for k,c in enumerate(C))
    print(f" {name:9s} mean w {w.mean():.6f} C2 {C[2]:.6f} C3 {C[3]:.6f} T(mu=1) {T1:.6f}")
print(" exact: mean w 153/125 =",153/125," C2 temporal",1099979/3932712," spatial",866377/3932712," sum",(1099979+866377)/3932712)
print(" flat C2 1/4, C3 1/36, T(1)=J0(2)=",j0(2))
print(" Delta T(1) grid:",sum((-1)**k*(res['temporal'][k]-res['spatial'][k]) for k in range(9))," (A: .04595871)")
print("== 3. Number = volume separates the two universes")
# small causal interval of coordinate size .1 centred at (t,x); proper volume ratio = mean Omega^2 over it
for (tc,xc) in ((.6,0),(0,.6),(0,0)):
    sel=(abs(t-tc)+abs(x-xc))<.1
    vt=np.mean(((1+3*t*t/5)**2)[sel]); vs=np.mean(((1+3*x*x/5)**2)[sel])
    print(f" interval at t={tc},x={xc}: proper volume temporal/flat {vt:.4f}, spatial/flat {vs:.4f}, ratio {vt/vs:.4f}")
print(" With Poisson sprinkling in proper volume (number = volume) the expected event counts in these")
print(" intervals differ by these ratios, so counting alone tells the universes apart. A's identical orders")
print(" need rho = rho0/Omega^2, i.e. giving up number = volume.")
