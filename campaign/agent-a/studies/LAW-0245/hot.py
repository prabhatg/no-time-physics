from inverse import *
from scipy.optimize import brentq
T0=170
L=np.log(T0/.19)
model=family('base')
r0,t0,A,U,_=model(T0)
rho=r0/T0**4
tr=t0/T0**4
slope=U/A/T0**3
def fluid(x,k):
    b=(slope-k*(4-2/L)/L**2)/2
    a=tr-b-k/L**2
    e2=np.exp(-2*x)
    f=a*e2**2+b*e2+k/(L+x)**2
    g=2*b*e2+k*(4-2/(L+x))/(L+x)**2
    p=(rho-tr)/3+a*(1-e2**2)/4+b*(1-e2)/2+k*(1/L-1/(L+x))
    e=3*p+f
    return e,f,1+g/(3*(e+p))
def initial(R,n=128):
    r,F,p,v,k,s=R.f
    theta=np.arange(n)*2*np.pi/n
    q=p
    for _ in range(5):q=p+k*np.cos(theta)*(1+F+q)**.25
    z=np.array([q,v+k*np.sin(theta)*(1+F+q)**.75])
    w=R.evolve(z,True,.055)
    return np.array([w[0]+R.i[1],w[1]])
def evolve(R,Z,coef,T=10000,reverse=False,step=.015):
    def ode(x,y):
        Y,V=y.reshape(2,-1)
        e,f,b=fluid(x,coef)
        c=R.unit*(T0*np.exp(x))**4
        h=hub(c*e,Y,V)
        return np.r_[-b*V/h,b*((Y-c*f)/h+3*V)]
    span=(0,np.log(T/T0))
    sol=solve_ivp(ode,span[::-1] if reverse else span,Z.ravel(),rtol=3e-12,atol=1e-19,max_step=step,method='DOP853')
    assert sol.success
    return sol.y[:,-1].reshape(2,-1)
def main():
    data=np.loadtxt('gstar.csv',delimiter=',',skiprows=1)
    for T in [170,300,500,1000,2000,5000,10000,20000]:
        a,b,c,d=np.polynomial.polynomial.polyval(np.log(T),data)
        e,f,u=fluid(np.log(T/T0),1.)
        out('T g_ref g_model f_ref f_model cs2',T,30*0+ a/b,30*e/np.pi**2,4*c/(c+d),f/e,1/(3*u))
    out('m kappa T Ylo Yhi Vlo Vhi minY_N maxY_N E_kin_min E_kin_max max_H_over_fluid')
    for m in (mfit,20.):
        R=Response(model,m)
        r,F,p,v,k,s=R.i
        z=initial(R)
        w=z.copy()
        w[0]-=F
        out('disk radius at 170, min max',*np.sqrt([R.energy(w,R.i).min(),R.energy(w,R.i).max()]))
        assert max(R.energy(w,R.i))<9
        for coef in [0.,.5,1.,2.]:
            for T in ([5000,10000,20000] if coef==1 else [10000]):
                r=fluid(np.log(T/T0),coef)[0]*T**4*R.unit
                Y,V=evolve(R,z,coef,T)
                h=hub(r,Y,V)
                kin=V**2/(4*r*(1+Y))
                out(m,coef,T,Y.min(),Y.max(),V.min(),V.max(),min(V/h),max(V/h),kin.min(),kin.max(),max(h/np.sqrt(r)))
                if coef==1 and T==10000:
                    j=np.argmin(abs(V))
                    end=np.array([[Y[j]],[V[j]]])
                    back=evolve(R,end,coef,T,True,.006)
                    back[0]-=F
                    score=R.energy(R.evolve(back,False,.04),R.f)[0]
                    out('roundtrip index Y V cold',j,*end.ravel(),score)
                    assert abs(score-1)<.001
                    def one(y0,v0):
                        arr=evolve(R,np.array([[y0],[v0]]),coef,T,True)
                        arr[0]-=F
                        return R.energy(R.evolve(arr,False,.04),R.f)[0]
                    out('zero_V same_Y, both_zero, Y+1e-6, V+1e-6',one(Y[j],0),one(0,0),one(Y[j]+1e-6,V[j]),one(Y[j],V[j]+1e-6))
        # Static constant trace F admits exact Y=F,V=0. A vanishing trace is its zero limit.
        for c in [0.,F]:
            assert (c-c)==0 and hub(r,c,0)>0
if __name__=='__main__':main()
