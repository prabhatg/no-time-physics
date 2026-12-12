"""Dimensionful early bath, density-matched retuning and entropy alternatives."""
import numpy as np
from scipy.integrate import solve_ivp,simpson
from scipy.optimize import brentq
from scipy.special import kv
from math import pi,exp,sqrt
from thermal import calculate
from flux import B,p,h,L,m,M,N,g,T0,h0,rr,rb,entropy
from numpy.polynomial.legendre import leggauss
import csv
fac=B['yield_factor']
def bath(T):
    # Pressure in units pi^2 T^4/90 and first two logarithmic derivatives.
    f,df,dd=10.75,0.,0.
    for weight,t in [(7,.065),(47.5,.16),(21,.5)]:
        z=1/(1+(t/T)**4)
        c=weight*(1+(t/2)**4)
        f+=c*z
        df+=4*c*z*(1-z)
        dd+=16*c*z*(1-z)*(1-2*z)
    j=pi*pi/90*T**4
    return j*(3*f+df),j*(4*f+df),j*(12*f+7*df+dd)
def H(rho):return np.sqrt(rho/3)/M
start,end=2.,.002
rho0,ent0,_=bath(start)
s0=ent0/start
rho1,ent1,_=bath(end)
aend=T0/end*(entropy(end,3.91)*end/ent1)**(1/3)
def history(r,td,n=0):
    rate=H(bath(td)[0])
    def rhs(x,y):
        a,z,s=y
        T=start*exp(-x)
        rho,w,c=bath(T)
        X=r*rho0*exp(-3*a-z)
        dec=rate/H(rho+X)
        da=c/(3*w-dec*X)
        return [da,da*dec,da*dec*X*exp(3*a)/T/s0]
    sol=solve_ivp(rhs,(0,np.log(start/end)),[0.,0.,1.],rtol=3.e-10,atol=2.e-12,method='DOP853',dense_output=True)
    assert sol.success
    a,z,S=sol.y[:,-1]
    D=ent1/end*exp(3*a)/s0
    assert abs(D-S)<2e-8
    if not n:return D
    xx=np.linspace(0,sol.t[-1],n+1)
    t=start*np.exp(-xx)
    u,v,s=sol.sol(xx)
    A=aend*np.exp(u-u[-1])
    X=r*rho0*np.exp(-3*u-v)
    rho,w,c=bath(t)
    hub=H(rho+X)
    derivative=c/(3*w-rate*X/hub)
    assert min(derivative)>0
    return D,np.array([xx,t,u,A,X/rho,hub,derivative,s])
def collisions(t,lam,ms,quarks=True):
    # MB annihilation f fbar -> s s, off-shell Higgs in the contact limit.
    x,w=leggauss(80)
    x=(x+1)[:,None]*27
    w=w[:,None]*27
    E=x*t
    c=0.
    for f in ['electron','muon','tau','u','d','s','c','b']:
        q=f in ['u','d','s','c','b']
        if q and not quarks:continue
        beta=np.sqrt(np.maximum(0,1-(2*p[f]/E)**2))
        sigma=N*lam**2*p[f]**2/(64*pi*h**4)*beta*np.sqrt(np.maximum(0,1-(2*ms/E)**2))
        src=(w*x**4*kv(1,x)*beta**2*sigma).sum(0)*t**6/(2*pi**4)
        c+=src*(3*(t>=.16) if q else 1)
    return c

def helium(ms,w,p0):
    # Matched final baryons. Weak relaxation proxy in seconds. Temperature in MeV.
    def rhs(x,y):
        T=2*exp(-x)
        f=1/(1+(.24/T)**4)
        gs=3.91+(10.75-3.91)*f
        d=1+(10.75-3.91)*4*f*(1-f)/(3*gs)
        a=T0/(.001*T)*(3.91/gs)**(1/3)
        rho=pi**2/30*(3.36+(10.75-3.36)*f)*(.001*T)**4
        rho+=entropy(T0,3.91)/a**3*(.0224/fac+w@np.hypot(p0/a,ms))
        dt=d*6.58212e-25/H(rho)
        eq=1/(1+exp(1.293/T))
        return [dt,dt*(1.5*T**5*(eq-y[1])-y[1]/879.4)]
    res=solve_ivp(rhs,(0,np.log(2/.075)),[0,1/(1+exp(1.293/2))],rtol=2e-10,atol=1e-13)
    assert res.success
    return res.y[0,-1],2*res.y[1,-1]

def response(ms,w,p0,arr,n,series=False):
    # Relativistic travel then linear nonrelativistic Volterra response.
    x,t,u,a,X,hub,du,S=arr
    W=w/w.sum()
    om=w.sum()*ms*fac/h0**2
    ol=1-om-rb-rr
    toMpc=6.39493e-39
    cH=299792.458/(100*h0)
    def E(A):return np.sqrt(ol+(rb+om)/A**3+rr/A**4)
    def speed(A):return p0/np.hypot(A[:,None]*ms,p0)
    r0=simpson(speed(a)*(du*toMpc/(a*hub))[:,None],x=x,axis=0)
    A=np.geomspace(aend,1.e-5,n*3+1)
    r1=r0+simpson(speed(A)*(cH/(A*E(A)))[:,None],x=np.log(A),axis=0)
    A=np.geomspace(1.e-5,.01,n+1)
    step=np.log(1e3)/n
    from scipy.integrate import cumulative_simpson
    s=cumulative_simpson(1/(A*A*E(A)),dx=step,initial=0)
    ds=np.maximum(s[:,None]-s,0.)
    source=1.5*om*step/(A*E(A))
    source[0]*=.5
    scale=p0*cH/ms
    dist=r1+s[-1]*scale
    avg=dist@W
    # Tabulate angular kernel in k*delta_s. Resolve support far beyond root.
    grid=np.linspace(0,16*s[-1]/avg,8193)
    table=np.sinc(np.outer(grid,scale)/pi)@W
    def solve(k):
        seed=np.sinc(k*(r1+np.outer(s,scale))/pi)@W
        assert k*s[-1]<=grid[-1]*1.0000001
        K=ds*np.interp(k*ds,grid,table)*source
        for i in range(1,n+1):seed[i]+=K[i,:i]@seed[:i]
        return seed[-1]
    growth=solve(0)
    def free(k):return np.sinc(k*dist/pi)@W
    def transfer(k):return solve(k)/growth
    def crossing(f):
        last=0
        for k in np.arange(1,65)*.25/avg:
            if f(k)<.5:return brentq(lambda q:f(q)-.5,last,k)
            last=k
        raise ValueError('half not found')
    k1,k2=crossing(free),crossing(transfer)
    if series:
        for k in np.linspace(0,8/avg,41):curves.writerow([name,k,free(k),transfer(k)])
    return np.array([avg,k1,k2,growth,r0@W])

if __name__=='__main__':
    for i,(nt,nq) in enumerate([(1024,144),(2048,224)]):
        out,y,bins=calculate(500,n=nt,nq=nq)
        hot=out[10]
        print('inherited',nt,L,m,hot)
        if not i:coarse=hot
    assert abs(coarse/hot-1)<.001
    np.savetxt('distribution.csv',bins,delimiter=',',header='q,decay,contact',comments='',fmt='%.14g')
    q,dec,coll=bins.T
    # Estimate prehistory expansion correction using pressureless extrapolation.
    t,a,phi,rho,enthalpy,m2=y.T
    back=rho0*np.exp(3*(a[-1]-a))/rho
    with open('cosmos.csv','w') as f,open('response.csv','w') as cf,open('bath.csv','w') as bf:
        output=csv.writer(f,lineterminator="\n")
        curves=csv.writer(cf,lineterminator="\n")
        path=csv.writer(bf,lineterminator="\n")
        output.writerow('case,TD,r,D,lambda,mass_GeV,omega,low_tail_fraction,lepton_fraction,early_X_over_radiation_above_10GeV,final_X_over_radiation,He_proxy,seconds,travel_Mpc,k_free,k_response,zero_growth,early_travel_Mpc,refine'.split(','))
        curves.writerow(['case','k_Mpc_inverse','free','response'])
        path.writerow('case,x,T_GeV,ln_relative_a,a_today_norm,X_over_rad,H_GeV,dln_a_dx,entropy'.split(','))
        for name,td,target in [('hot',.03,hot),('retune',.03,.120),('decay',.03,.12),('early',.06,.12),('late',.015,.12),('lower',.03,.1188),('upper',.03,.1212)]:
            lratio=(target/hot)**.4 if name=='retune' else 1.
            lam=L*lratio
            ms=m*sqrt(lratio)
            goal=hot*lratio**2.5/target
            r=0 if name in ['hot','retune'] else brentq(lambda r:history(r,td)-goal,0,.3)
            D,arr=history(r,td,1024)
            for row in arr.T[::8]:path.writerow([name,*row])
            x,T,u,A,X,hub,du,s=arr
            w=(dec+coll)*lratio**2/D
            p0=q*2*A[0]
            omega=w.sum()*fac*ms
            assert abs(omega-target)<1e-7
            def low(quarks):
                rate=collisions(T,lam,ms,quarks)
                return simpson(rate*np.exp(3*u)*du/hub,x=x)/s0/D/w.sum()
            seconds,Y=helium(ms,w,p0)
            small=response(ms,w,p0,arr[:,::2],120)
            large=response(ms,w,p0,arr,240,True)
            err=max(abs(small[:3]/large[:3]-1))
            row=[name,td,r,D,lam,ms,omega,low(True),low(False),r*max(back[t>=10]),X[-1],Y,seconds,*large,err]
            output.writerow(row)
            print(name,'D, r, Y, k, err',D,r,Y,large[2],err,flush=True)
