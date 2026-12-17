# Agent B checks for LAW-0268 (#576)
import sys, numpy as np, sympy as sp, math
L='/home/claude/scratch/w576/campaign/agent-a/studies/LAW-0268/lattice/'
def load(n):
    return np.genfromtxt(L+n+'.csv',delimiter=',',names=['s','E','w','D','A','x','y','r2','r8','uv','conc','nz','dh','peak','J','lna'],comments='#')
for n,(a,b) in (('long',(160,240)),('long',(560,640)),('late',(560,640)),('fine',(560,640)),('only',(560,640))):
    d=load(n); s=d['s']; k=(s>=a)&(s<=b)
    if k.sum()==0: print(n,"no rows in",a,b,"(s range %g-%g)"%(s.min(),s.max())); continue
    print("%-5s s=%d-%d: mean w=%.5f, mean angular share A/E=%.4f, mean concentration=%.5f, rows=%d"%(n,a,b,d['w'][k].mean(),d['A'][k].mean(),d['conc'][k].mean(),k.sum()))
# 1. pressure bound: shifted virial with centre c=1
r,c=sp.symbols('r c',real=True)
V=(1-r**4)**2; Vp=sp.diff(V,r)
q=sp.simplify((4*V-(r-c)*Vp)/V)
q1=sp.simplify(q.subs(c,1)); print("shifted virial (rho-3p)/V with centre c=1:",q1)
print("value at r=1.5:",sp.nsimplify(q1.subs(r,sp.Rational(3,2))),"; min on [0,1.5] numerically:",min(float(q1.subs(r,x)) for x in np.linspace(0,1.5,3001)))
print("centre c=0 (plain virial) gives",sp.simplify(q.subs(c,0)),"which is negative for r>1, so the shift to c=1 is essential")
# 2. kinematics of the angular feedback: two counter-propagating massless quanta at k=m/2 have invariant mass m
print("invariant mass of two k=m/2 counter-propagating waves: sqrt((m/2+m/2)^2-0) = m (exact threshold for sigma <-> theta theta)")
# 3. tree decay of the radial mode into two angular quanta (global U(1), Phi=(f+sigma/sqrt2)e^{i a/f}/... ; convention range)
G=1555848.307; M=2.435e18; f=(.938272*M)**.5; m=32**.5*G**2/f; H0=(G**4/(3*M**2))**.5
for lab,v in (("v=f",f),("v=sqrt2 f",2**.5*f)):
    Gam=m**3/(32*math.pi*v**2); print("Gamma(sigma->2 theta), %s: %.2e GeV, Gamma/H0 = %.2e"%(lab,Gam,Gam/H0))
# 4. dark radiation if angular energy stays as free axions after reheating at g*=106.75
for eps in (0.05,0.105,0.6/0.4):
    dN=(10.75/1.75)*(10.75/106.75)**(1/3)*eps
    print("axion/visible energy ratio %.3f at reheating -> Delta N_eff ~ %.2f"%(eps,dN))
