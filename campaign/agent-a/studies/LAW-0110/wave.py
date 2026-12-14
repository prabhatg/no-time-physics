"""Time-domain propagation, exact retarded Green kernel and signed stress test."""
from field import *
from scipy.integrate import solve_ivp
def independent(L,out):
    om,J,W,R=line(L)
    # Two simultaneous single-source experiments, no spectral propagation.
    # Leapfrog with a local difference stencil and matched kinetic/potential times.
    dt=1/(4*L)
    source=L*R
    y=np.zeros((2,L+1));old=y.copy()
    old[:,1:-1]=source*(.5*dt*dt)
    integrated=0;past=0;maxerr=0
    for j in range(8*L+1):
        tau=dt*j
        new=np.zeros_like(y)
        new[:,1:-1]=2*y[:,1:-1]-old[:,1:-1]+(dt*L)**2*(y[:,:-2]+y[:,2:]-2*y[:,1:-1])+dt**2*source
        Q=y[:,1:-1]@R.T
        AB=Q[0,1]
        if j:integrated+=.5*(past+AB)*dt
        past=AB
        # Exact half-step energy from the central difference variational update
        slope=L*np.diff(y)-W
        after=L*np.diff(new)-W
        conserved=(((new-y)/dt)**2).sum(axis=1)/(2*L)+(slope*after).sum(axis=1)/(2*L)
        baseline=(W*W).sum(axis=1)/(2*L)-dt**2*(source**2).sum(axis=1)/(8*L)
        maxerr=max(maxerr,max(abs(conserved-baseline)))
        if j%(L//16)==0:
            p=(new-old)/(2*dt)
            x=J[0]*J[1]/om**2
            modal=x@(1-np.cos(om*tau))
            action=x@(tau-np.sin(om*tau)/om)
            cross=4*g*g*integrated/h
            out([L,tau,tau/D0,AB,modal,integrated,action,cross,4*g*g*action/h,Q[0,0],
                 slope[0,0],-slope[0,-1],p[0].sum()/L,-p[0,L//2]*slope[0,L//2],maxerr])
        old,y=y,new
    assert maxerr<1e-8 and abs(4*g*g*integrated/h-pi/2)<1e-4
    print('leapfrog',L,maxerr,4*g*g*integrated/h)
def check_front(L,write):
    om,J,W,R=line(L)
    w=J[0]*J[1]/om**2
    g0=w.sum()
    assert abs(g0-1/16)<1e-10
    for tau in [0,.2,.35,.4375,.5,.5625,.7,1,1.5,2]:
        ab=w@(1-np.cos(om*tau))
        cross=4*g*g/h*(w@(tau-np.sin(om*tau)/om))
        if tau==.35 and L>=4096:assert abs(ab/g0)<1e-6 and abs(cross)<1e-6
        write([L,tau,ab,ab/g0,cross,g0])
def image_solution():
    # Dirichlet interval images at finite source extent using independent quadrature.
    from numpy.polynomial.legendre import leggauss
    p,u=leggauss(100)
    u=u*np.cos(p*pi/2)**4;u/=u.sum()
    a=.25+p[:,None]*half;b=.75+p[None,:]*half
    w=u[:,None]*u[None,:]
    f,put=table('images','tau green_response integrated_crossphase')
    for tau in [.35,.4375,.5,.5625,.7,1,1.5,2]:
        value=integ=0
        for i in range(-2,3):
            for sign in [-1,1]:
                dz=np.maximum(tau-abs(b-sign*a+2*i),0)
                value+=sign*(dz*w).sum()/2
                integ+=sign*(dz*dz*w).sum()/4
        put([tau,value,4*g*g*integ/h])
        if tau<=.4375:assert value==integ==0
        if tau==2:assert abs(4*g*g*integ/h-pi/2)<1e-11
    f.close()
def packets():
    # Two chiral classical pulses in the central span before either reaches a boundary.
    # Units normalized to one incoming field energy. Fixed spatial width and center.
    f,w=table('flux','rule tau energy net_momentum left_energy right_energy current middle_pressure')
    F=lambda x:np.where(abs(x)<1/32,np.cos(16*pi*x)**4,0.)
    x=np.arange(-4096,4097)/8192
    norm=sqrt((F(x)**2).sum()/8192)
    for name,a,b in [('out',1.,0.),('in',0.,1.),('balanced',1/sqrt(2),1/sqrt(2))]:
        for t in np.linspace(0,.25,129):
            R=a*F(x+.125-t)/norm;L=b*F(x-.125+t)/norm
            p=R+L;u=L-R
            E=(p*p+u*u)/2;J=-p*u
            e=E.sum()/8192;net=J.sum()/8192
            assert abs(e-1)<1e-11 and abs(net-(a*a-b*b))<1e-11
            w([name,t,e,net,(E[:4096].sum()+.5*E[4096])/8192,(E[4097:].sum()+.5*E[4096])/8192,J[4096],E[4096]])
    f.close()
def ranging():
    f,w=table('range','e b M annulus coord_flight boundary_flight roundtrip_B proper_distance root_error shell_A shell_B')
    for e,b in [(0,10),(.02/128,10),(.01,10),(.02,10),(.034,10),(.02,12)]:
        M,D,a,n,m,u,alpha,ell=geo(e,b,.75,1,0,2)
        t=quad(lambda r:1/(1-2*m/r),4,b)[0]
        z=quad(lambda r:1/root(r,m),4,b)[0]
        mu=4*(1-root(4,m))
        err=abs(add(4,0,mu)-m)
        assert max(abs(t-ell),err)<1e-10
        w([e,b,M,m,ell,ell/alpha,2*ell*n/alpha,z,err,mu,u])
    f.close()
if __name__=='__main__':
    f,w=table('wave','L tau boundary_time response modes integral exact_integral cross_phase modal_phase AA left_reaction right_reaction momentum mid_flux conservation')
    for L in [256,1024,2048]:independent(L,w)
    f.close()
    f,w=table('front','L tau response normalized phase G')
    for L in [256,1024,4096,16384,65536]:check_front(L,w)
    f.close()
    image_solution();packets();ranging()
