import numpy as np
from scipy.integrate import solve_bvp, simpson
m=0.0; L=300.0
def rhs(x,y):
    F,G=y; a=G**2; b=np.sin(F)**2/x**2
    Fpp=(np.sin(2*F)*(1+b-a)+m*m*x*x*np.sin(F)-2*x*G)/(x*x+2*np.sin(F)**2)
    return np.vstack([G,Fpp])
def bc(ya,yb): return np.array([ya[0]-np.pi, yb[1]+2*yb[0]/L])
x=np.concatenate([np.linspace(1e-4,10,4000),np.geomspace(10.01,L,4000)])
F0=np.pi*np.exp(-x)+ (1-np.exp(-x))*0; F0=4*np.arctan(1/x**2)*np.pi/(2*np.pi) if False else 2*np.arctan(2.2/x**2)
y0=np.vstack([F0,np.gradient(F0,x)])
s=solve_bvp(rhs,bc,x,y0,tol=1e-8,max_nodes=400000)
print("converged",s.status,s.message)
xx=np.concatenate([np.linspace(1e-4,10,200001),np.geomspace(10.0001,L,200001)])
F,G=s.sol(xx); a=G**2; b=np.sin(F)**2/xx**2
e=0.5*a+b+a*b+0.5*b*b+m*m*(1-np.cos(F))
pr=a*(1+2*b)-e; pt=b*(1+a+b)-e; p=(pr+2*pt)/3
w=4*np.pi*xx**2
B=F[-1]*L**2; tail=4*np.pi*B**2/L**3
def I(f): return np.trapezoid(f*w,xx)
Mint=I(e)+tail; E2=I(0.5*a+b); E4=I(a*b+0.5*b*b)
Jint=I(xx**2*(e+pt))+4*np.pi*B**2/L; Pint=I(xx**2*p)-4*np.pi*B**2/L
print("B^2=%.5f (A 4.66407)  M_int=%.5f  E2-E4=%.2e  int p=%.2e"%(B*B,Mint,E2-E4,I(p)))
hbarc=0.1973269804; MN=0.93827209; MD=1.232
I0=3/(2*(MD-MN)); M0=MN-3/(8*I0)
Estar=M0/Mint; ell=np.sqrt(1.5*I0*hbarc**2/(Jint*Estar))
D=MN*Estar*ell**2*Pint/hbarc**2
k0=np.where((xx[1:]>0.05)&(np.sign(p[1:])!=np.sign(p[:-1])))[0][0]; x0=xx[k0+1]
print("I0=%.6f /GeV M0=%.8f GeV ; ell=%.4f fm ; D=%.4f ; pressure zero %.4f fm ; energy rms %.4f fm"%(I0,M0,ell,D,x0*ell,ell*np.sqrt(I(xx**2*e)/Mint)))
print("A: ell 0.5604, D -2.7494, zero 0.6031, rms 0.8167")
