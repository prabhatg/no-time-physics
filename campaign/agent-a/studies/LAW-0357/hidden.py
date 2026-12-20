"""Exact-budget adversary to the two-body transfer, leading weak-field soft limit."""
import numpy as np
from math import pi,sqrt
r=np.random.default_rng(357019)
z=np.array([0.,0.,1.]); x=np.array([1.,0.,0.]);y=np.array([0.,1.,0.])
tol=1e-9
def norm2(K):return K[0]**2-K[1:]@K[1:]
def light(K):
    return K[0]-K[3],complex(K[1],K[2]),K[0]+K[3]
def complexH(P):
    u=P[:,0]-P[:,3]
    assert np.min(u)>0.
    return ((P[:,1]+1j*P[:,2])**2/u).sum()
def tensor(P,n,s):
    # Full Cartesian sum, then transverse-traceless projection, then polarization.
    perp=np.eye(3)-np.outer(n,n)
    T=(P[:,1:].T/(P[:,0]-P[:,1:]@n))@P[:,1:]
    T=perp@T@perp
    T-=perp*T.trace()/2
    t=np.cross(n,s)
    return 2*(s@T@s+1j*(s@T@t))
def pair(K,delta):
    L,w,R=light(K)
    m2=(norm2(K)-abs(delta)**2)/4
    out=[]
    for s in [-1,1]:
        u=L/2; W=(w+s*delta)/2; v=(abs(W)**2+m2)/u
        out.append([(u+v)/2,W.real,W.imag,(v-u)/2])
    return np.array(out)
def disk(K):
    L,w,R=light(K)
    return w*w/L,norm2(K)/L
def verify(P,K,m2,goal):
    assert np.max(abs(P.sum(axis=0)-K))<tol and min(P[:,0])>0
    assert np.max(abs(P[:,0]**2-(P[:,1:]**2).sum(axis=1)-m2))<tol
    assert abs(complexH(P)-goal)<tol
def unit():
    d=r.normal(size=3);return d/np.linalg.norm(d)
massive=null=0
for _ in range(1000):
    E=r.uniform(1,10); K=np.r_[E,E*r.uniform(0,.9)*unit()]
    center,radius=disk(K)
    for phase in np.arange(7)*2*pi/7:
        t=np.exp(.5j*phase)
        a=sqrt(norm2(K))*t
        for f in [0.,.25,.5,.75,1.]:
            goal=center+f*radius*t*t
            verify(pair(K,sqrt(f)*a),K,(1-f)*norm2(K)/4,goal)
            massive+=1
            pos=(1+f)/2; neg=(1-f)/2
            pp=pos*pair(K,a)
            if neg:pp=np.vstack([pp,neg*pair(K,1j*a)])
            verify(pp,K,0.,goal)
            null+=1
print('disk witnesses equal-mass pairs, null systems',massive,null)
for _ in range(1000):
    P=np.array([E*np.r_[1.,r.uniform(0,.99)*unit()] for E in r.uniform(.1,4,6)])
    K=P.sum(axis=0);c,R=disk(K)
    assert abs(complexH(P)-c)<=R+tol
    assert abs(tensor(P,z,x)-complexH(P))<tol
print('six-body tests passed 1000')
def two(E,p):
    return np.array([np.r_[E,p],np.r_[E,-p]])
def event(M,charged,hidden):
    P=np.vstack([charged,hidden])
    assert max(abs(P.sum(axis=0)-np.r_[M,0.,0.,0.]))<tol
    assert max(abs(norm2(k)-16) for k in charged)<tol
    assert all(abs(norm2(k))<tol for k in hidden)
    assert abs(complexH(P)-tensor(P,z,x))<tol
    return P
charged=two(5.,3*x)
print('rest mass, hidden axis, Hplus at calibration, Hplus at target')
for d,axis in [(x,'x'),(y,'y')]:
    P=event(14,charged,two(2,2*d))
    cal=tensor(P,(x+y)/sqrt(2),(x-y)/sqrt(2))
    obs=tensor(P,z,x)
    assert abs(cal-(45/20.5+4))<tol
    assert abs(obs-(3.6+(4 if axis=='x' else -4)))<tol
    print(14,axis,'%.10g %.10g'%(cal.real,obs.real))
assert abs(complexH(event(10,charged,np.empty((0,4))))-3.6)<tol
print('saturated',10,'none','%.10g'%complexH(charged).real)
s=.05;track=s*x+sqrt(1-s*s)*z
E=4.99;p=sqrt(E**2-16)
old=two(5,3*track);new=two(E,p*track)
P=event(10,new,two(.01,.01*y))
def A(P):return ((P[:,1]+1j*P[:,2])/(P[:,0]-P[:,3]))@[1.,-1.]
def ratio(t):return E*p/(5*3)*(25-9*t)/(E*E-p*p*t)
grid=ratio(np.linspace(0,1,10001))
assert np.max(abs(np.diff(grid)))<1e-5 and min(grid)==ratio(1) and max(grid)==ratio(0)
assert max(abs(grid-1))<.01 and max(abs(E/5-1),abs(p/3-1))<.01
assert abs(A(new)/A(old)-ratio(1-s*s))<tol
assert complexH(old).real>0>complexH(P).real
assert complexH(event(10,two(E,p*x),two(.01,.01*y))).real>0
print('energy, momentum and EM endpoint ratios')
print('%.10g %.10g %.10g %.10g'%(E/5,p/3,ratio(1),ratio(0)))
print('EM old new, Hplus old charged new total new')
print(*('%.10g'%q.real for q in [A(old),A(new),complexH(old),complexH(new),complexH(P)]))
print('sine threshold for this deficit', '%.10g'%sqrt(.02*16/((2*E-.02)*p*p)))
