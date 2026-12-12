"""Stress bounds and an independently driven causal scalar response."""
from shells import *
from scipy.optimize import minimize_scalar
from scipy.integrate import cumulative_trapezoid

def capacity(m):
    A,P=shell(a,0,m,0,0);B,Q=shell(b,m,M,0,0)
    return np.minimum(2*S(a,m)**3*(A-P)/a,2*S(b,m)**3*(B+Q)/b)
def bound(q):
    low=.95-q
    limit=quad(lambda m:1/capacity(m),low,.95,epsabs=1e-12)[0]
    def required(t):
        m,dm=mass(t,q,1.)
        return -dm/capacity(m)
    x=np.linspace(0,1,4097)
    k=np.argmax(required(x))
    old=-minimize_scalar(lambda t:-required(t),bounds=(x[k-1],x[k+1]),method='bounded').fun
    # Smooth profile in the cumulative allowed-time coordinate.
    T=limit*1.875/.95
    z=solve_ivp(lambda t,w:-limit*30*t*t*(1-t)**2*capacity(w),(0,1),[.95],t_eval=x,
                rtol=1e-12,atol=1e-14,max_step=.005,method='DOP853')
    m=z.y[0]
    dm=-limit/T*30*x*x*(1-x)**2*capacity(m)
    A,P=shell(a,0,m,0,dm);B,Q=shell(b,m,M,dm,0)
    assert abs(m[-1]-low)<1e-8 and max(abs(P/A))<=1 and max(abs(Q/B))<=1
    for j in range(0,len(x),16):history.writerow([q,x[j]*T,m[j],dm[j],P[j]/A[j],Q[j]/B[j]])
    return [q,limit,old,T,m[-1],max(abs(P/A)),max(abs(Q/B))]
def scalar(q,T,n,save=False):
    # External histories supply mass at t-R. Flat-coordinate retarded times are used here.
    # At radius r the angular integral averages over an interval of path lengths.
    def source(u):return proper(mass(u,q,T)[0])
    ref=rate(a,.95)
    A,B=source(0.)
    g=(1-ref)/(A/a+B/b-ref*(A+B)/D)
    def static_energy(A,B):
        return A+B-g/2*(A*A/a+2*A*B/b+B*B/b)
    u=np.linspace(-2*b,T+2*b,n+1)
    s0,s1=source(u)
    center=np.ones_like(u); exterior=np.ones_like(u)
    flux=np.zeros_like(u)
    for i,R in enumerate([a,b]):
        z=source(u-2*R)[i]
        center-=g*z/R
        # exact moving integral for a cubic interpolant
        integral=CubicSpline(u,source(u)[i]).antiderivative()
        lo=np.maximum(u[0],u-2*R)
        avg=(integral(u)-integral(lo)+(lo-u+2*R)*source(u[0])[i])/(2*R)
        exterior-=g*avg/D
        flux+=(source(u)[i]-z)/(2*R)
    luminosity=g*flux**2
    loss=simpson(luminosity,x=u)
    ratio=center/exterior
    work=static_energy(*source(T))-static_energy(A,B)+loss
    if save:
        for i in range(0,len(u),32):waves.writerow([q,T,u[i],center[i],exterior[i],ratio[i],luminosity[i]])
    return np.array([g,ratio[0],ratio[-1],rate(a,.95-q),loss,work,exterior[-1]-exterior[0]])
if __name__=="__main__":
    with open('limits.csv','w') as f,open('safe.csv','w') as tab,open('scalar.csv','w') as file,open('waves.csv','w') as g:
        out=writer(f,'q lower_bound quintic_min new_duration final_mass dec_a dec_b')
        history=writer(tab,'q time m derivative pressure_a pressure_b')
        report=writer(file,'q T coupling initial late gr radiation drive exterior_change refinement')
        waves=writer(g,'q T u C D ratio luminosity')
        for q in [0,.05,.2,.45]:
            if q:
                row=bound(q);print('duration',*row);out.writerow(row)
            for T in [6,24,96]:
                high=scalar(q,T,8192,True);low=scalar(q,T,4096)
                print('scalar',q,T,high,abs(high-low).max())
                report.writerow([q,T,*high,max(abs(high-low))])
