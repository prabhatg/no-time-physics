# Agent B: LAW-0134 clock counterexample, independent of Agent A's code
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
# (1) quadratic coefficients from the 4D determinant, T=1, F_xy=B (B along z)
def lag(B,ut,ux,ayt,ayx,azt,azx):
    eta=np.diag([-1.,1,1,1]); du=np.array([ut,ux,0,0]); g=eta+np.outer(du,du)
    f=np.zeros((4,4))
    f[1,2]=B+ayx; f[0,2]=ayt; f[0,3]=azt; f[1,3]=azx   # F_xy, F_ty, F_tz, F_xz
    f=f-f.T
    return -np.sqrt(-np.linalg.det(g+f))
def coef(B,i,h=1e-4):
    def L(v): x=[0]*6; x[i]=v; return lag(B,*x)
    return (L(h)-2*L(0)+L(-h))/h**2
for B in (0.3,0.75,1.2):
    D=1+B*B
    a_u,b_u=coef(B,0),-coef(B,1); a_y,b_y=coef(B,2),-coef(B,3); a_z,b_z=coef(B,4),-coef(B,5)
    print(f"B={B}: scalar a,b={a_u:.6f},{b_u:.6f} (exp {D**.5:.6f},{D**-.5:.6f}); Ay {a_y:.6f},{b_y:.6f} (exp {D**-.5:.6f},{D**-1.5:.6f}); Az {a_z:.6f},{b_z:.6f}")
# (2) eigenfrequencies solved in the ORIGINAL x coordinate, a(x) u_tt = (b(x) u_x)_x, Dirichlet ends
D0=25/16; L=1.0
def run(h,n):
    # optical s in [0,L]; x(s)=int_0^s D^{-1/2} ds'
    xs=lambda s: (L/(h*np.sqrt(D0)))*(1-np.exp(-h*s/L)) if h!=0 else s/np.sqrt(D0)
    ell=xs(L)
    def Dx(x):  # invert x(s)
        if h==0: return D0
        s=-(L/h)*np.log(1-x*h*np.sqrt(D0)/L); return D0*np.exp(2*h*s/L)
    def shoot(w,kind):
        def rhs(x,y):
            D=Dx(x)
            a,b=(D**.5,D**-.5) if kind!='y' else (D**-.5,D**-1.5)
            # y=[u, b u']
            return [y[1]/b, -w*w*a*y[0]]
        sol=solve_ivp(rhs,[0,ell],[0,1],rtol=1e-12,atol=1e-14)
        return sol.y[0,-1]
    out={}
    for kind in ('s','z','y'):
        g=n*np.pi/L
        out[kind]=brentq(lambda w: shoot(w,kind), g*(1-0.3/n**2) if n>1 else g*0.8, g*(1+0.3/n**2) if n>1 else g*1.2, xtol=1e-15)
    return out,ell
for h in (130*np.pi/4224,-130*np.pi/4224,0):
    for n in (1,2):
        w,ell=run(h,n)
        ex_y=1056*n*w['y']/w['s']-1056*n; ex_z=1056*n*w['z']/w['s']-1056*n
        print(f"h={h:+.5f} n={n}: ell={ell:.6f} excess y={ex_y:.7f} z={ex_z:.2e}  analytic y={1056*n*(np.sqrt(1+(h/(n*np.pi))**2)-1):.7f}")
