from math import pi,exp,sqrt,log,tanh
import ctypes as ct
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.integrate import solve_ivp
from opacity import coeff
lib=ct.CDLL(str(Path('kernel.so').resolve()))
kernel=lib.kernel
kernel.restype=None
kernel.argtypes=[ct.c_double]*8+[ct.c_int,ct.POINTER(ct.c_double)]
M=2.435e18; f=sqrt(M*.938272); g=106.75; B=pi*pi/30
def makeEOS(rad=1):
    # dimensionless energy and massive trace at common T/m
    t=np.geomspace(.003,500.,1800)
    p=np.geomspace(1e-5,50,600)[:,None]
    E=np.hypot(p,1/t)
    n=p**3/np.expm1(E)
    rho=(np.trapezoid(E*n,x=np.log(p),axis=0)/(2*pi*pi)+B*rad)*t**4
    tr=np.trapezoid(n/E,x=np.log(p),axis=0)*t**2/(2*pi*pi)
    fit=PchipInterpolator(np.log(rho),np.c_[np.log(t),tr/rho])
    def inv(u):
        if u<=rho[0]:return ((max(u,0.)/B)**.25,0.) if rad else (0.,0.)
        assert u<rho[-1]
        a,z=fit(log(u))
        return exp(a),u*z
    return inv
inv=makeEOS()
radial=makeEOS(0)
def run(Q=60000,j=0,h=1,copy=1,stim=1,edge=.02,c=.5,hard=0,accuracy=0,save='',m=None,phase=1,split=False):
    if m is None:m=9032.08 if Q==90000 else 9059.32
    G=sqrt(f*m/sqrt(32))
    scale=(G/m)**4
    H=G**2/(sqrt(3)*M);A=m**3/(32*pi*f*f)
    n=320 if accuracy else 160
    vals=(ct.c_double*2)()
    if hard:
        from spectrum.cut import hard as cut
        b=9059/m
        grid=np.geomspace(.06,120,600)
        rates=[cut(Q*b,t*9059,16)/b**3/A for t in grid]
        tab=PchipInterpolator(np.log(grid),np.log(rates))
    def rhs(N,y,info=False):
        D,V,W,U,I=y[:5]
        R=exp(N)
        b=D*R
        L=scale/R**4
        if split:
            a=(max(U,0.)*L/B)**.25
            r,tr=radial(y[5]*L)
        else:
            a,tr=inv(U*L)
            r=a
        T=(max(V,0.)*L/(B*g))**.25
        T2=(max(W,0.)*L/(B*g))**.25
        alpha=A/H*R*R/sqrt(max(1e-16,b+V+W+U+(y[5] if split else 0.)))
        def bath(t,q,z,j):
            kernel(t,r,q/m,z,c,j,edge,stim,n,vals)
            loss,power=vals
            if hard and z and t>.06:
                loss+=hard*z*z*exp(float(tab(log(t))))/(1+(5*t*m/q)**8)
            massive=power/L
            if t>0:
                power+=phase*t**3*32*pi*coeff(q/(m*t),'trip',1.)*B*(t**4-a**4)
            return loss,power/L,massive
        v,F,Fs=bath(T,Q,h,j)
        w,J,Js=bath(T2,.001*f,0,j) if copy else (0.,0.,0.)
        a0=1/tanh(.25/max(a,1e-20)) if stim==1 else 1.
        if info:
            return T*m,T2*m,a*m,v,w,a0,alpha,F,J,tr/L,r*m
        if split:
            kernel(a,r,2.,0.,0.,1.,edge,1,n,vals)
            P=vals[1]/(4*.08**2/pi**2*L)
            return np.array([-D*alpha*(a0+v+w),alpha*(v*b-F),alpha*(w*b-J),
                             alpha*(a0*b+F-Fs+J-Js-P),b+tr/L,alpha*(Fs+Js+P)+tr/L])
        return np.array([-D*alpha*(a0+v+w),alpha*(v*b-F),alpha*(w*b-J),
                         alpha*(a0*b+F+J)+tr/L, b+tr/L])
    def jac(N,y):
        u=rhs(N,y);J=np.zeros((len(y),len(y)))
        for i in ([0,1,2,3,5] if split else range(4)):
            dy=max(abs(y[i]),1e-15)*2.e-7
            yp=y.copy();yp[i]+=dy
            J[:,i]=(rhs(N,yp)-u)/dy
        return J
    # endpoint chosen from initial scale, final energy is recorded
    stop=log(G/(B*g)**.25/(50. if split and phase<.01 else 200.))
    s=solve_ivp(rhs,[0,stop],[1,0,0,0,0]+([0] if split else []),method='Radau',jac=jac,rtol=2e-8 if accuracy else 2e-6,atol=1e-15 if accuracy else 1e-13,max_step=.025 if accuracy else .06)
    assert s.success,s.message
    rec=np.array([rhs(N,y,True) for N,y in zip(s.t,s.y.T)])
    D,V,W,U,I=s.y[:5]
    S=s.y[5] if split else np.zeros_like(U)
    err=np.max(abs(D*np.exp(s.t)+V+W+U+S-1-I)/(1+I))
    # thermal bath entropy excluding the coherent mode, in G cubed
    ent=(B*g*4/3*((rec[:,0]/G)**3+(rec[:,1]/G)**3)*np.exp(3*s.t)
         +(4*U-rec[:,9])*G/(3*np.maximum(rec[:,2],1e-90)*np.exp(s.t)))
    if split:
        ent+=G/(3*np.exp(s.t))*(rec[:,9]/np.maximum(rec[:,2],1e-90)+(4*np.maximum(S,0)-rec[:,9])/np.maximum(rec[:,10],1.e-12))
        assert abs(S[-1])<1.e-7
    loss=max(0.,-np.diff(ent).min()/ent[-1])
    assert err<.0001 and min(s.y.flatten())>-1e-8 and abs(D[-1])<1.e-11
    if save:
        idx=np.unique(np.r_[np.linspace(0,len(s.t)-1,220).astype(int),np.argmax(rec[:,0]),np.argmax(rec[:,1])])
        np.savetxt(save,np.c_[s.t,s.y[:5].T,rec[:,:10],ent,S,rec[:,10]][idx],fmt='%.8g',header='N D V W U work T Tmirror A lossV lossW lossA Gamma0/H FV FW trace entropy radial Tr')
    V,W,U=V[-1],W[-1],U[-1]
    R=W/V;u=U/V; delta=7.44720466*R+2.85792356*u
    change=-log(V)/4
    print(Q,j,h,copy,stim,edge,c,hard,accuracy,phase,*['%.9g'%x for x in
      (R,u,delta,change,V,np.max(rec[:,0]),np.max(rec[:,1]),np.max(rec[:,2]),np.interp(.5,D[::-1],s.t[::-1]),err,ent[-1],loss,rec[-1,0])],flush=True)
    return delta,R,u,change
if __name__=='__main__':
    print('Q j h copy stim edge c hard fine phase W/V U/V delta shift V Tpeak Wpeak Apeak Nhalf residual S drop Tfinal')
    for Q,j in [(60000,0),(90000,1),(65000,0)]:
        a=run(Q,j,save='history%d.dat'%Q)
        b=run(Q,j,accuracy=1)
        print('change', '%.7g'%abs(a[0]-b[0]))
