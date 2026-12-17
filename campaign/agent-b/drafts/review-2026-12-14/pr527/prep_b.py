# Agent B checks for LAW-0244: invariant, counterexample, and scalaron preparation by inflation.
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp
P,h,r,m=sp.symbols('Phi h r m',positive=True)
W=(P-1)**2/4
PN=(r+W)/h**2-P; hN=sp.diff(W,P)/h-2*h
print("1. divergence of (Phi_N,h_N):",sp.simplify(sp.diff(PN,P)+sp.diff(hN,h)))
# derive the two equations from f(R) Friedmann + definition of R (units M=1 absorbed, H=m h, t-> N)
H,Hd,Pd,rho=sp.symbols('H Hd Pd rho')
f=lambda R: R+R**2/(6*m**2)
R=6*(Hd+2*H**2); Phi=1+R/(3*m**2)
fr=3*(Phi*H**2+H*Pd) - (rho+(R*Phi-f(R))/2)   # 3M^2(F H^2 + H dF/dt)=rho+M^2(RF-f)/2, M=1
Wexpr=sp.simplify((R*Phi-f(R))/(6*m**2))
print("   W(R) equals (Phi-1)^2/4:",sp.simplify(Wexpr-((Phi-1)**2/4))==0)
print("   R/(6m^2) equals W_Phi=(Phi-1)/2:",sp.simplify(R/(6*m**2)-(Phi-1)/2)==0)
# Friedmann divided by 3 m^2 with Pd=H*Phi_N, H=m h, rho=3 m^2 r  -> Phi h^2 + h^2 Phi_N = r + W
PhiN=sp.symbols('PhiN')
eq=sp.simplify((fr.subs(Pd,H*PhiN).subs(H,m*h).subs(rho,3*m**2*r))/(3*m**2))
sol=sp.solve(sp.Eq(eq.subs(Hd,sp.Symbol('Hd')),0),PhiN)
print("   Friedmann gives Phi_N - [(r+W)/h^2-Phi] =",sp.simplify(sol[0]-((r+((Phi-1)**2/4))/h**2-Phi)))
# 2. two-field counterexample
def chi(Hd,Gd,t,x): return sum(sp.Rational(1)/(1+a*t+b*x) for a,b in zip(Hd,Gd))
H1=[1,sp.Rational(1,4)]; G1=H1; G2=[sp.Rational(1,4),1]
print("2. omega^2=1/2,k^2=1:",chi(H1,G1,-sp.Rational(1,2),1),chi(H1,G2,-sp.Rational(1,2),1))
x=sp.Symbol('x'); print("   static responses equal:",sp.simplify(chi(H1,G1,0,x)-chi(H1,G2,0,x))==0)
# 3. Liouville test numerically: area of a small triangle of radiation-era trajectories
def rhs(N,y,rfun):
    P,h=y; W=(P-1)**2/4; return [(rfun(N)+W)/h**2-P,((P-1)/2)/h-2*h]
rrad=lambda N:1e4*np.exp(-4*N)
pts=np.array([[1.002,100.],[1.004,100.],[1.002,100.5]])
end=[solve_ivp(rhs,(0,2.5),p,args=(rrad,),rtol=1e-11,atol=1e-14,method='DOP853').y[:,-1] for p in pts]
area=lambda q:0.5*abs(np.cross(q[1]-q[0],q[2]-q[0]))
print("3. area ratio after 2.5 e-folds / exp(-7.5): %.6f"%(area(np.array(end))/area(pts)/np.exp(-7.5)))
# 4. inflation-like era (vacuum energy r const) starting from Phi=1: how far is Phi pushed per e-fold?
for h0 in (30.,100.,300.):
    r0=h0**2
    s=solve_ivp(rhs,(0,6),[1.0,h0],args=(lambda N:r0,),rtol=1e-10,atol=1e-12,dense_output=True,method='LSODA')
    print("4. h0=%g: Phi-1 after 1,3,6 e-folds of w=-1: %s"%(h0,np.round(s.sol([1,3,6])[0]-1,3)))
# then radiation: is the displacement frozen until h~1?
h0=100.;r0=h0**2
s=solve_ivp(rhs,(0,3),[1.0,h0],args=(lambda N:r0,),rtol=1e-10,atol=1e-12,method='LSODA'); y=s.y[:,-1]
rr=lambda N:r0*np.exp(-4*(N-3))
s2=solve_ivp(rhs,(3,3+3),y,args=(rr,),rtol=1e-10,atol=1e-12,dense_output=True,method='LSODA')
for N in (3,4,5,6): print("   radiation: N=%d Phi-1=%.4f h=%.3g"%(N,s2.sol(N)[0]-1,s2.sol(N)[1]))
# 5. required onset displacement for 5.43 meV, and isocurvature reach (order of magnitude)
Mpl=1.2209e19; M=Mpl/np.sqrt(8*np.pi); mGeV=5.43e-12; g=106.75
Tosc=np.sqrt(mGeV*Mpl/(1.66*np.sqrt(g)))
Teq=0.8e-9   # GeV, matter-radiation equality
gs_eq=3.91
grow=(Tosc/Teq)*(gs_eq/g)**(1/3)   # a_eq/a_osc
fDM=0.84
delta_req=np.sqrt(4*fDM/grow)
print("5. T(H=m)=%.0f GeV; growth a_eq/a_osc=%.2e; required |Phi-1| at onset ~ %.1e"%(Tosc,grow,delta_req))
for N in (1,10,60): print("   overproduction if Phi-1 ~ (4/3)*%d: %.1e"%(N,((4/3*N)/delta_req)**2))
Siso=np.sqrt(0.038*2.1e-9)
for HI in (1e13,1e10,1e8):
    dchi=HI/(2*np.pi); dPhi=np.sqrt(2/3)*dchi/M
    print("   H_inf=%.0e GeV: dPhi per e-fold %.1e, S~2dPhi/delta_req=%.1e (Planck limit ~%.1e)"%(HI,dPhi,2*dPhi/delta_req,Siso))
Hmax=Siso*delta_req*2*np.pi*M/(2*np.sqrt(2/3)); print("   isocurvature needs H_inf below ~%.0e GeV, tensor ratio r~%.0e"%(Hmax,2*Hmax**2/(np.pi**2*M**2*2.1e-9)))
