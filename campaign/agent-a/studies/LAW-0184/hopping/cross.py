"""Independent finite-difference Ward and kinetic checks against scalar loop kernels."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from math import pi, sin, cos, exp, log, acosh, sqrt
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
I=np.eye(4)
g=np.array([np.kron(X,u) for u in [X,Y,Z]]+[np.kron(Z,np.eye(2))])
m=.1
def D(p):return (m+w@(1-np.cos(p)))*I+1j*np.einsum('i,ijk->jk',w*np.sin(p),g)
def V(p):return w[:,None,None]*(np.sin(p)[:,None,None]*I+1j*np.cos(p)[:,None,None]*g)
def self_energy(p,q,long):
    u=2*np.sin(q/2)
    t=u@u
    G=np.outer(u,u)/t**2 if long else I/t
    tad=.5*np.sum(G.diagonal()[:,None,None]*w[:,None,None]*(np.cos(p)[:,None,None]*I-1j*np.sin(p)[:,None,None]*g),0)
    S=np.linalg.inv(D(p+q))
    R=V(p+q/2)
    assert np.max(abs(np.einsum('i,ijk->jk',u,R)-(D(p+q)-D(p))))<1e-12
    return tad-np.einsum('ij,iab,bc,jcd->ad',G,R,S,R)
rng=np.random.default_rng(18401)
for h in [.01,.8,1.,1.2]:
    w=np.array([1,1,1,h])
    for _ in range(20):
        q=rng.uniform(-pi,pi,4)
        S=np.linalg.inv(D(q))
        M=m+w@(1-np.cos(q))
        d=M**2+sum((w*np.sin(q))**2)
        f=M+w*np.cos(q)
        for j in [1,3]:
            t=S@V(q)[j]@S@V(q)[0]
            fromtrace=-.5*np.trace(t@t)
            scalar=w[j]**2*(2-4*(np.sin(q[0])*np.sin(q[j])*(2*f[0]*f[j]/d-1))**2)/d**2
            assert abs(fromtrace-scalar)<1e-10
        def integrand(j,long):
            y=np.cos(q[j]);v=w[j];W=w@w;P=4*sum(np.sin(q/2)**2)
            if long:return m*m*(y-2*v*f[j]*(1-y*y)/d)/(d*P*P)
            return (2*v*f[j]*(1-y*y)*(v*(f[j]+v)-W)/d-(2*v*f[j]*y+v*v*(y-1)-W*y))/(d*P)
        for long in [False,True]:
            def slope(j):
                p=1e-5*I[j]
                def get(p):return (self_energy(p,q,long)+self_energy(p,-q,long))/2
                return np.trace(g[j]@(get(p)-get(-p)))/(8j*1e-5*w[j])
            assert abs(slope(3)-slope(0)-integrand(3,long)+integrand(0,long))<1e-8
print('Ward, determinant Hessian, Feynman and longitudinal exchange checks passed')
def pole(k,h,m):
    R=1+m+h*(1-cos(k))
    return acosh((1+R*R+(h*sin(k))**2)/(2*R))
print('h m rest pole, normal speed from small-k curvature, E(pi/4), E(pi/2)')
for h in [0,.01,.05,.2,.8,1,1.2]:
    for mass in [m,0]:
        R=1+mass
        v2=h*h if mass==0 else log(R)*(h*h+h*(R-1/R)/2)/(R*np.sinh(log(R)))
        assert abs(v2-(pole(.0003,h,mass)**2-log(R)**2)/.0003**2)<3e-7
        print(h,mass,*(f'{x:.8f}' for x in [log(R),sqrt(v2),pole(pi/4,h,mass),pole(pi/2,h,mass)]))
def flow(l,y):
    r,c,G=y
    dc=c*(r-1/r)/(3*pi*G)
    dr=(1-r)*(2*r*(r*r+3*r+4)+(1+r)**3)/(3*pi*G*(1+r)**2)
    return [dr,dc,(r+1/r)/(3*pi)]
def bulk(l,y):
    r,c,G=y
    return [(1-r)*(2*(4*r*r+3*r+1)+(1+r)**3)/(3*pi*G*(1+r)**2),
            c*(r-1/r)/(3*pi*G),(r+1/r)/(3*pi)]
def fmt(*a):return ' '.join('%.9g'%x for x in a)
print('h G0 initial dv/dl,dc/dl,r at one decade,r at half alpha, log to 1%, G at 1%')
for h in [.8,1.2]:
    J=lambda x:1/(1+(h*h-1)*cos(x)**2)
    avg=lambda f:2/pi*quad(lambda x:sin(x)**2*f(x),0,pi)[0]
    H=avg(lambda x:sin(x)**2*J(x)**2)
    assert abs(avg(J)-2/(1+h))<1e-11 and abs(H-(2+h)/(1+h)**2)<1e-11
    for G in [54.93,137.036]:
        r=solve_ivp(flow,[0,6000],[h,1,G],rtol=1e-12,atol=1e-13,dense_output=True,
            events=[lambda t,y:y[2]-2*G,lambda t,y:abs(y[0]-1)-.01])
        b=solve_ivp(bulk,[0,6000],[1/h,1,G],rtol=1e-12,atol=1e-13,dense_output=True)
        t=np.linspace(0,5000,300)
        assert np.max(abs(r.sol(t)[:2]*b.sol(t)[:2]-1))<1e-9
        assert np.max(abs(r.sol(t)[2]/b.sol(t)[2]-1))<1e-9
        a,c,_=flow(0,[h,1,G])
        print(fmt(h,G,a+h*c,c,r.sol(log(10))[0],r.y_events[0][0,0],r.t_events[1][0],r.y_events[1][0,2]))
print('Free C* benchmark h=.8,1,1.2 momenta (pi/4,0),(pi/4,pi/2),(3pi/4,0)')
for h in [.8,1,1.2]:
    for k,u in [(pi/4,0),(pi/4,pi/2),(3*pi/4,0)]:
        R=1+m+h*(1-cos(k))+1-cos(u)
        E=acosh((1+R*R+(h*sin(k))**2+sin(u)**2)/(2*R))
        F=acosh(1+(1-cos(k))+(1-cos(u)))
        print(fmt(h,k,u,E,F,sqrt(E*E-log(1+m)**2)/F))
