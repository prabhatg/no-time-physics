"""Exact polynomial gates, Fourier signs and free benchmark independent of the transfer code."""
import numpy as np
from scipy.special import iv
from z3 import Reals,RealVal,Solver,sat,unsat
def gate(name,*args,want=unsat):
    t=Solver()
    t.set(timeout=5000)
    t.add(*args)
    y=t.check()
    print(name,y)
    assert y==want
a,b,c,d,x,y,p,q,t=Reals('a b c d x y p q t')
Q=RealVal
gate('density',a>=-1,a<=1,b>=-1,b<=1,c>=-1,c<=1,x>Q('1/9'),x-Q('3/100')*(a-Q('11/20')*b-Q('9/20')*c)<=0)
gate('curvature',20*25!=11*16+9*36)
gate('fifth',x<=Q('1/100'),y>0,(x-Q('3/200'))*y>=0)
gate('bare-gauge',x<0,x*x<0)
gate('rank-one-tensor',x>0,y>0,x*a*a+y*b*b<0)
gate('pressure',x>=0,y>=0,x+y==1,a!=b,x*y>0,x*a*a+y*b*b<=(x*a+y*b)**2)
gate('meter norm',x>=0,x<=1,y>=0,y<=1,p>=0,q>=0,p*p+q*q==1,x*p*p+y*q*q>1)
gate('unitary dilation',x*x+y*y<=Q('3/4'),p>=0,p*p==1-x*x-y*y,p<Q('1/2'))
gate('filter work',x>=0,256*x*x>(1+x*x)**4*27)
gate('loss-accounting',a>=0,b>=0,p>=0,p<=1,x>=0,x*x==a*b,c>=0,c<=1,p*x*c>p*(a+b)/2)
gate('temporal overlap',x>=0,x<=1,y>=0,y<=1,a>=0,a<=1,a*x*y>a)
gate('stationary',x*x+y*y==1,t!=0,t*(x*x+y*y)!=t)
gate('alias',x>0,x<1,t>0,t!=1,p>0,p==t*x,x==p,want=unsat)
gate('split',x>0,x<y,y<1,(1+x)*(1-y)==(1+y)*(1-x))
gate('independent gaps',x>0,x<y,y<1,p*(1-x)==1+x,q*(1-y)==1+y,p!=q,want=sat)
theta=2*np.pi*np.arange(2048)/2048
G=np.exp(2*np.cos(theta))
M=G-.03*(np.cos(5*theta)-.55*np.cos(4*theta)-.45*np.cos(6*theta))
R=G-4*iv(5,2)*np.cos(5*theta)
for j,W in enumerate((G,M,R)):
    z=np.fft.fft(W)/len(theta)
    assert max(abs(z.imag))<1.e-12 and min(W)>0
    assert np.max(abs(z[:4]-iv(np.arange(4),2)))<1.e-12
    if j==2:assert max(abs(z[:32]**2-iv(np.arange(32),2)**2))<1.e-12
    print('kernel sampleMin c4 c5 c5c4',j,*('%.11g'%i for i in [min(W),z[4].real,z[5].real,(z[5]*z[4]).real]))
# Filled two complex oscillator branches with total charge zero.
E=2*np.arcsinh(np.sqrt(np.array([.01,1.01])))
print('free neutral gap %.10g'%(2*E[0]))
for T in (4,8,12,16):
    c=np.arange(80)[:,None]
    # n_0,n_pi each split into particles and antiparticles. Equal total positives
    # and negatives imply independent choices of how to place that many particles.
    n=np.arange(80)
    levels=E[0]*(n-c)+E[1]*c
    levels=np.where(c<=n,levels,0)
    weights=(c<=n)*np.exp(-T*levels)
    f,g,h=[np.sum(weights*levels**s,axis=0) for s in [0,1,2]]
    Z=f@f; mu=2*(g@f)/Z; var=2*(h@f+g@g)/Z-mu**2
    print('free E S Cv',T,*('%.10g'%a for a in [mu,np.log(Z)+T*mu,T*T*var]))
