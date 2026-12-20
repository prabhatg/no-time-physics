"""Independent coupled geometry audit, dimensionless units."""
import numpy as np
from scipy.integrate import quad_vec, solve_ivp
from scipy.optimize import brentq

D=np.array([[0.,1.],[1.,0.]])
A=np.diag([1.,4.])
eye=np.eye(2)
def work(g,s):
    # Use powers of the two normal modes to synthesize three port readings.
    lam,V=np.linalg.eigh(A+g*D)
    modes=np.array([[1.,0],[0,1],[1,1]])@V
    a,b,p=(modes**2)@(1/(s*s+lam))/2
    R=np.array([[2*a,p-a-b],[p-a-b,2*b]])
    T=R@D
    return np.array([np.trace(T),-np.trace(T@T)])/(2*np.pi)

def derivatives(g):
    h=np.sqrt(4-g*g)
    v=np.sqrt(5+2*h)
    return np.array([-g/(2*h*v),-2/(h**3*v)-g*g/(2*h*h*v**3)])

print('strain ground_slope ground_curvature max_error')
for g in [0.,-.5,.5,-1.,1.,-1.5,1.5]:
    y,err=quad_vec(lambda s:work(g,s),0,np.inf,epsabs=1e-12,epsrel=1e-12)
    diff=max(abs(y-derivatives(g)))
    print(f'{g:.1f} {y[0]:.9f} {y[1]:.9f} {diff:.1e}')
    assert diff<1e-9

print('k b positive_min curvature')
roots=[]
for b in [1/8,1/4]:
    k=1/16
    x=brentq(lambda g:k+b*g*g+derivatives(g)[0]/g,1e-9,1)
    c=k+3*b*x*x+derivatives(x)[1]
    roots.append(x)
    print(f'{k:.4f} {b:.3f} {x:.9f} {c:.9f}')
    assert c>0
assert abs(roots[0]-roots[1])>.05

def run(k,d):
    b=1/8
    def rhs(t,y):
        g,u=y[:2]
        S=y[2:].reshape(4,4)
        K=A+d*g*D
        L=np.block([[0*eye,eye],[-K,0*eye]])
        return np.r_[u,-k*g-b*g**3-d*S[0,1],(L@S+S@L.T).ravel()]
    def energy(y):
        g,u=y[:2]
        S=y[2:].reshape(4,4)
        return ((u**2+k*g*g+np.trace(S[2:,2:]+(A+d*g*D)@S[:2,:2]))/2+b*g**4/4)
    start=1e-6
    initial=np.r_[start,0.,np.diag([.5,.25,.5,1.]).ravel()]
    times=np.linspace(0,30,301)
    sol=solve_ivp(rhs,(0,30),initial,method='DOP853',rtol=1e-12,
                  atol=1e-18,t_eval=times)
    assert sol.success and len(sol.t)==len(times)
    e=max(abs(energy(y)-energy(initial)) for y in sol.y.T)
    freq2,V=np.linalg.eigh([[k,d*np.sqrt(.75)],[d*np.sqrt(.75),9]])
    linear=V[0]**2@np.cos(np.sqrt(freq2[:,None]+0j)*times).real
    diff=max(abs(sol.y[0]/start-linear))
    print(f'{k:.4f} {d} {freq2[0]:.9f} {freq2[1]:.9f} {linear[-1]:.7f} {diff:.2e} {e:.2e}')
    assert diff<1e-6 and e<1e-10

print('k coupled low_freq2 high_freq2 final_ratio max_error energy_drift')
for k in [1/16,1/8]:
    for d in [0,1]:
        run(k,d)
