"""Dimensionless one-coordinate exchange. Exploratory extensions identified in report."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root, brentq
from scipy.special import ndtr
from math import sin,cos,sqrt,pi,log,exp,asinh
from itertools import product
def show(label,*v):print(label,*(f'{x:.11g}' for x in v))
def lap(n,weights):
    eye=np.eye(n)
    return sum(w*(2*eye-np.roll(eye,s,0)-np.roll(eye,-s,0)) for s,w in enumerate(weights,1))
r=sqrt(2)
spec={}
for n,weights in [(6,[1]),(8,[(r+1)/2,(2-r)/4])]:
    L=lap(n,weights)
    ev=np.linalg.eigvalsh(L)
    assert abs(ev[0])<1e-12
    gap=ev[[1,3,5]]**.5
    target=np.sqrt([1,3,4 if n==6 else 3+r])
    assert max(abs(gap-target))<1e-9
    spec[n]=gap
    show('gaps',n,*gap)
    if n==8:continue
    for N in [1,1.25,.8]:
        for j,m in enumerate(gap,1):
            # Zero transverse momentum, ratio of successive amplitudes exp(-kappa)
            length=1/brentq(lambda x: 2-2*np.cosh(x)+(m/N)**2,0,5)
            approx=N/m
            assert abs(1/length-2*asinh(m/(2*N)))<1e-9
            show('N,j,clock,continuum length,lattice length,relative miss',N,j,N*m,approx,length,length/approx-1)
            assert abs(length/approx-1)>.01
            for axes in [1,3]:
                p=pi/4/sqrt(axes)
                mat=N**4*(L/N**2+2*axes*(1-cos(p))*np.eye(6))
                om=sqrt(np.linalg.eigvalsh(mat)[2*j-1])
                analytic=N*sqrt(m*m+N*N*4*axes*sin(p/2)**2)
                assert abs(om-analytic)<1e-9
                show('axes,frequency',axes,om)
# Homogeneous mean u and normalized first harmonic y
def dyn(s,z):
    u,y,p,k=z
    return exp(4*u)*p,exp(4*u)*k,-2*exp(4*u)*(p*p+k*k)+exp(-2*u)*y*y,-exp(-2*u)*y
s=np.linspace(0,20,401)
def solve(step):
    out=solve_ivp(dyn,[0,20],[0,.1,0,0],t_eval=s,method='DOP853',rtol=1e-12,atol=1e-14,max_step=step)
    assert out.success
    u,y,p,k=out.y
    E=.5*(np.exp(4*u)*(p*p+k*k)+np.exp(-2*u)*y*y)
    assert np.max(abs(E/E[0]-1))<1e-8
    return np.array([s,u,y,p,k,E]).T
z=solve(.05)
assert np.max(abs(z-solve(.025)))<1e-10
np.savetxt('motion.csv',z,delimiter=',',header='s,u,y,p,k,H',comments='',fmt='%.11g')
show('end s,u,y,p,k,H',*z[-1])
# Full stationary three-site response, subtract self terms in the kernel
K=np.array([[0.,1,.5],[1,0,1/3],[.5,1/3,0]])
for a,b in product([0.,1.],[.2,-.2]):
    A=lambda x:x+a*x**3/3
    k=lambda x:1+a*x*x
    E=exp(A(b))
    pair=E*exp(-A(b))/k(b)**2*k(b)**2
    ratio=1+2*a*b/k(b)**2
    show('cubic,background,pair,target',a,b,pair,ratio)
    for eps in [.01,.005,.0025]:
        def energy(bits):
            m=eps*np.array(bits)
            def q(x):return m*np.exp(A(x))*k(x)
            eq=lambda x:x-b+K@q(x)
            sol=root(eq,[b]*3,tol=1e-12)
            x=sol.x
            assert np.max(abs(eq(x)))<1e-13
            return m@np.exp(A(x))+.5*q(x)@K@q(x)
        conn=sum((-1)**(3-sum(bits))*energy(bits) for bits in product([0,1],repeat=3))
        pred=(eps*E)**3*k(b)**4*(.5+1/3+1/6)
        show('epsilon,connected,ratio',eps,conn,conn/pred)
    assert abs(conn/pred-ratio)<.05
delta=spec[8][2]-spec[6][2]
tail=ndtr(-(.5*delta-.005)*sqrt(24)/.04)
show('separation,cut,conditional tail,unconditional power',delta,2+.5*delta,tail,.998*(1-tail))
assert tail<.01 and .998*(1-tail)>.99
# Newton calibration with one quantum of action per cell
lP=1.616255e-35
show('cell m, dimensionless first mass in Planck units',sqrt(4*pi)*lP,1/sqrt(4*pi))
