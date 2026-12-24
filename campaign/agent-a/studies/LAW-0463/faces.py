"""Eight-cell mixed-mode control, two glued patches, and interior quadrupole."""
from fractions import Fraction as F
from math import sin,cos,pi,sqrt
import numpy as np
from scipy.integrate import solve_ivp
def out(*a):print(*(f'{x:.10g}' if isinstance(x,(float,np.floating)) else x for x in a))
# Half-step midpoint on each right/left characteristic. Exact rational solve.
N=8
def step(x,s):
    a=[[F((i==j)*8+s*((j==(i+1)%N)-(j==(i-1)%N))) for j in range(N)]+
       [8*x[i]-s*(x[(i+1)%N]-x[i-1])] for i in range(N)]
    for j in range(N):
        row=[u/a[j][j] for u in a[j]]
        a=[row if i==j else [u-r[j]*v for u,v in zip(r,row)] for i,r in enumerate(a)]
    z=[r[-1] for r in a]
    m=[(u+v)/2 for u,v in zip(x,z)]
    f=[s*u*v for u,v in zip(m,m[1:]+m[:1])]
    for i in range(N):assert z[i]**2-x[i]**2==(f[i-1]-f[i])/2
    return z,f
def mixed(b):
    return [cos(i*pi/4+3*pi/16)+b*cos(3*i*pi/4+pi/16) for i in range(N)]
def seed(b):return [F(round(v*10**9),10**9) for v in mixed(b)]
for sign in [1,-1]:
    x,y=seed(sign*.1),seed(-sign*.04)
    for n in range(24):
        X,f=step(x,1)
        Y,g=step(y,-1)
        for k in [1,-1]:
            q=[(u*u-a*a)+k*(v*v-b*b) for a,b,u,v in zip(x,y,X,Y)]
            assert sum(q)==0 and 2*sum(q[:4])==f[-1]+k*g[-1]-f[3]-k*g[3]
            if n==0:out('sign, energy(+1) momentum(-1), face3, face7, left change',sign,k,float(f[3]+k*g[3]),float(f[7]+k*g[7]),float(sum(q[:4])))
        x,y=X,Y
# Local exchange at an interface. Retain work from changing the constitutive law separately.
for b in [.1,.04,.01]:
    k=2*pi*np.fft.fftfreq(8)
    k[4]=0
    for name,d,target in [('sine',np.sin(k),sqrt(2)),('rigid',2*k/pi,0.)]:
        def torque(u):
            y=np.array(mixed(u))
            return -(y**3)@np.fft.ifft(1j*d*np.fft.fft(y)).real
        T=(torque(b)-torque(-b))/(2*b)
        assert abs(T-target)<1e-12
        out('odd torque',name,b,round(T,8)+0.)
        for coupling in [F(1,10),F(1,3)]:
            z=seed(b)
            h=[F(round(v*10**9),10**9) for v in np.fft.ifft(1j*d*np.fft.fft([float(t) for t in z])).real]
            J=[coupling*a**3*l/2 for a,l in zip(z,h)]
            assert sum(J[:4])+sum(J[4:])+sum(-j for j in J)==0
# Deposit the two longitudinal source constraints with centered differences.
# Unit lattice. D is skew and exactly differentiates x away from the seam.
def D(x):return (np.roll(x,-1)-np.roll(x,1))/2
bump=np.zeros((9,9,9))
bump[4,4,4]=1
def axis(a,x):return (np.roll(x,-1,a)-np.roll(x,1,a))/2
grid=np.indices(bump.shape)-4
vec=np.array([axis(i,bump)*(1,-1,0)[i] for i in range(3)])
den=sum(axis(i,vec[i]) for i in range(3))
for t in range(19):
    a,b,c=(int(i*i%7) for i in range(t,t+3))
    rho=a*den
    j=-2*(b-a)*vec
    sigma=4*(c-2*b+a)*np.array([bump,-bump,0*bump])
    assert np.max(abs(2*(b-a)*den+sum(axis(i,j[i]) for i in range(3))))==0
    for i in range(3):assert not np.any(-4*(c-2*b+a)*vec[i]+axis(i,sigma[i]))
    assert np.sum(rho)==0 and np.sum((grid[0]**2-grid[1]**2)*rho)==4*a
    assert not np.any(np.sum(grid*rho,axis=(1,2,3)))
out('exact balances 48 eight-cell steps and 19 quadrupole differences')
# Bench. Two rotors linked by a torsion spring plus a nonzero quartic.
I,K,L,amp=2e-4,.04,.4,.1
T=pi/(2*sqrt(2*K/I))
def flow(t,u):return [u[1],-2*(K*u[0]+L*u[0]**3)/I,K*u[0]+L*u[0]**3]
for sign in [1,-1,0]:
    sol=solve_ivp(flow,[0,T],[sign*amp,0,0],method='DOP853',rtol=1e-12,atol=1e-14)
    assert sol.success
    d,v,J=sol.y[:,-1]
    assert abs(J+I*v/2)<1e-14
    assert abs(I*v*v/4+K*d*d/2+L*d**4/4-K*(sign*amp)**2/2-L*(sign*amp)**4/4)<1e-13
    out('bench sign, gate s, remaining twist rad, impulse Nms',sign,T,d,J)
