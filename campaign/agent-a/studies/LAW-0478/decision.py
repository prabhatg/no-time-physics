"""Conditional power, inverse feasibility, source exchanges and exact region checks."""
from statistics import NormalDist
from math import pi,sqrt
import numpy as np
import z3 as z
from model import w,gamma,rows,terms,alpha,g,mn
n=NormalDist()
sd=.8/sqrt(64)
bias=.03
cut=bias+2.576*sd
rad=bias+n.inv_cdf(1-.01/6)*sd
need=cut+bias+n.inv_cdf(.99)*sd
def power(y):
    mu=max(0,y-bias)
    return n.cdf((mu-cut)/sd)+n.cdf((-cut-mu)/sd)
p=np.array([-.03,.02,-.006])
neu=np.array([.87,.658,-.181])
a=p-neu
signal=-terms(.1,.1,1e-10,a)[2]
solar=(1.89e-6)**2/(4*pi)
print('cut, simultaneous radius, sufficient 99% near, null size bound, worst power, required alpha')
print(*['%.9g'%x for x in (cut,rad,need,2*n.cdf(-2.576),power(signal),need*1e-10/signal)])
print('solar ceiling, trace nHz at ceiling, derivative GeV^-1 benchmark and fixed')
print(*['%.9g'%x for x in (solar,signal*solar/1e-10,sqrt(4*pi*1e-10)*1e9/mn,g*1e9/mn)])
print('source ratios isovector and neutron')
print(*(a/a[0]),*(neu/neu[0]))
v=np.cross(gamma,neu);v/=np.linalg.norm(v)
print('source weights with magnetic and neutron null, axial residue',*v,v@a)
for nn,pp,j,k in rows:
    N=np.array([.87,nn,j]);P=np.array([-.03,pp,k])
    print('same weights, neutron leakage, isovector response %.7f %.7f'%(v@N,v@(P-N)))
    proj=lambda x:x-gamma*(gamma@x)/(gamma@gamma)
    print("magnetization projected angular sine %.8f"%(np.linalg.norm(np.cross(proj(P-N),proj(N)))/np.linalg.norm(proj(P-N))/np.linalg.norm(proj(N))))
# Independent standard Gaussians. Paired random numbers across all alternatives.
r=np.array([.1,.15,.2])
eps=np.random.default_rng(478).normal(size=(100000,3))*sd
def shape(lam):return r[0]/r*np.exp(-(r-r[0])/lam)
def assess(y):
    low=np.maximum(0,(y-rad)*r)
    up=(y+rad)*r
    clear=np.all(low>0,axis=1)
    l=np.zeros(len(y));h=np.ones(len(y))
    for i,j in [(0,1),(0,2),(1,2)]:
        with np.errstate(divide='ignore',invalid='ignore'):
            l=np.maximum(l,(low[:,j]/up[:,i].clip(0))**(1/(j-i)))
            h=np.minimum(h,(up[:,j].clip(0)/low[:,i])**(1/(j-i)))
    return clear.sum(),(clear&(l>h)).sum()
print('signal nHz, resolved and incompatible counts per 100000 trials for single then mixture')
for amp in (signal,1.,10.,50.,100.):
    print('%.8f'%amp,*assess(eps+amp*shape(.1)),*assess(eps+amp*(shape(.05)+shape(.20))/2))
def query(name,expected,*formula):
    s=z.SolverFor('QF_NRA');s.add(*formula)
    result=s.check()
    print(name,result)
    assert str(result)==expected
B,R,X,D,A,C,t,u=z.Reals('B R X D A C t u')
weights=[15268,-35925,20657]
def dot(vec):return sum(k*x for k,x in zip(weights,vec))
G=[-32434,-11777,3491]
query('common survives','unsat',dot([y*B+R for y in G])!=0)
for i,(nn,pp,j,k) in enumerate(rows):
    charges=[-9000,round(10000*(pp-nn)),round(10000*(k-j))]
    query('map %d nonpositive'%i,'unsat',X>0,dot([y*X for y in charges])<=0)
query('single-channel mimic','sat',X==1,dot([0,D,0])==dot([y*X for y in charges]))
query('positive distinct poles on single curve','unsat',A>0,C>0,t!=u,
      (A+C)*(A*t*t+C*u*u)==(A*t+C*u)**2)
# X in 1e-10 units. Relax requirement to median reaching the cut with favorable bias.
# Round response up, solar ceiling up, threshold down. Direct figure is illustrative.
query('illustrative direct only 99% target','sat',X>0,X<=350,10143*X>=551000)
query('solar and even favorable median crossing','unsat',X>0,10000*X<=29,10144*X>=257000)
query('all-f ceiling within factor 100 of 18 pHz','unsat',X>0,10**18*X<=45,100000*X>=18)
query('mixing excess','unsat',u>0,2*u<1,A*((1-u)**2+u**2)==u,A>2*u)
