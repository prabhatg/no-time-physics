"""Agent B independent checks of LAW-0165 (PR #361). Own code; floats via numpy RK4, sympy for algebra."""
import numpy as np, sympy as sp
print("== 1. Consistency identity: symbolic derivation ==")
n,M,H0,c,g=sp.symbols('n M H0 c g',positive=True)
phi=sp.Function('phi')(n); E=sp.Function('E')(n)
# single canonical field, n=ln(1+z): dn/dt=-H => phidot=-H0*E*phi'
phidot=-H0*E*sp.diff(phi,n)
# continuity rho' = 3*phidot^2 (n increases into the past); D=rho_DE/(3 M^2 H0^2)
Dp=3*phidot**2/(3*M**2*H0**2)
Bp=c*sp.diff(phi,n)                      # any observable linear in phi, constant coupling
ratio=sp.simplify(Dp/(E*Bp)**2)
print("D'/(E B')^2 =",ratio,"-> independent of n:",sp.diff(ratio,n)==0)
print("same structure for ln(alpha): LAW-0163 eta(1+w) relation is the alpha-channel instance")
print("== 2. Trial history (own RK4, shooting on flatness) ==")
Om,Or,B=0.3,9e-5,0.7
def run(C,N=60000,record=False):
    # units Mbar=1,H0=1 -> rho_c0=3; f=Mbar; V=3*B*(1-cos th)
    x0,x1=np.log(1/1100.),0.0; h=(x1-x0)/N
    def f(x,y):
        th,p=y; a=np.exp(x)
        rho=3*(Om*a**-3+Or*a**-4)+0.5*p*p+3*B*(1-np.cos(th))+C
        H=np.sqrt(rho/3.)
        return np.array([p/H,(-3*H*p-3*B*np.sin(th))/H]),H
    y=np.array([np.pi/2,0.0]); x=x0; out=[]
    for i in range(N):
        k1,H=f(x,y); k2,_=f(x+h/2,y+h/2*k1); k3,_=f(x+h/2,y+h/2*k2); k4,_=f(x+h,y+h*k3)
        if record: out.append((x,y[0],y[1],H))
        y=y+h/6*(k1+2*k2+2*k3+k4); x+=h
    _,H=f(x,y); out.append((x,y[0],y[1],H))
    return y,H,np.array(out)
lo,hi=0.0,0.5
for _ in range(50):
    C=(lo+hi)/2; y,H,_=run(C,8000)
    (lo,hi)=(C,hi) if H<1 else (lo,C)
C=(lo+hi)/2; y,H,tr=run(C,60000,True)
th0,p0=y; K=0.5*p0**2; V=3*B*(1-np.cos(th0)); rhoDE=K+V+C
print("H today",H,"  offset fraction C/rho_c",C/3)
print("delta0 = pi/2-theta0 =",np.pi/2-th0)
print("1+w_DE =",2*K/rhoDE,"  1+w_axion alone =",2*K/(K+V))
alpha=1/137.; deg=180/np.pi
x=tr[:,0]; th=tr[:,1]; pp=tr[:,2]; Hh=tr[:,3]
z=np.exp(-x)-1
def beta(zz): return -alpha/(4*np.pi)*(th0-np.interp(np.log(1/(1+zz)),x,th))*deg
for zz in (1099,7,1): print(f"beta(z={zz}) deg = {beta(zz):.6f}")
print("tomographic ratio (b1099-b7)/(b1099-b1) =",(beta(1099)-beta(7))/(beta(1099)-beta(1)))
print("required multiplier to reach 0.35 deg:",0.35/beta(1099))
# identity along the trial: D'/(E beta')^2 constant
nn=-x[::-1]; E_=Hh[::-1]; thn=th[::-1]; pn=pp[::-1]
rhoDEn=0.5*pn**2+3*B*(1-np.cos(thn))+C
D=rhoDEn/3; Dp=np.gradient(D,nn); bp=np.gradient(-alpha/(4*np.pi)*(-thn),nn)
sel=(nn<2.0)&(nn>0.01); r=Dp[sel]/(E_[sel]*bp[sel])**2
print("D'/(E beta')^2 over 0<z<6.4: min %.6g max %.6g (expect (2pi/alpha)^2*4/3? ->)"%(r.min(),r.max()),
      (4*np.pi/alpha)**2/3)
print("== 3. Observability of the identity ==")
print("beta'(today) deg per ln(1+z):",np.gradient(-alpha/(4*np.pi)*(-thn)*deg,nn)[1])
print("== 4. Axion numbers ==")
Mb=2.435e18; I=25
fS=Mb/(2*np.sqrt(2)*np.pi*I); print("f_S GeV",fS)
chi=(75e-3)**4; mA=np.sqrt(chi)/fS*1e9; print("m_a eV (chi^1/4=75MeV)",mA,"  with 75.5MeV/5.70ueV scaling:",5.70e-6*1e12/fS)
rho=2.5e-11; Mev=2.435e27; H0ev=np.sqrt(rho/(3*0.7*Mev**2)); print("H0 eV",H0ev,"m_a/H0",mA/H0ev)
Cg=8/3-1.92
dth=H0ev*np.sqrt(6)*Mev*np.log(1100)/np.sqrt(chi*1e36)
print("Hubble-light bound deg",alpha*Cg/(4*np.pi)*dth*deg)
Mst=2e25
for b in (42,18,54): print("extra action b=%d:"%b, np.log(Mst**4/rho)-2*np.pi*I*4/b)
S=np.log(Mst**4/rho); t=S/(2*np.pi); fd=np.sqrt(1.5)/(2*np.pi*t)
print("primitive action S",S," t",t," f_diag/Mbar",fd," f_diag*S/Mbar",fd*S,"(=sqrt(3/2): saturates axion WGC f S <~ Mbar)")
print("== 5. Trial vs axion WGC and hilltop tuning ==")
for fM in (1.0,fd,1/S):
    m2=3*B/fM**2   # |V''| at extrema in H0^2 units, rho_c=3
    mu=np.sqrt(m2)
    print(f"f/Mbar={fM:.5f}: |m^2|/H0^2 at extrema = {m2:.4g}; WGC needs S<~{1/fM:.4g}; tachyonic growth e^(mu*t) with mu~{mu:.4g} H0 over ~1/H0 -> tuning ~e^-{mu:.3g} = 10^-{mu/np.log(10):.3g}")
