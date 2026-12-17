import numpy as np
from math import pi, sqrt, exp, tanh, log
from scipy.integrate import solve_ivp,quad
M=2.435e18
A=1500**4
m=5e-12
u=1500**2/sqrt(3)/M/m
def approach(step):
    def ode(t,y):
        a,l,Y,V,N=y
        q=exp(a)
        U=u*u*(1-q*q)**2
        K=2*l*l/3
        h=(sqrt(V*V+(1+Y)*(4*(K+U)+Y*Y))-V)/(2*(1+Y))
        return l/q,3*u*u*q*(1-q*q)-3*h*l,V,4*U-2*K-Y-3*h*V,h
    def zero(t,y):return y[0]
    zero.terminal=True
    s=solve_ivp(ode,(0,700),[log(1e-16),u*(sqrt(21)-3)*.5e-16,4*u*u,0,0],method='DOP853',rtol=1e-11,atol=1e-20,max_step=step,events=zero)
    a,l,Y,V,N=s.y_events[0][0]
    v=2*M*m*l
    print('mt,l,Y,V,N,v,K/A',*(f'{x:.12g}' for x in [s.t[-1],l,Y,V,N,v,v*v/(2*A)]))
    return v
def ideal(L):
    return quad(lambda p:p*p*sqrt(1+p*p)*(np.cosh(pi*sqrt(L*L-.25))/np.sinh(pi*L*sqrt(1+p*p)))**2,0,15,epsabs=1e-14)[0]*L**2/pi**2
def run(L,N,case='loop',refine=0):
    loop=case=='loop'
    live=case in ('loop','tuned')
    cut,dp,tol=[(5,.04,2e-9),(8,.02,2e-10),(12,.01,2e-11)][refine]
    p=(np.arange(round(cut/dp))+.5)*dp
    k=p*p
    B=N*L*L/pi**2
    def mass(h):
        r=tanh(h)
        return (r*r,2*r*(1-r*r)) if case!='zero' else (1.,0.)
    def loopE(s):return B*((s*s*(log(s)-1.5) if s else 0)+1.5)/32 if loop else 0.
    def ode(x,z):
        h,d=z[:2].real
        s,ds=mass(h)
        y,r=z[2:].reshape(2,-1)
        acc=0.
        if live:
            delE=(s*(log(s)-1)/16 if loop and s>0 else 0.)+.5*dp*(k@(y.real**2+y.imag**2-.5/np.sqrt(k+s)))
            acc=-ds*B*delE/(2*L*L)
        out=np.empty_like(z)
        out[:2]=d,acc
        a,b=out[2:].reshape(2,-1)
        a[:]=r
        b[:]=-(k+s)*y
        return out
    def finish(t,z):return abs(z[0].real)-8
    finish.terminal=True
    finish.direction=1
    w=np.sqrt(k+mass(-8)[0])
    z0=np.r_[-8.,1/L,1/np.sqrt(2*w),-1j*np.sqrt(w/2)]
    sol=solve_ivp(ode,(0,100*L),z0,rtol=tol,atol=.001*tol,events=finish,method='DOP853')
    assert sol.success
    h,d=sol.y[:2,-1].real
    w=np.sqrt(k+mass(h)[0])
    y,r=sol.y[2:,-1].reshape(2,-1)
    E=B*.5*dp*(k@abs(r+1j*w*y)**2)
    W=max(abs(1+2*(y.conj()*r).imag))
    conservation=(L*d)**2-1+E+loopE(mass(h)[0])-loopE(mass(-8)[0])
    print(case,L,N,refine,*(f'{x:.10g}' for x in [sol.t[-1],h,max(sol.y[0].real),L*d,E,E*R,conservation,W]),flush=True)
    if live:
        assert abs(conservation)<3e-6
    elif case=='zero': assert E<1e-16
    else:assert abs(E/ideal(L)-1)<1e-4
    return E
v1=approach(.16)
v=approach(.08)
R=v*v/(2*A)
assert abs(v1/v-1)<1e-8
print('case L N refine mt h_end h_max vout/vin r_particles/K r_particles/A energyResidual wronskianError')
run(1,1,'zero')
for L in [1,2,4,8]:
    print('ideal L massGeV E/K per species',L,'%.9g'%sqrt(L*v),'%.10g'%ideal(L))
    run(L,1,'fixed')
    for n in (1,4,8,16,32):
        run(L,n)
        run(L,n,'tuned')
for L,n,case in [(1,16,'loop'),(2,32,'loop'),(8,32,'tuned')]:
    r=run(L,n,case,1)
    b=run(L,n,case,2)
    assert abs(r/b-1)<.02 and b*R>.01
