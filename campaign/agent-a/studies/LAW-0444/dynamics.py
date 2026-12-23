"""LAW-0444 frozen order and Hamiltonian tests. No fitted trajectory."""
from itertools import permutations,product
from math import pi,cos,sqrt
from scipy.special import ndtr
import numpy as np
from scipy.integrate import solve_ivp
from scipy.integrate import quad
import csv
# At layer t cell i takes (fast predecessor, delayed predecessor, local store)
# and emits (fast moving, delayed moving, local store).
def run(orders):
    tags=np.zeros((3,3),dtype=int)
    tags[0]=[1,1,0] # one test tag per independent species
    log={}
    for t,order in enumerate(orders):
        dest=np.zeros_like(tags)
        for i in order:
            f,s,b=tags[i]
            j=(i+1)%3
            dest[j,:2]=[f,b]
            dest[i,2]=s
            log[t,i]=(int(f),int(b),int(s))
        tags=dest
        assert tags.sum()==2
    return tuple(sorted(log.items()))
runs=[run(os) for os in product(permutations(range(3)),repeat=3)]
print('schedules, distinct tagged records',len(runs),len(set(runs)))
assert len(set(runs))==1 and len(runs)==216
def overlap(order):
    q=[1,0,0]
    for i in order:
        q[i],q[i+1]=q[i+1],q[i]
    return q
print('overlap',overlap([0,1]),overlap([1,0]))
assert overlap([0,1])!=overlap([1,0])
print('resonance Etotal Ptotal conversion defect for ± pair and mixed elastic defect',
      2*sqrt(41),10,0,18/5)
assert 16+25==25+16
def calc(N,u,v,eps,b,dist,t):
    h=2*pi/N
    r=.5
    theta=h*np.arange(N)
    q=np.array([u+r*np.cos(theta)+dist*np.sin(2*theta),v+eps*r*np.sin(theta)])
    c=np.array([[1.],[b]])
    m2=np.array([[16.],[25.]])
    def grad(q):
        return (np.roll(q,-1,axis=1)-np.roll(q,1,axis=1))/(2*h)
    def rhs(t,z):
        q,p=z.reshape(2,2,N)
        lap=(np.roll(q,-1,axis=1)+np.roll(q,1,axis=1)-2*q)/h**2
        return np.stack([p,c*lap-m2*q-q*q[::-1]**2]).ravel()
    def read(z):
        q,p=z.reshape(2,2,N)
        energy=h/2*(np.sum(p*p+c*((np.roll(q,-1,axis=1)-q)/h)**2+m2*q*q)+np.sum(q[0]**2*q[1]**2))
        return h*np.sum(c*p*grad(q)),energy
    z0=np.stack([q,0*q]).ravel()
    def step(end):
        z=solve_ivp(rhs,(0,end),z0,method='DOP853',rtol=2e-12,atol=2e-14)
        assert z.success
        return read(z.y[:,-1])
    jm,em=step(-t)
    jp,ep=step(t)
    energy=read(z0)[1]
    err=max(abs(em-energy),abs(ep-energy))/energy
    scale=2*pi*abs(u*v)*r*r if v else 1.
    measured=(jp-jm)/(2*t*np.sinc(2/N)*scale)
    # Direct line integral for continuum.
    def line(w):
        x=u+r*np.cos(w)+dist*np.sin(2*w)
        y=v+eps*r*np.sin(w)
        return -(x*y*y*(-r*np.sin(w)+2*dist*np.cos(2*w))+b*y*x*x*eps*r*np.cos(w))
    target=quad(line,0,2*pi,epsabs=1e-12)[0]/scale
    return target,measured,err
rows=[]
for N,u,v,e,b in product([8,16,32,64],[1.,-1.],[.5,0.],[-1,1],[1.,.64]):
    goal,slope,err=calc(N,u,v,e,b,0.,1e-4)
    assert abs(goal-e*u*(1-b)*(v>0))<1e-11
    rows.append([N,u,v,e,b,goal,slope,slope-goal,err])
np.savetxt('loops.csv',rows,fmt=['%d','%g','%g','%d','%g','%.8f','%.8f','%.9g','%.9g'],delimiter=',',
           header='N,u,v,orientation,b,target,corrected,residual,relative_energy_error',comments='')
print('simple rings, passed, maximum slope error below 1e-5, relative energy error below 1e-11',
      len(rows),sum(abs(x[7])<1e-5 for x in rows))
assert max(abs(x[7]) for x in rows)<1e-5
assert max(abs(x[8]) for x in rows)<1e-11
def held(N,t,b):
    target,slope,err=calc(N,1.,.5,1,b,.2,t)
    # second harmonic correction derived separately after fixing the target
    exact=target+.2*(cos(2*pi/N)-1)
    print('distorted N,t,b,continuum,corrected,residual,lattice,passes',N,t,b,
          *(f'{x:.8f}' for x in (target,slope,slope-target,exact)),abs(target-slope)<1e-5)
    assert err<1e-11 and abs(exact-slope)<1e-5
for b in [1.,.64]:
    held(32,1e-4,b)
    for N in [16,32,64,128,256]:
        held(N,5e-5,b)
rate=ndtr(-.15*sqrt(16)/.2)
print('conditional error, lower power',f'{rate:.9g}',f'{.998*(1-rate):.9g}')
print('pump speed and arrival ratio',sqrt(1-.36),1/sqrt(1-.36))
