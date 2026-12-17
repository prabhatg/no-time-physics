"""Two oppositely biased currents on the exact n=0 manifold. Units GeV, x=m t."""
import numpy as np
from math import sqrt,exp,log,expm1,pi
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from flow import M,H0,bath,target,hub
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
@lru_cache(None)
def table(mode):
    tr,_,e,_=bath(mode)
    t=e.x
    heat=e(t,1)/t**3
    return CubicSpline(t,np.array([e(t)/t**4,tr(e(t))/t**4,heat]).T)
def row(*args):
    return ' '.join(a if isinstance(a,str) else '%.12g'%a for a in args)
def go(args,return_path=False):
    label,f,mev,coef,seed,cut,step,mode=args
    m=mev*1.e-12
    C=3*(M*m)**2
    u=H0/m
    tab=table(mode)
    ideal=pi**2*10.75/30
    def rates(t):
        if t<.005: return ideal,0.,4*ideal
        return tab(t)
    def model(z):
        Q,l,T,Y,V,N=z
        e,d,cv=rates(T)
        b=e*T**4/C
        F=d*T**4/C
        K=2*l*l/3
        U=u*u*expm1(2*Q)**2
        h=hub(b+K+U,Y,V)
        # g=gamma/m = coefficient(T) * T³. The transformed T equation divides out T³.
        A=.5*coef*.0335**5/(m*f*f)
        if cut==2: A/=1+(2*M*m*l/(f*.1*max(T,1e-100)))**2
        if cut==1 and T<160: A*=exp(max(-700,.83*(T-160)))
        if label=='cold': A=0.
        return U,K,b,F,h,A*T**3,(2*A*C*K-h*T*(4*e-d))/cv
    def ode(x,z):
        Q,l,T,Y,V,N=z
        U,K,b,F,h,g,Tp=model(z)
        return [l/exp(Q),-3*u*u*exp(Q)*expm1(2*Q)-(3*h+g)*l,Tp,V,4*U-2*K+F-Y-3*h*V,h]
    def acc(x,z):return z[3]/2-model(z)[4]**2 if z[0]<log(.97) else -1.
    acc.direction=-1
    def event(temp):return lambda x,z:z[2]-temp
    def peak(x,z):return model(z)[-1]
    peak.direction=-1
    ini=[log(1e-16),(sqrt(21)-3)/2*u*1e-16,seed,4*u*u,0.,0.]
    ts=[.155,130.,159.5,170.]
    events=[acc]+[event(t) for t in ts]+([peak] if label!='cold' else [])
    s=solve_ivp(ode,(0,5200),ini,method='DOP853',max_step=step,rtol=2.e-10*(step/.4)**2,
         atol=np.array([1e-18,1e-20,1e-29,2e-17,2e-17,1e-14])*(step/.4)**2,events=events,dense_output=True)
    assert s.success and s.y[2].max()<2400 and min(s.y[2])>=-1e-23
    if return_path:return s,model,ode
    def read(x,z):
        Q,l,T,Y,V,N=z
        U,K,b,F,h,g,Tp=model(z)
        dphi=2*M*m*l
        entropy=(4*b-F)*C/(3*T) if T>0 else 0.
        lnS=log(entropy)+3*N if entropy else -999.
        # A diagnostic only while trace is oscillating. See trial.py for the leading velocity subtraction.
        E=((Y-F)**2+V*V+3*h*(Y-F)*V)
        return [x,N,T,exp(Q),l,Y,V,h,U+K,b,4*U-2*K,F,g,lnS,dphi/(f*T) if T else 0.,E*C/(4*entropy*target) if entropy else -1.]
    out=[]
    for tag,xs,zs in zip(['exit','QCD','130','159','170','peak'],s.t_events,s.y_events):
        for j,(x,z) in enumerate(zip(xs,zs)):
            if tag in ['peak','exit'] and j>0:break
            out.append(row(label,tag+str(j),*read(x,z)))
    Tm=s.y[2].max()
    if len(events)>5 and len(s.t_events[-1]):Tm=max(Tm,max(s.y_events[-1][:,2]))
    idx=np.argmax(s.y[2])
    x0=s.t_events[0][0] if len(s.t_events[0]) else -1
    last=read(s.t[-1],s.y[:,-1])
    out.append(row(label,'late',*last))
    t=np.linspace(350,900,2751)
    z=s.sol(t)
    P=np.array([read(x,y) for x,y in zip(t,z.T)])
    cutT=P[:,2]>130
    def maxbias(a):return np.max(np.abs(P[a,14])) if np.any(a) else -1.
    # Did the rolling field fall below 1% of the bath at any step?
    K,Vq,b,F,h,g,tt=np.array([model(zz) for zz in s.y.T]).T
    r=(K+Vq)/np.maximum(b,1.e-100)
    if label=='central' or label=='fine':
        a0=2*M*m*s.y[1]/f/np.maximum(s.y[2],1e-99)
        i,j=np.argmin(s.y[2]),np.argmax(abs(a0))
        for nm,ix in [('minimum',i),('bias',j)]:
            out.append(row(label,nm,*read(s.t[ix],s.y[:,ix])))
        if label=='central':
            np.savetxt('passage.csv',P[::10],fmt='%.12g',delimiter=',',header='mt,N,T,q,dq,Y,V,h,UplusK,b,driver,F,g,lnS,bias,C')
    return row(*args,x0,Tm,maxbias(cutT),maxbias(P[:,2]>.0001),r.min(),last[2],last[8],last[9],last[8]/last[9] if last[9]>0 else -1.,last[-1]),out
def grid():
    for name,f,m,c,s,w,h,k in [
        ('central',1,5,18,1,0,.4,0),('fine',1,5,18,1,0,.2,0),
        ('f250',.25,5,18,1,0,.4,0),('f500',.5,5,18,1,0,.4,0),
        ('f2000',2,5,18,1,0,.4,0),('f4000',4,5,18,1,0,.4,0),
        ('low',1,5,15,1,0,.4,0),('high',1,5,21,1,0,.4,0),
        ('m4',1,4,18,1,0,.4,0),('m6',1,6,18,1,0,.4,0),
        ('cap',1,5,18,1,2,.4,0),('gate',1,5,18,1,1,.4,0),('cold',1,5,18,0,0,.4,0),
        ('warm0',1,5,18,0,0,.4,0),('plus',1,5,18,1,0,.4,1),('minus',1,5,18,1,0,.4,-1)]:
        yield (name,f*1e6,m,c,s,w,h,k)
if __name__=='__main__':
    print('name f_GeV m_meV k Tseed cut step mode xexit Tmax maxbias_hot maxbias_above100keV minfield_b Tlast field b ratio Cproxy')
    with ProcessPoolExecutor(4) as pool, open('events.log','w') as out:
        print('name event mt N T q l Y V h field bath fieldTrace bathTrace g lnS bias Cproxy',file=out)
        for summary,events in pool.map(go,grid()):
            print(summary,flush=True)
            print(*events,sep='\n',file=out,flush=True)
