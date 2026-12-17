import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
import csv
masses=(.1,.05,.025,.0125)
kap=.5/np.pi**2
def setup(n):
    global XYZ,W
    t,w=roots_legendre(n)
    t=(t+1)/2
    w=w*1.5*t**2
    k=np.pi*t**3
    XYZ=k[:,None,None],k[None,:,None],k[None,None,:]
    W=w[:,None,None]*w[None,:,None]*w[None,None,:]
def spectrum(m,X,Y,Z,tilt=0):
    a,b,c=(np.sin(x*.5)**2 for x in (X,Y,Z))
    B=(1-2*a/3)*(1-2*b/3)*(1-2*c/3)
    y=m*m+(a+(1-2*a/3)*(b+(1-2*b/3)*c))+4*tilt*(a+b+c)
    E=2*np.arcsinh(np.sqrt(y/B))
    return E,2/(B*np.sinh(E))
def integrals(m):
    e,r=spectrum(m,*XYZ)
    B=2/(r*np.sinh(e))
    return (W*r).sum(),(W*(e+np.log(B/4))).sum()
def pair(m,p,ray,tilt=0):
    # integrate half relative momenta, reflect the second active axis
    x,y,z=XYZ
    n=ray if p else 1
    t=p/(2*np.sqrt(ray))
    den=[];num=[]
    for j in ([0] if ray==1 else ([1,-1] if n==2 else [0])):
        a,u=spectrum(m,x+t,y+j*t,z,tilt)
        b,v=spectrum(m,x-t,y-j*t,z,tilt)
        den.append(2*np.sinh((a+b)*.5)**2)
        num.append(W*u*v*np.sinh(a+b)/n)
    return np.array(den).ravel(),np.array(num).ravel()
def bubble(d,E):
    a,b=d
    return np.sum(b/(a-2*np.sinh(E/2)**2))
def threshold(m,tilt,rest):
    # Exact subtraction before rounding, since sinh²(E)=4s(1+s).
    a,b,c=(np.sin(x/2)**2 for x in XYZ)
    B=(1-2*a/3)*(1-2*b/3)*(1-2*c/3)
    gap=2/3*(a+(1-2*a/3)*(b+(1-2*b/3)*c))
    ds=((1.5+m*m)*gap+4*tilt*(a+b+c))/B
    return (rest[1]/(8*ds*(1+ds+2*m*m)).ravel()).sum()
def pole(d,inv,upper):
    f=lambda e:bubble(d,e)-inv
    if f(0)>=0 or f(upper)<=0:return np.nan,np.nan
    e=brentq(f,0,upper,xtol=5e-15)
    a,b=d
    slope=np.sinh(e)/(2*e)*np.sum(b/(a-2*np.sinh(e/2)**2)**2)
    return e,1/slope
def analyze(n):
    setup(n)
    out=[]
    print('quadrature',n)
    for tilt in (0,.125):
        for m in masses:
            e=2*np.arcsinh(m)
            rest=pair(m,0,1,tilt)
            base=bubble(rest,0)
            inv=base+kap
            if tilt:inv=base+kap/1.5**1.5
            if m==.1:lock=inv
            cal=bubble(rest,1.5*e)
            bound=threshold(m,tilt,rest)
            mass,res=pole(rest,inv,1.99*e)
            print('tilt %.3g m %.5g B0 %.9f g %.9f margin %.9f fixedMargin %.9f M/E %.9f Z/E² %.9f'%(tilt,m,base,1/inv,bound-inv,lock-base,mass/e,res/e**2))
            if not tilt:
                fixed=pole(rest,lock,1.9999*e)
                print('locked',*(round(v,9) for v in fixed),'threshold_excess %.9f'%(bound-base))
                assert np.isnan(pole(rest,bound+.1,e*1.999)[0])
            assert 0<mass<2*e and res>0
            for ray in (1,2):
                for ratio in (.5,1,2):
                    p=ratio*e
                    q=p/np.sqrt(ray)
                    d=pair(m,p,ray,tilt)
                    D=spectrum(m,q,q if ray==2 else 0,0,tilt)[0]
                    A=4*np.arcsinh(np.sqrt(ray)*np.sin(q/4))
                    # modest upper cut below a conservative lower threshold
                    edge=.955*np.sqrt((4*m)**2+(1+3.5*tilt)*p*p)
                    assert d[0].min()>2*np.sinh(edge/2)**2
                    E,Z=pole(d,inv,edge)
                    C,_=pole(d,cal,edge)
                    def vel(x,y):return np.sqrt((x*x-y*y)/p**2) if x>y else np.nan
                    # extra spatial nearest-neighbour cost at matched rest
                    harm=4*ray*np.sin(q/2)**2
                    F,_=pole(d,inv+.01*harm,edge)
                    S,_=pole(d,inv+.01*harm/e**2,edge)
                    P,V,L=vel(E,mass),vel(D,e),A/p
                    spread=max(P,V,L)/min(P,V,L)-1 if np.isfinite(P) else np.nan
                    out.append([tilt,m,ray,ratio,p,1/inv,mass,res,E,Z,edge,D,A,P,V,L,spread,vel(C,1.5*e),vel(F,mass),vel(S,mass)])
            w=np.array(out[-6:])
            print('spread max %.8f vPair %.8f..%.8f max vContact %.8f fixedGrad %.8f singularGrad %.8f'%(np.max(w[:,16]),min(w[:,13]),max(w[:,13]),max(w[:,17]),max(w[:,18]),max(w[:,19])))
    return np.array(out)
if __name__=='__main__':
    low=analyze(30)
    high=analyze(48)
    for t in (0,.125):
        i=high[:,0]==t
        print('refinement tilt',t,'max speed diff %.8g'%np.nanmax(abs(low[i,13:18]-high[i,13:18])))
        for m in masses:
            a=high[i&(high[:,1]==m)]
            print(m,'pass',int(sum(a[:,16]<.01)), 'of',len(a))
    np.savetxt('dispersion.csv',high,fmt='%.11g',delimiter=',',comments='',header='tilt,m,ray,P_over_E0,P,g,M,Z_rest,E,Z,lower_threshold,chargedE,photonE,vPair,vCharge,vLight,spread,vCal,vAuxFixed,vAuxSingular')
