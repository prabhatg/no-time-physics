"""GR radial pulsations, weak constant coupling, km and geometric units."""
import numpy as np
from math import exp,log,sqrt,pi,expm1
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from flint import arb,ctx
ctx.prec=128
c=2.99792458e10
unit=6.67430e-8*1e10/c**2
mass=1.4*1.47662504
models={'SLy':(34.384,3.005,2.988,2.851),'APR4':(34.269,2.830,3.445,3.348)}
four=4*pi
def eos(name):
    p,g,h,k=models[name]
    gam=[1.35692395,g,h,k]
    r1,r2=10**14.7,1e15
    K=[3.59389e13/c**2,10**p/(c*c*r1**g),10**p/(c*c*r1**h)]
    K.append(K[-1]*r2**(h-k))
    br=[0,(K[0]/K[1])**(1/(g-gam[0])),r1,r2]
    A=[1.]
    for j in range(1,4):
        A.append(A[-1]+K[j]*br[j]**(gam[j]-1)*(1/(gam[j-1]-1)-1/(gam[j]-1)))
    return [(br[j],A[j],K[j],gam[j]) for j in range(4)]
def ent(d,r):
    _,a,k,g=d
    return log(a+g*k*r**(g-1)/(g-1))
def state(d,h):
    _,a,k,g=d
    b=(expm1(h)+1-a if a!=1 else expm1(h))*(g-1)/g
    r=(b/k)**(1/(g-1))*unit
    p=r*b;e=r*a+p/(g-1)
    return e,p,g*p/(p+e)
def solve(f,x0,x1,y,tol):
    sol=solve_ivp(f,(x0,x1),y,method='DOP853',rtol=tol,atol=tol*1e-5,dense_output=True)
    assert sol.success,sol.message
    return sol
def background(name,rhoc,tol):
    D=[d for d in eos(name) if d[0]<rhoc][::-1]
    hc=ent(D[0],rhoc)
    ec,pc,_=state(D[0],hc)
    x0=1e-5
    r=x0/sqrt(2*pi*(ec/3+pc))
    y=[r,four*r**3*ec/3,four*r**3*(ec-3*pc)*exp(-hc)/3,four*r**3*(ec+3*pc)*exp(-hc)/3]
    profile=[]
    for d in D:
        end=ent(d,d[0]) if d[0] else tol*.01+1e-11
        x1=sqrt(hc-end)
        def f(x,y):
            r,m=y[:2];h=hc-x*x
            e,p,_=state(d,h)
            l=1-2*m/r
            dr=2*x*r*r*l/(m+four*r**3*p)
            t=four*r*r*dr
            return [dr,t*e,t*(e-3*p)*exp(-h)/sqrt(l),t*(e+3*p)*exp(-h)/sqrt(l)]
        sol=solve(f,x0,x1,y,tol)
        profile.append((d,x0,x1,sol.sol))
        y=sol.y[:,-1];x0=x1
    R,M,Q,komar=y
    return R,M,Q*sqrt(1-2*M/R),komar*sqrt(1-2*M/R),hc,profile
def calc(name,tol,outer):
    rho=brentq(lambda r:background(name,r*1e15,tol)[1]-mass,.58,1.44)*1e15
    R,M,Q,km,hc,prof=background(name,rho,tol)
    assert abs(km/M-1)<1e-5
    lapse=sqrt(1-2*M/R)
    def bg(i,x):
        d,x0,x1,s=prof[i]
        r,m,f,_=s(x)
        h=hc-x*x;e,p,v=state(d,h)
        g=(m+four*r**3*p)/(r*(r-2*m))
        L=1/sqrt(1-2*m/r);N=lapse*exp(-h)
        return r,m,e,p,v,g,L,N,f*lapse,2*x/g
    def shoot(w,output=False):
        sols=[]
        for i,(d,x0,x1,s) in enumerate(prof):
            def ode(x,Y):
                r,m,e,p,v,g,L,N,f,dr=bg(i,x)
                y,z=Y
                a=-(3*y+z/d[3])/r+g*y
                b=y*(e+p)/p*(w*w*r*(L/N)**2+4*g+r*g*g-2*four*r*L*L*p)+z*(e*g/p-four*r*L*L*(e+p))
                return [a*dr,b*dr]
            if i==0:y=[1.,-3*d[3]]
            if i==len(prof)-1:
                gr=M/(R*(R-2*M))
                surface=[1.,-(4+R*gr+w*w*R/lapse**4/gr)]
                s=solve(ode,x1,x0,surface,tol)
                a,b=s.y[:,-1]
                if not output:return y[0]*b-y[1]*a
                factor=a/y[0]
                sols.append((1.,s.sol))
            else:
                s=solve(ode,x0,x1,y,tol)
                sols.append((None,s.sol));y=s.y[:,-1]
        return [(factor if k is None else k,s) for k,s in sols]
    lo=0.;res=shoot(0.)
    for hi in np.arange(.005,.16,.005):
        if res*shoot(hi)<0:break
        lo=hi
    else:raise ValueError('no root')
    w=brentq(shoot,lo,hi,xtol=2e-12)
    modes=shoot(w,True)
    Vmax=0;minY=1
    r,_,_,_,_,_,L,N,_,_=bg(0,prof[0][1])
    Y=[1-w*w*r*r/(6*N*N),-w*w*r**3/(3*N),0.,0.,0.]
    for i,(d,x0,x1,s) in enumerate(prof):
        fac,mode=modes[i]
        Vmax=max(Vmax,bg(i,x0)[4])
        minY=min(minY,min(fac*mode(np.linspace(x0,x1,201))[0]))
        def ode(x,Y):
            r,m,e,p,v,g,L,N,F,dr=bg(i,x)
            y,z=fac*mode(x)
            h=e+p;B=r*r*N*L;H=r*r*N/L;W=r*r*L/N
            yp=-(3*y+z/d[3])/r+g*y
            dp=p*z+r*y*h*g
            ds=dp*(1/v-3)
            dl=-four*r*r*L*L*h*y
            lp=(four*r*e-m/r**2)*L*L
            dlp=-four*r*r*L*L*h*(yp+y*(2/r+2*lp-g*(1+1/v)))
            dnp=(2*g+1/r)*dl+four*r*L*L*dp
            u=Y[0];up=Y[1]/H
            source=four*B*(ds+2*(e-3*p)*dl)-F*(dnp-dlp)
            alt=-up*(r*N/L+F)*dl-u*(four*B*(4*p*dl+3*dp)+F*dnp)
            return np.array([up,-w*w*W*u,u*source,alt,u*four*B*ds])*dr
        Y=solve(ode,x0,x1,Y,tol).y[:,-1]
    u,Z,num,other,bare=Y
    assert minY>0 and Vmax<1 and abs(other/num-1)<.001
    def far(r,t):
        l=1-2*M/r
        return [t[1]/l,(2*M/r**3-w*w/l)*t[0]]
    # y=r*u, y_tortoise=(1-2M/r)u + H u'/r
    b=outer*R
    U,V=solve(far,R,b,[R*u,lapse*lapse*u+Z/R],tol*.05).y[:,-1]
    # conditional tail enclosure for the rounded endpoint data
    a=lambda q:arb('%.16g'%q)
    width=a(M)/(2*a(w)*a(b)**2)
    amp=abs(a(num))/(a(V)**2+(a(w)*a(U))**2).sqrt()/a(Q)
    band=(amp*(-width).exp()).union(amp*width.exp())
    lower=float(band.lower());upper=float(band.upper())
    gain=float(amp)
    return np.array([rho/1e15,R,w*299792.458/(2*pi*1000),Vmax,minY,Q/M,km/M-1,num/Q,other/num-1,bare/num,gain,lower,upper,(w*R*gain)**2/2,U,V])
if __name__=='__main__':
    print('model outer rho15 Rkm kHz maxSound2 minY QoverM KomarErr NoverQ altErr fixedMetricRatio gain tailLow tailHigh powerRatio U V')
    for name in models:
        data=[]
        for tol,b in [(3e-7,25),(1e-8,50),(4e-10,100)]:
            row=calc(name,tol,b);data.append(row)
            print(name,b,*('%.11g'%v for v in row),flush=True)
        assert abs(data[2][10]/data[1][10]-1)<.01 and abs(data[2][2]/data[1][2]-1)<.001
