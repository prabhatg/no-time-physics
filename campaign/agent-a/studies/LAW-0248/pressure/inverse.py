"""Inverse on a terminal abundance circle for the nonlinear thermal scalar."""
import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp
from heat import M,s0,baryon,t,family,run,out
from rival import trial
target=.1200/.02237
mfit=5.43157422
masses=[3.8280426,4.3663323,mfit,6.,8.,10.,20.]
def hub(r,Y,V):
    return (np.sqrt(V*V+(1+Y)*(4*r+Y*Y))-V)/(2*(1+Y))
class Response:
    def __init__(self,profile,m):
        self.model=profile
        self.C=3*M*M*(m*.001)**2
        self.unit=1e36/self.C
        self.i=self.end(170.)
        self.f=self.end(140.)
    def end(self,T):
        # Same particular solution convention as LAW-0243.
        r,F,A,U,s=self.model(T)*[self.unit,self.unit,1,self.unit,1e27]
        x=np.linspace(max(T-.5,t[0]),min(T+.5,t[-1]),41)-T
        a,b,c,d,_=self.model(x+T).T
        u=Polynomial.fit(x,d*self.unit,4)
        l=Polynomial.fit(x,c,4)
        p=Polynomial.fit(x,-self.unit*(a*(u(x)+l(x)*u.deriv()(x))+b*u(x)/2),3)
        scale=np.sqrt(4*target*baryon*s/(s0*self.C))
        return r,F,p(0),np.sqrt(r)*(U+A*p.deriv()(0)),scale,s
    def evolve(self,z,reverse,step):
        def ode(T,v):
            q,V=v.reshape(2,-1)
            r,F,A,U,_=self.model(T)
            h=hub(r*self.unit,q+F*self.unit,V)
            return np.r_[(V/h-U*self.unit)/A,(-q/h-3*V)/A]
        sol=solve_ivp(ode,(140,170) if reverse else (170,140),z.ravel(),
                      method='DOP853',max_step=step,rtol=3e-11,atol=2e-20)
        assert sol.success
        return sol.y[:,-1].reshape(2,-1)
    def independent(self,z,step):
        # Forward in the two variables of the area argument, with tangent matrix.
        r,F,_,_,_,_=self.i
        Y=z[0]+F
        init=np.r_[Y,hub(r,Y,z[1]),1,0,0,1]
        def ode(T,v):
            Y,h,a,b,c,d=v
            r,_,A,_,_=self.model(T)
            B=r*self.unit+Y*Y/4
            u=Y/(2*h*h)-1
            w=-2*B/h**3
            l=.5/h
            k=-u-3
            return np.array([B/h**2-1-Y,Y/(2*h)-2*h,
                             a*u+c*w,b*u+d*w,a*l+c*k,b*l+d*k])/A
        sol=solve_ivp(ode,(170,140),init,method='DOP853',max_step=step,
                      atol=[1e-20,1e-18,1e-13,1e-13,1e-13,1e-13],rtol=2e-13)
        assert sol.success
        y,h,a,b,c,d=sol.y[:,-1]
        r,F,p,v,k,s=self.f
        V=(r+y*y/4)/h-(1+y)*h
        return self.energy(np.array([y-F,V]),self.f),(a*d-b*c)*self.i[-1]/s
    @staticmethod
    def energy(z,end):
        r,F,p,v,k,s=end
        phi=1+F+z[0]
        return ((z[0]-p)**2+(z[1]-v)**2/phi)/(np.sqrt(phi)*k*k)
    def solve(self,n,step=.055):
        r,F,p,v,k,s=self.f
        theta=np.arange(n)*2*np.pi/n
        q=np.full(n,p)
        for _ in range(5):q=p+k*np.cos(theta)*(1+F+q)**.25
        z=np.array([q,v+k*np.sin(theta)*(1+F+q)**.75])
        assert max(abs(self.energy(z,self.f)-1))<1e-12
        initial=self.evolve(z,True,step)
        r,F,p,v,k,s=self.i
        e=self.energy(initial,self.i)
        j=np.argmin(e)
        forward=self.evolve(np.column_stack(([p,v],initial)),False,step)
        en=self.energy(forward,self.f)
        check=max(abs(en[1:]-1))
        assert check<1e-4,check
        # A periodic three-point parabola to refine the sampled minimum.
        l=e[j-1]-e[j]
        u=e[(j+1)%n]-e[j]
        correction=(l-u)**2/(8*(l+u)) if l+u>0 else 0.
        return (en[0],e[j],e[j]-correction,e.max(),e[j]*k*k/(4*r),
                check,j,initial[:,j])
def main():
    base=family('base')
    out('m no_input/target min_grid min_interp max_grid linear_min min_grid/radiation roundtrip_error phase_index/128 q V alt_forward area_ratio')
    for m in masses:
        R=Response(base,m)
        a,b,c,d,r,err,j,x=R.solve(128)
        val,area=R.independent(x,.025)
        out(m,a,b,c,d,(np.sqrt(a)-1)**2,r,err,j,*x,val,area)
        assert abs(area-1)<1e-4 and abs(val-1)<1e-4
        assert abs(run(base,m)(140)/(target*a)-1)<.001
        if m==20:
            res=R.solve(512,.025)
            out('fine 20 no_input min_grid min_interp max_grid min_grid/radiation roundtrip index/512 q V',*res[:-1],*res[-1])
            assert abs(res[2]-c)<1e-5 and r<1e-10
    out('profile m no_input min_grid min_interp max_grid linear_min')
    for m in (mfit,20.):
        profiles=[(n,family(n)) for n in ['direct','low','high']]
        for phase in [0,np.pi/2]:
            k,delta,models=trial(base,m,phase)
            profiles.extend(zip(['minus%.2f'%phase,'plus%.2f'%phase],models))
        for name,model in profiles:
            a,b,c,d,*_=Response(model,m).solve(64)
            out(name,m,a,b,c,d,(np.sqrt(a)-1)**2)
if __name__=='__main__':main()
