"""Finite-rate homogeneous crossover and nonthermal momentum shells."""
import numpy as np
from math import exp,log,sqrt,pi
from scipy.optimize import brentq
from scipy.special import kv
from numpy.polynomial.legendre import leggauss
from production import B,L,m,M,h,v,g,N,entropy,distribution
def evolve(R,n,friction=1.,tc=159.5,factor=1.,raw=False):
    j=.01*h*h*factor
    l=(h*h-j)/(2*v*v)
    def bath(T):
        d=(60/T)**2
        b=(l*v*v-j)*(T/tc)**2*exp((60/tc)**2-d)
        a=T**4/(T**4+tc**4)
        F=-pi*pi/90*T**4*(g+20.5*a)
        Tprime=4*F-4*pi*pi/90*T**4*20.5*a*(1-a)
        return b,F,Tprime,b*(2+2*d)
    def param(T,P):
        b,r,t,db=bath(T)
        mass2=l*(3*P**2-v*v)+b+j
        U=.25*l*(P*P-v*v)**2+.5*j*(P-v)**2+.5*b*P*P
        W=-t-.5*db*P*P
        return W+U+r,W,mass2
    def update(T,old,c):
        b=bath(T)[0]
        return brentq(lambda z:z*(l*(z*z-v*v)+j+b)-j*v+c*(z-old),0,1.01*v,xtol=1e-12)
    # Include the opening of the contact channel as an integration boundary.
    T=np.geomspace(R,2,n+1)
    if R>tc:T=np.unique(np.r_[T,tc])[::-1]
    P=update(R,0,0);rho,w,s=param(R,P);a=0.;logS=log(w/R)
    y=[[R,a,P,rho,w,s]]
    for temp,last in zip(T[1:],T[:-1]):
        da=log(last/temp)
        for k in range(16):
            H=sqrt(rho/3)/M*exp(-da)
            Q=update(temp,P,friction*temp*H/da)
            rr,ww,ss=param(temp,Q)
            if friction==0:inc=(logS-log(ww/temp))/3-a
            elif raw:inc=(rho-rr)/(1.5*(w+ww))
            else:
                # Integrate the entropy form of energy conservation with positive production.
                slope=log((w/last)/(ww/temp))
                loss=friction*H*(Q-P)**2/sqrt((w/last)*(ww/temp))
                inc=(slope+sqrt(slope*slope+12*loss))/6
            assert inc>0 and ww>0 and rr>0
            if abs(inc-da)<1e-12:break
            da=inc
        assert k<15
        a+=inc
        rho,w,P=rr,ww,Q
        y.append([temp,a,Q,rho,w,ss])
    return np.array(y)
def shells(y,nq,tc=159.5):
    T,a,P,rho,w,sq=y.T
    if min(sq)<=0:raise ValueError('negative radial mass squared')
    x=np.sqrt(sq)/T
    # q is the final momentum divided by the final bath temperature.
    D=np.exp(a-a[-1])*T/T[-1]
    H=np.sqrt(rho/3)/M
    # Trapezoidal weights in d log a. Only integrate the hot side of the onset.
    weights=np.diff(a)
    def W(u):return .5*(np.r_[u,0]+np.r_[0,u])*np.exp(3*(a-a[-1]))/((w[-1]/T[-1])*H)
    A=N*L*L*P**2*T**2/(32*pi**3)*np.sqrt(1-2*L*P**2/sq)*W(weights)
    C=N*4*L*L*T**4/(256*pi**5)*W(weights*(T[1:]>=tc))
    q,z=leggauss(nq);q=(q+1)*35;z*=35
    k=q[:,None]/D
    dec=z*(np.exp(-k-.25*x**2/k)@(A/D))
    coll=z*((k*np.exp(-k))@(C/D))
    ref=A@(x*kv(1,x))+C.sum()
    err=(dec.sum()+coll.sum())/ref-1
    assert abs(err)<.002
    fmax=max((dec+coll)/z*2*pi*pi*(w[-1]/T[-1]**4)/(N*q**2))
    # Leading backreaction estimate. Daughter energy per event equals parent energy.
    frac=(dec+coll)@np.hypot(q*T[-1],m)*(w[-1]/T[-1])/rho[-1]
    return q,dec,coll,err,fmax,frac
def calculate(R,fr=1.,tc=159.5,f=1.,n=2048,nq=224):
    y=evolve(R,n,fr,tc,f)
    q,d,c,err,peak,frac=shells(y,nq,tc)
    dw=d+c
    T,a,P,rho,w,sq=y.T
    S=w/T*np.exp(3*a)
    fac=B['yield_factor']*m
    return [R,fr,tc,f,n,nq,min(np.sqrt(sq)),S[-1]/S[0]-1,d.sum()*fac,c.sum()*fac,dw.sum()*fac,q@dw/dw.sum(),peak,frac,err],y,np.c_[q,d,c]
if __name__=='__main__':
    q,w=distribution(40,L,384)
    print('inherited lambda, m, density',L,m,m*w.sum()*B['yield_factor'])
    rows=[];hist=[];bins=[]
    raw=[]
    for fr in [1.,1e13]:
        for n in [1024,2048,4096]:
            y=evolve(500,n,fr,raw=True)
            T,a,P,rho,w,sq=y.T
            q,d,c,_,_,_=shells(y,224)
            raw.append([fr,n,(w[-1]/T[-1])/(w[0]/T[0])*np.exp(3*a[-1])-1,(d+c).sum()*B['yield_factor']*m])
    np.savetxt('raw.csv',raw,delimiter=',',fmt='%.12g',header='friction,n,entropy_drift,omega',comments='')
    for R in [40,80,200,500]:
        for fr in [1.,1e13,0.]:
            for n,nq in [(1024,144),(2048,224)]:
                row,y,x=calculate(R,fr,n=n,nq=nq);rows.append(row)
                if n==1024:a=row[10]
                else:
                    print('R friction omega decay plus contact, relative change, fmax',R,fr,*row[8:11],row[10]/a-1,row[12])
                    assert abs(row[10]/a-1)<.005
                    if fr==1:
                        bins.extend(np.c_[np.full(len(x),R),x])
                        hist.extend(np.c_[np.full(len(y[::16]),R),y[::16]])
    for tc,f in [(158.,1.),(161.,1.),(159.5,.5),(159.5,2.)]:
        row,y,x=calculate(500,tc=tc,f=f);rows.append(row)
        print('sensitivity',tc,f,row[10])
    for name,vals,col in [('thermal',rows,'R,friction,Tc,jfactor,n,nq,min_mass,entropy_change,omega_decay,omega_contact,omega,mean_q,fmax,end_energy_fraction,quadrature_error'),('bins',bins,'R,q,dY_decay,dY_contact'),('history',hist,'R,T,log_a,phi,rho,enthalpy,mass2')]:
        np.savetxt(name+'.csv',vals,delimiter=',',header=col,comments='',fmt='%.14g')
