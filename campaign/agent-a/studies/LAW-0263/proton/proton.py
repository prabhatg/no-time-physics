"""Two-loop threshold paths with leading gauge evolution for two operators."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import gauge as ga
import numpy as np
from math import sqrt, pi, log, exp
from scipy.integrate import solve_ivp
from freezeout import solve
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
def path(m=1100,N=10000,y=.026,tol=1e-10):
    u=np.array([*ga.X,0.,0.,0.])
    last=ga.MZ
    tag=''
    for scale,add in sorted([(m,'L'),(N,'N'),(45000,'DQ'),(37123000,'D'),(ga.top,'')]):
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
show('effective_kt_yr,proton_yr,tau90_flat_rate',E,eff,eff/log(10))
show('W,dW',W,dW)
for n,y in [(1555850,.32),(10000,.026),(10000,0)]:
    row=path(1100,n,y)
    tau=lifetime(row)
    assert abs(tau/lifetime(path(1100,n,y,1e-12))-1)<1.e-6
    if n==1555850:assert abs(row[0]/6.54646e15-1)<1e-5 and abs(row[1]-33.594)<.001
    show('N,y,meet,x,gap,A1,A2,tau',n,y,*row,tau)
    show('tau_lattice_hiW,loW,oldW',lifetime(row,w=W+dW),lifetime(row,w=W-dW),lifetime(row,w=.131))
    show('k_SK,k_HK,mu_SK', (sk/tau)**.25,(hk/tau)**.25,eff/tau)
    show('piplus_neutrino_over_pi0_e',2*row[3]**2*vud**2/(row[3]**2+(1+vud**2)**2*row[4]**2)*((1-(.13957/mp)**2)/(1-(pion/mp)**2))**2)
    for k,C in [(.7,1),(1,1),(1.5,1),(1,.5)]:
        v=lifetime(row,k,C)
        show('k,C,tau,logL_SK',k,C,v,-eff/v)
        assert abs(v/tau-k**4/C**2)<1e-12
    assert lifetime(row,.7)<sk and lifetime(row,1.5)>hk
print('mL meet x gap thermalMin thermalMax tau logL_relic logL_SK sum fixedX sum profiled_k[.7,1.5]')
for m in [950,1000,1020,1050,1100,1137,1200,1240,1250,1300]:
    row=path(m)
    tau=lifetime(row)
    low,high=solve(m,1.2)[0],solve(m,.8)[0]
    assert low<high and row[0]>ga.low and abs(row[2])<.25
    p=-.5*(max(0.,low-.120,.120-high)/.001)**2
    s=-eff/tau
    show(str(m),*row[:3],low,high,tau,p,s,p+s,p+s/1.5**4)
