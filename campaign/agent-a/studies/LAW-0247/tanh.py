"""Tanh conversion hazard in one conserved plasma. No resets at any boundary."""
from thermal import *
from scipy.integrate import DOP853
from scipy.optimize import brentq
from inverse import baryon,s0
def eos_model(n,width):
    Ts=np.linspace(140,170,4001)
    r,F,A,U,S=model(Ts).T
    a=U[0]/A[0]*Ts[0]/(4*r[0]-F[0]+U[0]/A[0]*Ts[0])
    vac=(F[0]-a*r[0])/(4-a)
    X=np.linspace(0,2.8,18001)[1:]
    E,G,D=History(n=n,width=width).at(X)
    hot=170*np.exp(X)
    E=E.ravel()*hot**4
    G=G.ravel()*hot**4
    trace=CubicSpline(np.r_[r,E],np.r_[F,G])
    temp=CubicSpline(np.r_[r,E],np.r_[Ts,hot])
    def bath(b):
        return np.where(b<r[0],F[0]+a*(b-r[0]),trace(b))
    def temperature(b):
        return np.where(b<r[0],140*(np.maximum(b-vac,0)/(r[0]-vac))**((1-a)/(4-a)),temp(b))
    return bath,temperature,vac,a
def integrate(grid,n=512,width=.12,step=.35,offset=8):
    u,w,ratio,m=grid.T
    g=ratio*u
    bath,temp,vac,a=eos_model(n,width)
    unit=1.e36/(3*(2.435e27*m*.001)**2)
    floor=unit*vac
    z=np.vstack([4*(u**2+floor),u*0,u**2,u*0,floor,u*0]).ravel()
    def ode(x,z):
        Y,V,L,d,b,N=z.reshape(6,-1)
        c=.5*u*(1+np.tanh((x*u-offset)/w))
        h=hub(L+d+b,Y,V)
        f=bath(b/unit)*unit
        return np.array([V,4*L+d+f-Y-3*h*V,-c*L,c*L-(3*h+g)*d,g*d-h*(4*b-f),h]).ravel()
    last=floor
    peak=floor
    states=np.full((len(u),6),np.nan)
    r,t=model(170.)[:2]
    boundary=r*unit
    responses={mm:Response(model,mm) for mm in np.unique(m)}
    def late(z):
        y,v,L,d,b,N=z.reshape(6,-1)
        h=hub(L+d+b,y,v)
        f=bath(b/unit)*unit
        T=temp(b/unit)
        s=(4*b-f)/(3*T*1.e9)
        K2=4*.1200/.02237*baryon/s0*s
        # Project oscillatory residual with the leading derivative of the late trace.
        V0=-a*h*(4*b-f)
        amp=((y-f)**2+(v-V0)**2/(1+y))/(np.sqrt(1+y)*K2)
        assert np.max(T)<140 and np.min(T)>1
        return np.c_[T,(L+d)/(b-floor),amp,N,s]
    for x0,x1 in [(0.,1150.),(1150.,1450.)]:
        sol=DOP853(ode,x0,z,x1,max_step=step,rtol=3.e-11*step**2,atol=3.e-15*step**2)
        while sol.status=='running':
            sol.step()
            b=sol.y.reshape(6,-1)[4]
            peak=np.maximum(peak,b)
            for i in np.where((last>=boundary)&(b<boundary))[0]:
                sample=sol.dense_output()
                xx=brentq(lambda X:sample(X).reshape(6,-1)[4,i]-boundary[i],sol.t_old,sol.t)
                y,v,L,d,bb,N=sample(xx).reshape(6,-1)[:,i]
                R=responses[m[i]]
                states[i]=[(L+d)/bb,R.energy([y-t*unit[i],v],R.i)**.5,N,(4*r-t)*unit[i]/(3*170.e9),xx,hub(L+d+bb,y,v)]
            last=b
        assert sol.status=='finished'
        z=sol.y.copy()
        if not x0:earlier=late(z)
    T,res,C,N,s=late(z).T
    entropy=s/states[:,3]*np.exp(3*(N-states[:,2]))
    return np.c_[grid,temp(peak/unit),states[:,:2],entropy,T,res,earlier[:,2],C]
def main():
    grid=np.array([[u,w,g,mfit] for g in [.3,1.,4.] for u in [.1,.15,.2,.3] for w in [.5,1,1.5,2,2.5,3]])
    out('u width gamma/u m Tmax source170 A170 S_end/S170 T_end source_end C1150 C1450')
    result=integrate(grid)
    for row in result:out(*row)
    for rate in [.3,1.,4.]:
        rr=result[result[:,2]==rate]
        passes=abs(rr[:,-1]-1)<.10
        clean=(rr[:,5]<1.e-6)&(rr[:,6]<.05)
        out('rate pass clean both',rate,passes.sum(),clean.sum(),(passes&clean).sum())
    sub=grid[(grid[:,1]==2)&(grid[:,0]<=.15)]
    for n,w,h,offset in [(128,.12,.3,8),(512,.12,.175,8),(2048,.12,.3,8),(512,.24,.3,8),(512,.12,.3,16)]:
        data=integrate(sub,n,w,h,offset)
        out('sensitivity mesh join step center C',n,w,h,offset,*data[:,-1])
if __name__=='__main__':main()
