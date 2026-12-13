"""Independent classical radial Einstein-scalar constraint and Hamiltonian flow."""
import numpy as np
from field import table,add,root,pi
from scipy.integrate import solve_ivp,quad
from multiprocessing import Pool
mi=.95;b=10.
B=b*(root(b,.95)-root(b,1.3))
alpha0=root(b,1.3)/root(b,.95)
def shape(r,c):
    x=(r-c)*pi/.9
    return np.where(abs(x)<pi/2,np.cos(x)**6,0.),np.where(abs(x)<pi/2,-6*pi/.9*np.sin(x)*np.cos(x)**5,0.)
def reference(c,H):
    def eps(r):return r*r*shape(r,c)[1]**2
    fac=H/quad(lambda r:alpha0*(1-2*mi/r)*eps(r),c-.45,c+.45,epsabs=1e-13)[0]
    def rhs(r,m):return (1-2*m/r)*fac*eps(r)
    m=solve_ivp(rhs,[c-.45,c+.45],[mi],method='DOP853',rtol=5e-14,atol=5e-15,max_step=.01).y[0,-1]
    return add(b,m,B)-1.3
def grid(L):
    dr=6/L
    r=np.linspace(4.,10.,L+1)
    R=(r[1:]+r[:-1])/2
    def rhs(y,extra=False,m0=mi):
        f,p=y
        k=p*p/(r*r)
        d=np.diff(f)
        E=(.25*(k[1:]+k[:-1])+.5*R**2*d*d)/dr
        prod=np.cumprod(1-2*E/R)
        M=prod*(m0+np.cumsum(E/prod))
        H=add(b,M[-1],B)
        al=1-B/(b*root(b,M[-1]))
        A=1-2*np.r_[m0,M[:-1]]/R
        g=al*A*prod[-1]/prod
        u=np.zeros_like(y)
        u[0,1:-1]=p[1:-1]*(g[1:]+g[:-1])/(2*dr*r[1:-1]**2)
        u[1,1:-1]=np.diff(g*R**2*d/dr)
        if not extra:return u
        rate=al*prod[-1]*root(4,m0)
        mass=E*A
        v=(R@mass)/sum(mass)
        current=-g*g*(p[1:]+p[:-1])*d/(2*dr*dr)
        return u,np.array([H,M[-1],rate,root(b,H),v,current.sum()*dr,al*prod[-1],p@u[0]-H])
    def launch(c,H,sign):
        f,grad=shape(r,c)
        y=np.array([f,sign*r*r*grad*dr])
        k=y[1]**2/r**2
        E=(.25*(k[1:]+k[:-1])+.5*R**2*np.diff(f)**2)/dr
        fac=H/(alpha0*((1-2*mi/R)@E))
        return y*np.sqrt(fac)
    return rhs,launch
def runs(L):
    rhs,launch=grid(L)
    stat=[];traj=[]
    for c in (5.5,7.,8.5):
        for H in (.0001,.01):
            ref=reference(c,H)
            for sign in (-1,1):
                y=launch(c,H,sign)
                dy,a=rhs(y,True)
                v=1e-5
                deriv=(rhs(y,True,mi+v)[1][0]-rhs(y,True,mi-v)[1][0])/(2*v)
                err=abs(deriv-a[6])
                assert err<1e-8 and sign*a[5]<0
                # varying the packet amplitude provides a second independent gradient
                fd=(rhs(y*(1+v),True)[1][0]-rhs(y*(1-v),True)[1][0])/(2*v)
                check=abs(fd-(y[1]@dy[0]-y[0]@dy[1]))
                assert check<1e-8
                stat.append([L,c,H,sign,*a,ref,a[0]-1.3-H,a[0]-1.3-ref,err,check])
    # Time runs have an identical ADM energy and pressure profile at launch.
    for sign in (-1,1):
        dt=3/(2*L)
        y=launch(7.,.01,sign)
        a0=rhs(y,True)[1]
        integ=np.zeros(3)
        for j in range(2*L+1):
            first,a=rhs(y,True)
            if j%(L//32)==0:traj.append([L,sign,j*dt,*a,*integ,a[0]-a0[0]])
            if j==2*L:break
            k2=rhs(y+dt*first/2)
            k3=rhs(y+dt*k2/2)
            k4=rhs(y+dt*k3)
            y+=dt/6*(first+2*k2+2*k3+k4)
            new=rhs(y,True)[1]
            integ+=dt/2*(new+a)[[2,3,7]]
        assert sign*(a[4]-a0[4])<0 and abs(a[0]-a0[0])<1e-7
    return stat,traj
if __name__=='__main__':
    names='ADM outer_in clock_A clock_B centroid signed_flux lapse Lagrangian'
    f,put=table('radial','L center target sign '+names+' continuum nonlinear discretization derivative_error gradient_error')
    g,w=table('flow','L sign t '+names+' tau_A tau_B action drift')
    with Pool(3) as pool:parts=pool.map(runs,[512,1024,2048])
    prior=None
    for stat,traj in parts:
        for s in stat:put(s)
        for t in traj:w(t)
        z=np.array(traj)
        s=np.array(stat)
        print(int(s[0,0]),'max drift',max(abs(z[:,-1])),'centroids',z[64,7],z[-1,7],'max constraint error',max(abs(s[:,-3])))
        assert max(abs(z[:,-1]))<1e-7
        if prior is not None:
            print('centroid change under refinement',max(abs(prior-z[:,7])))
            assert max(abs(prior-z[:,7]))<.01
        prior=z[:,7]
    f.close();g.close()
