"""Controlled sourced-field benchmarks. Lab energy to source mass is an explicit coupling."""
import numpy as np
from scipy.integrate import quad
from actuator import trial
def potential(x,b,G,D):
    return -G*D*(1/np.hypot(x-1,b)-1/np.hypot(x+1,b))
def accel(x,b,G,D,forecast):
    if forecast:return -G*D*((x-1)/np.hypot(x-1,b)**3-(x+1)/np.hypot(x+1,b)**3)
    # Five-point force stencil applied to the independently summed potential.
    h=.0001
    return -(potential(x-2*h,b,G,D)-8*potential(x-h,b,G,D)+8*potential(x+h,b,G,D)-potential(x+2*h,b,G,D))/(12*h)
def shell_lapse(m,total,G,forecast):
    ri,ro=1.,3.
    if forecast:return np.sqrt((1-2*G*m/ri)*(1-2*G*total/ro)/(1-2*G*m/ro))
    log_change=quad(lambda r:G*m/(r*(r-2*G*m)),ri,ro,epsabs=1e-13)[0]
    return np.sqrt(1-2*G*total/ro)*np.exp(-log_change)
def experiment(i,c,forecast):
    M,v=c.get('M',8.),c.get('v',.6)
    d=trial(M=M,v=v,forecast=forecast);Y=d['return_yield'];G=c.get('grav',.008)
    # At the apex the spent cell and stopped actuator leave D net heat/mass.
    # At home the clock and external-work reservoir contribute the opposite amount.
    D=d['conditional_recoil']-.04
    d.update(right_source=Y*D,left_source=d['clock_work']-d['external_work'],grav_coupling=G)
    assert abs(d['right_source']+d['left_source'])<2e-12
    if i=='G143':
        x=c['probe'];a=accel(x,.7,G,D,forecast)
        d.update(heralded_force=a,unheralded_force=Y*a)
        return Y*a,0.,d
    if i=='T80':
        a,b=[potential(x,1.,G,D) for x in [-1.,1.]]
        dt=c['duration'];omega=.65
        # Linearized lapse perturbations. No unannounced second-order terms.
        if forecast:cycles=dt*omega*(b-a)/(2*np.pi)
        else:
            steps=int(np.ceil(omega*dt))+1
            ticks=[]
            for shift in (a,b):
                clock=np.array([1.,1.],complex)/np.sqrt(2);total=0.
                for _ in range(steps):
                    old=clock[1];clock[1]*=np.exp(-1j*omega*(1+shift)*dt/steps)
                    total-=np.angle(clock[1]/old)
                ticks.append(total)
            cycles=(ticks[1]-ticks[0])/(2*np.pi)
        width=np.pi/.2  # fixed proper cavity half-round-trip length
        def cavity_count(lam,shift):
            gtt=1+2*lam*shift;gxx=1-2*lam*shift
            coordinate_width=width/np.sqrt(gxx)
            return dt/(2*coordinate_width/np.sqrt(gtt/gxx))
        light=(cavity_count(1e-15j,b)-cavity_count(1e-15j,a)).imag/1e-15
        assert abs(light/.2-cycles/.65)<2e-10
        d.update(conditional_cycles=cycles,expected_cycles=Y*cycles,
                 light_count_shift=light,left_lapse_shift=a,right_lapse_shift=b)
        return cycles,0.,d
    if i=='G144':
        b=c['impact']
        if forecast:
            F=lambda u:np.arcsinh(u/b)
            half=2*G*D*((F(2)-F(-1))-(F(4)-F(1)))
            delay=2*half
        else:
            def travel(l,r):
                return quad(lambda x:1-2*potential(x,b,G,D),l,r,epsabs=1e-13)[0]
            delay=travel(0,3)-travel(-3,0)
        d.update(conditional_delay=delay,mean_delay=Y*delay)
        return delay,delay/2,d
    if i=='T81':
        tau=c['duration'];phase=tau*(potential(1.,1.,G,D)-potential(-1.,1.,G,D))
        if forecast:z=(1-Y)+Y*np.exp(1j*phase)
        else:
            psi=np.array([1.,1.])/np.sqrt(2);moved=psi*np.array([np.exp(1j*phase),1])
            rho=(1-Y)*np.outer(psi,psi.conj())+Y*np.outer(moved,moved.conj())
            z=2*rho[0,1]
        d.update(hit_phase=phase,visibility=abs(z),fringe_x=z.real,fringe_y=z.imag)
        return abs(z),1.,d
    m,total=2.5,5.5
    n0=shell_lapse(m,total,G,forecast);n1=shell_lapse(m-D,total,G,forecast)
    def proper_shells(inner):
        return ((1-np.sqrt(1-2*G*inner))/G,
                3*(np.sqrt(1-2*G*inner/3)-np.sqrt(1-2*G*total/3))/G)
    before,after=proper_shells(m),proper_shells(m-D)
    length=lambda inner:quad(lambda r:1/np.sqrt(1-2*G*inner/r),1.,3.)[0]
    d.update(center_before=n0,center_after=n1,outer_lapse=np.sqrt(1-2*G*total/3),
             ADM_total=total,proper_shell_mass_change=sum(after)-sum(before),
             radial_length_change=length(m-D)-length(m))
    return n1-n0,G*D*(1-1/3),d
