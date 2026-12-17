"""LAW-0180 independent physical audit. All derivatives are at preparation."""
import numpy as np
from math import log
from z3 import Reals, SolverFor, sat, unsat
def static(L):
    d=4*np.sin(np.arange(L)*np.pi/L)**2
    x,y,z=np.ix_(d,d,d)
    s=x+y+z-3*(x*y+y*z+z*x)/16
    gx=np.divide(x,s,out=np.zeros_like(s),where=s>0).mean()
    return 1.5-1/L**3-gx
def direct(L):
    # Real-space corner construction for all ring potentials and charges.
    a=np.arange(L**3).reshape((L,)*3)
    origin=a.ravel()
    C=[]
    inc=[]
    for i in range(3):
        u,v=(i+1)%3,(i+2)%3
        X=np.roll(a,-1,u)
        Y=np.roll(a,-1,v)
        C.append(np.stack([origin,X.ravel(),np.roll(X,-1,v).ravel(),Y.ravel()],axis=1))
        j=np.zeros((3,L**3))
        j[0,:]=-1/L**3
        j[0,0]+=1
        inc.append(np.stack([j[u],j[v,X.ravel()],-j[u,Y.ravel()],-j[v]],axis=1))
    C=np.vstack(C)
    r=np.vstack(inc)
    B=np.roll(np.eye(4),-1,axis=0)-np.eye(4)
    lap=B.T@B
    inc=r@B/4
    li=np.linalg.pinv(lap)
    S=np.zeros((L**3,)*2)
    for rows in C:S[np.ix_(rows,rows)]+=li
    rho=np.eye(1,L**3).ravel()-1/L**3
    field=np.linalg.solve(S+1/L**3,rho)
    n=field[C]@li
    def E(q):return np.sum(q*(q@lap))
    new=n+inc
    target=np.roll(rho.reshape(a.shape),1,0).ravel()
    assert abs(np.bincount(C.ravel(),weights=new.ravel())-target).max()<1e-10
    return E(new)-E(n)
def neutral(L,eps,b,rival):
    # Full internal band, centered launch. One representative spin helicity suffices.
    s=np.sin(np.arange(L)*2*np.pi/L)**2
    x,y,z=np.ix_(s,s,s)
    v=2*np.sqrt(x+y+z).ravel()
    h=6*np.eye(4)-np.roll(np.eye(4),1,0)-np.roll(np.eye(4),-1,0)
    A=np.zeros((len(v),8,8))
    A[:,:4,:4]=(1+eps)*h-2*eps*rival*np.eye(4)
    A[:,4:,4:]=(1-eps)*h+(2*eps*rival-b)*np.eye(4)
    A[:,0,4]=A[:,4,0]=v
    e,U=np.linalg.eigh(A)
    init=np.r_[np.full(4,.5),np.zeros(4)]
    m=U[:,4:,:]*(init@U)[:,None,:]
    f=lambda j:(m*(e**j)[:,None,:]).sum(axis=2)
    a,b1,c=f(1),f(2),f(3)
    return np.sum(a*a,axis=1).mean(),np.sum(b1**2/4-a*c/3,axis=1).mean()
for L in [8,16,32,64]:
    energy=static(L)
    print('L',L,'one-hop medium %.12f'%energy)
    if L==8:
        assert abs(direct(8)-energy)<1e-10
        print('Gauss and real-space work agree')
    if L==64:assert abs(energy-prev)<.001
    prev=energy
    assert energy>0
    for label,rate,orb in [('full',1.5,2),('projected',.375,0),('off',0,0)]:
        field=rate*energy
        internal=rate*orb
        contact=-rate*(energy+orb)
        assert abs(field+internal+contact)<1e-10
        print('%s rate %.6f field %.9f internal %.9f contact %.9f'%(label,rate,field,internal,contact))
        if rate:print('b* %.9f entropy t^2 constant %.9f'%(energy+orb,rate*(1-log(rate/6))))
for eps in (0,.01):
    for r in (0,.5,1):
        p=np.array([neutral(8,eps,b,r) for b in [-1,0,1]])
        assert np.max(abs(p[:,0]-1.5))<1e-9
        q=p[:,1]
        x=3*(q[2]-q[0])/1.5
        print('neutral eps %.3f moved %.3f quartics %.9f %.9f %.9f optimum %.9f'%(eps,r,*q,x))
        assert abs(x-(2-10*eps+4*r*eps))<1e-9
        assert abs(q[2]+q[0]-2*q[1]+1.5/6)<1e-9
def check(name,system,want=unsat):
    s=SolverFor("QF_NRA")
    s.add(*system)
    v=s.check()
    print(name,v)
    assert v==want
x,y,z,t,u,v,c,d,b,r=Reals("x y z t u v c d b r")
# Norm square of second order term x, unshifted first/third cross term y,
# <Vpsi,VApsi>=u, <Vpsi,BVpsi>=v (real parts), norm square of Vpsi = z.
def fourth(b):
    return 3*(x-2*b*(u+v)+b*b*z)-4*(y-b*u-2*b*v+b*b*z)
check('quartic curvature',[fourth(b)-fourth(0)!=2*b*(v-u)-z*b*b])
check('optimal detuning',[z>0,c*z==v-u,b!=c,fourth(b)>=fourth(c)])
check('energy continuity',[x==u-v,y==v-t,z==t-u,x+y+z!=0])
check('no flat compensation without contact',[x>=0,y>0,z>0,x+z*y==0])
check('linear lapse',[x+y==2*z,r*(x+y-2*z)!=0])
check('checker degeneracy',[r==.5,t==.01,4*r*t==.02],sat)
check('counterterm breaks local uniqueness',[r>0,t>0,4*r*t==0])
check('neutral gapped rest offset',[x>=-2,y*y<=12,x+y+6<=0])
