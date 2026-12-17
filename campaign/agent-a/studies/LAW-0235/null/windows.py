from flow import *
from scipy.integrate import quad
def row(*args):print(*[f'{a:.8g}' for a in args])
def values(t):
    B,H,_,y,n,rho=bg(t,1000)
    return B*y[0],H/y[0],n[0]/H,rho[0],rho[1]
k=2.1424786
hc=1.973269804e-7
hbar=6.582119569e-16
Mlab=2.435e27
yr=365.25*86400
Mpc=3.085677581e22
ai,Fi,_,ri,rr=values(-span)
am,Fm,_,rm,rh=values(0.)
af=values(span)[0]
tau=quad(lambda t:values(t)[2],-span,span)[0]
dt=quad(lambda t:values(t)[2],-span,-span+.01)[0]
print('a_i a_m a_f F_i F_m proper total early, rhoL/rhoR, instantaneous H² lift g=1')
row(ai,am,af,Fi,Fm,tau,dt,rm/rh,3*Fm**2/rm)
for m in [1.44e-33,1.44e-33/Fm,.0049]:
    print('m, k_phys_i Mpc^-1, initial midpoint final wavelengths m, initial Mpc, early and full time s, full yr, early slope visible Ricci per s in SI curvature units, final R-driven Ricci in SI per unit contrast')
    row(m,k*m*Mpc/(ai*hc),*[2*np.pi*a*hc/(k*m) for a in (ai,am,af)],2*np.pi*ai*hc/(k*m*Mpc),dt*hbar/m,tau*hbar/m,tau*hbar/(m*yr),81.217522*(m/hc)**2*(m/hbar)/values(-span)[2],-.19192574*(m/hc)**2)
m=.0049
for M in [Mlab,Mlab/np.sqrt(p)]:
    T=(30*rm*(M*m)**2/(np.pi**2*106.75))**.25
    Taf=(2.348e-4/T)*(3.91/106.75)**(1/3)
    print('M, T GeV, entropy redshift factor, massless f0 at k* in Hz, f0 at omega=100 H, Lambda eV, T/Lambda')
    cutoff=(m*m*M*np.sqrt(p))**(1/3)
    row(M,T/1.e9,Taf,k*m/am/(2*np.pi*hbar)*Taf,100*Fm*m/(2*np.pi*hbar)*Taf,cutoff,T/cutoff)
print('standard-equivalent temperature for midpoint Fm and Mlab, GeV')
row(np.sqrt((Fm*m)*Mlab/np.sqrt(np.pi**2*106.75/90))/1.e9)
print('dilute expansion g=1,1/p, fractions')
row(*[(1+eref[1]/eref[0])/g for g in (1,1/p)],eref[1]/sum(eref))
