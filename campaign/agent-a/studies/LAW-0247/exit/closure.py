"""Independent h, Y formulation with thermal-section events, nominal candidate."""
from scipy.integrate import solve_ivp
from scipy.special import erfc
from gate import R, m, out, vac, bath, np
def ode(t,z):
    y,h,d,b=z
    a=.005*erfc(t/np.sqrt(200.))
    j=.001*np.exp(-t*t/200)/np.sqrt(2*np.pi)
    v=(a+d+b+.25*y*y)/h-(1+y)*h
    return [v,.5*y-2*h*h,j-(3*h+.4)*d,.4*d-h*(4*b-bath(b))]

def event1(t,z):return z[-1]-R.i[0]
def event2(t,z):return z[-1]-R.f[0]
event1.direction=event2.direction=-1
init=.01+vac[0]
sol=solve_ivp(ode,(-120.,120.),[4*init,np.sqrt(init),0,vac[0]],events=[event1,event2],
              max_step=.1,method='DOP853',rtol=1e-11,atol=1e-19)
assert sol.success
for j,end in enumerate((R.i,R.f)):
    z=sol.y_events[j][0]
    t=sol.t_events[j][0]
    v=ode(t,z)[0]
    q=np.array([z[0]-end[1],v])
    e=R.energy(q,end)
    out('section GeV x Y h V E',170-30*j,t,z[0],z[1],v,e)
    if j==0:
        clean=R.energy(R.evolve(q[:,None],False,.045).flatten(),R.f)
        zero=R.energy(R.evolve(np.array(R.i[2:4])[:,None],False,.045).flatten(),R.f)
out('terminal E cutoff_at_170 no_incoming',e,clean,zero)
assert abs(e-1.060871)<.0001 and abs(e-clean)<.001 and abs(zero-1)<.001
out('Gamma_meV Yukawa_10TeV sigma_ps',m*.4,np.sqrt(8*np.pi*.4*m*1e-3/1e13),10*6.582119569e-16/(m*.001)*1e12)
