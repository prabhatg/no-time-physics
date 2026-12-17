"""Two-loop threshold paths with leading gauge evolution for two operators."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import gauge as ga
import numpy as np
from math import sqrt, pi, log, exp
from scipy.integrate import solve_ivp
# Constants in GeV, natural units. See README.md for conventions and sources.
mp=.938272
pion=.134977
vud=.974
W=.159/sqrt(2)
dW=sqrt(.015**2+.020**2+.025**2)/sqrt(2)
AL=1.247
year=365.25*86400
sk,hk=2.4e34,7.8e34
# SK-I..IV conventional + additional fiducial exposure in kt yr, enlarged efficiencies
E=sum((a+b)*(l+h)*.01 for a,b,l,h in zip(
    [92.1,49.1,31.9,199.5],[19.3,10.3,6.7,41.8],
    [18.3,16.6,18.7,18.2],[20.,19.4,20.3,19.2]))
eff=E*1e9*10*6.02214076e23/18.01528
def path(spectrum,m=1100,N=10000,y=.02549897756,tol=1e-10,D=1e7,alt=False):
    u=np.array([*ga.X,0.,0.,0.])
    last=ga.MZ
    tag=''
    new=list(zip(spectrum,"DUUQQL"))
    for scale,add in sorted([(ga.top,"")]+new):
        b,B=ga.terms(tag)
        def f(t,x):
            a=1/x[:3]
            w,v=x[3:5]
            dx=b+B@a+ga.yt/w+v*np.array([.3,.5,0])/(32*pi**3)
            dw=ga.ty@a*w-(9+2*v*w)/(16*pi*pi)
            dv=v*((5*v+6/w)/(16*pi*pi)-(.45*a[0]+2.25*a[1])/(2*pi))
            ds=np.array([[11/20,9/4,2],[23/20,9/4,2]])@a/(2*pi)
            return [*dx,dw,dv,*ds]
        def meet(t,x):return x[0]-x[1]
        meet.terminal=True
        sol=solve_ivp(f,(0,log(scale/last)),u,method='DOP853',events=meet,rtol=tol,atol=tol/100)
        assert sol.success and np.min(sol.y[:3])>5
        u=sol.y[:,-1]
        if sol.status==1:
            return last*exp(sol.t[-1]),u[0],u[2]-u[0],exp(u[5]),exp(u[6])
        if add=='N':u[4]=y*y
        else:tag+=add
        last=scale
    raise RuntimeError('no meeting')
def lifetime(row,k=1.,C=1.,w=W):
    mu,x,gap,a,b=row
    width=mp/(32*pi)*(1-(pion/mp)**2)**2*(4*pi/x)**2/(k*mu)**4
    width*=(AL*C*w)**2*(a*a+(1+vud**2)**2*b*b)
    return 6.582119569e-25/year/width
def show(tag,*vals):print(tag,*['%.8g'%v for v in vals])
f2=2.435e18*mp
f0=f2/1100
def ratio(row):
    return 2*row[3]**2*vud**2/(row[3]**2+(1+vud**2)**2*row[4]**2)*((1-(.13957/mp)**2)/(1-(pion/mp)**2))**2
def profile(tau):
    # No observed candidates. Gaussian nuisance for the common lattice amplitude.
    s=eff/tau
    w=1/(1+2*s*(dW/W)**2)
    return w,-s*w
def show_limits(row):
    tau=lifetime(row)
    for bound in [sk,hk]:
        k=(bound/tau)**.25
        show('bound,k_min,C_max,y2_min_tied,Cmax_tied_y2=1',bound,k,k**-2,k*row[0]/f0,(f0/row[0]/k)**2)
def info(m=1100,y=.02549897756,D=1e7,k=1,C=1,w=W):
    row=path(m=m,y=y,D=D,tol=1e-12)
    return np.log([eff/lifetime(row,k,C,w),ratio(row),row[0]])
