"""Post-selection tests of leakage, thermal budget, neglected harmonics and sensitivity."""
import numpy as np,json
from math import exp,sqrt,pi
from scipy.optimize import root,brentq
from scipy.integrate import quad
from scipy.special import kv
from stress import D,lattice,a,w1,w2,c,energy,axes,vals
from charges import eta,charges
def calc(p,s,N):
    i,j,k=N
    x=np.exp(p); y=np.exp(s);R=i/y+j*y;t=np.sqrt(R/x)
    def parts(m):
        z=m*t
        return z**3*kv(3,z)/8,-z**4*kv(2,z)/8
    F,B=np.array(parts(3))*D['nf']-D['nb']*np.array(parts(.3))
    wt=x**4*k/(np.pi*R)**3
    return np.array([a*x+(w1*y+w2/y)*x**2+c*x**3+wt@F,
              a*x+2*(w1*y+w2/y)*x**2+3*c*x**3+wt@(4*F-.5*B),
              (w1*y-w2/y)*x**2+wt@((-3*F+.5*B)*(j*y-i/y)/R)])
grid=lattice(128)
def crit(point):
    out=root(lambda v:calc(*v,grid)[1:],point,tol=1.e-10)
    p,s=out.x
    if abs(p)>4 or abs(s)>4:return
    v,g,h=calc(p,s,grid)
    if max(abs(g),abs(h))>1.e-6:return
    def slope(u):return calc(*u,grid)[1:]
    H=np.array([(slope(out.x+d)-slope(out.x-d))/2.e-5 for d in np.eye(2)*1.e-5])
    W=np.diag([1,sqrt(2)])
    print('extremum',point,'p s V',p,s,v,'plane curvatures',np.linalg.eigvalsh(W@H@W))
    if v>0 and np.linalg.det(H)<0:
        r=np.linspace(0,1,401)
        cut=np.array([energy(t*p,t*s,grid) for t in r])
        print('path max',cut.max())
for x in [[0,0],[-.5,0],[-.2,-.18],[-.05,-.05],[-.9,-.9]]:crit(x)
for name in ['start','aligned','opposed']:
    z=np.load('history.npz')[name]
    err=[]
    for row in z[::80]:
        T=calc(*row[1:3],grid)
        err.append(abs(T[0]-row[9]))
    print('max V error vs direct',name,max(err))
# First-order adiabatic diagnostic for a conformally coupled periodic hidden scalar at k=0.
# For omega=a*m in conformal time the mixing norm is bounded by sinh int |d log(omega)|/2.
# Use integration by parts for the first iterate, keeping its rapidly oscillating phase explicit.
for name in ['start','opposed','aligned','gas']:
    z=np.load('history.npz')[name] if name!='gas' else np.loadtxt('gas.csv',skiprows=1,delimiter=',')
    m=.3*np.exp(z[:,1]/2)*2.435e18/1e6
    h=(z[:,6]+z[:,3]/2)/(4*m)
    print('first iterate sampled variation',name,abs(h[0])+abs(h[-1])+sum(abs(np.diff(h))))
# Keep visible-sector temperature fixed and reduce the initial hidden temperature.
T=(30*.001/(100*pi*pi))**.25
def bose(r):
    x=.3/T/r
    return 32768*(T*r)**4*quad(lambda k:k*k*np.hypot(k,x)/np.expm1(np.hypot(k,x)),0,100)[0]/(2*pi*pi*.001)
print('temperature ratio for 1 percent visible energy',brentq(lambda r:bose(r)-.01,.1,1))
# Worst case admixture of a two-state leakage channel with gap Delta, V <= rate, for static coupling only.
Delta=2*pi/sqrt(2.6204687982390857)
print('first geometric scale',Delta,'Landau scale',sqrt(12*pi),'unit area flux',6*pi)
# For the small-force branch solve the linear response symmetry bound analytically.
r=charges()
for i,j,limit in [('Ti','Pt',1.3e-14),('Be','TiPure',6e-13)]:
    print(i,j,'max imbalance',brentq(lambda q:abs(eta(q*r[i],q*r[j],q*r['Earth']))-limit,0,1,xtol=1e-18))
# Compare the counterterm retuning with a chosen energy benchmark, no observed value fitted.
print('relative precision for illustrative (2.3 meV)^4 at 1 PeV',(.0023/1e15)**4/c)
# illustrative six-dimensional local anomaly diagnostic. Dagger signs are 4D LH conventions.
M=np.array([6,3,3,2,1,1]);Y=np.array([1,-4,2,-3,6,0])
print('per 4D family Y, Y^3, SU3^2Y, SU2^2Y, doublets',M@Y,M@(Y**3),2*Y[0]+Y[1]+Y[2],3*Y[0]+Y[3],4)
