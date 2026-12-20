"""Interacting quantum torus on the clamped shape. No spectroscopic input."""
from math import exp,pi
import numpy as np
from scipy.linalg import eigh
from scipy.stats import norm
from scipy.optimize import brentq
import csv
q=exp(-1)/2;p=781/840-pi/30;dp=-29/21;u=.35
def solve(n,B=1,C=.25):
    angle=np.arange(n)*2*pi/n
    a,b=[v.ravel() for v in np.meshgrid(angle,angle,indexing="ij")]
    m=np.fft.fftfreq(n)*n
    T=np.fft.ifft((m**2)[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0).real*u*u/2
    H=np.kron(T,np.eye(n))+np.kron(np.eye(n),T)
    V=np.log((47-2*np.cos(a))/45)
    H[np.diag_indices(n*n)]+=q*p*V+B*(1-np.cos(a-b))+C*(1+np.cos(2*b))
    E,U=eigh(H,driver='evd');d=E-E[0];z=U[:,0]
    avg=lambda x:z@(x*z)
    J=q*p*2*np.sin(a)/(47-2*np.cos(a));F=q*dp*V;Y=np.cos(b)
    cross=lambda x,y:(U.T@(z*x))*(U.T@(z*y))
    fy=cross(F,Y);js=cross(J,np.sin(b))
    m1=d@fy;m3=d**3@fy
    target=u**4*B/2*dp/p*avg(J*np.sin(b)*np.cos(a-b))
    signed=avg(J*np.sin(b))
    # Curvature of the energy as measured by an imposed shift on matter only
    second=q*p*(2*np.cos(a)/(47-2*np.cos(a))-(J/(q*p))**2)
    curv=avg(second)-2*sum((U[:,1:].T@(z*J))**2/d[1:])
    return np.array([E[0],d[1],avg(J),signed,m1,m3,target,curv,d@js,js[1],avg(F)]),np.array([d,fy,js]).T
print('n B C E0 gap meanJ_below1e-11 signedJ m1 m3 direct curvature JsinFirstMoment JsinDoublet meanF')
def report(n,B,C):
    r,A=solve(n,B,C)
    print(n,B,C,*[('%.10g'%x if abs(x)>1e-13 else '0') if i!=2 else str(abs(x)<1e-11) for i,x in enumerate(r)])
    return r,A
def score(r):
    return abs(r[4])<1e-9 and np.isclose(r[5],r[6],rtol=1e-6,atol=1e-12)
for n in [17,25,33]:
    r,A=report(n,1,.25)
    print('pass',score(r),'relativeErrorBelow1e-8',abs(r[5]/r[6]-1)<1e-8)
assert score(r) and abs(r[5])>1e-8 and abs(r[2])<1e-11
print('gapCut m1 m3 residual JsinPartial')
for t in [.1,.3,.6,.9,1.2,1.6,2,3,5]:
    d,fy,js=A[A[:,0]<t].T
    print(t,*('%.8g'%x if abs(x)>1e-13 else '0' for x in (d@fy,d**3@fy,d**3@fy-r[6],sum(js))))
with open('lines.csv','w',newline='') as handle:
    w=csv.writer(handle,lineterminator='\n')
    w.writerow(['energy_gap','F_cos_b','J_sin_b'])
    for g in A[1:]:
        if max(abs(g[1:]))>1e-11:w.writerow(['%.10g'%x if abs(x)>1e-13 else '0' for x in g])
null,_=report(33,0,.25);assert max(abs(null[[3,4,5,6]]))<1e-11
free,_=report(33,1,0);assert score(free)
print('quantum gap as meV and inherited thermal abundance if promoted to one stable real field')
print('%.10g %.10g'%(r[1]*6.377,r[1]*.006377*7.52/10536.7))
power=lambda g:norm.cdf(g-norm.ppf(.975))+norm.cdf(-g-norm.ppf(.975))
z=brentq(lambda g:power(g)-.8,0,8)
print('m3 error80, old trace pi, relative, power pi/rel, required sigma pi/rel')
c=-.1*.0003626666396;rel=c+.1*.0001708869731
print(*('%.9g'%x for x in (abs(r[6])/z,c,rel,power(abs(c)/1e-5),power(abs(rel)/1e-5),abs(c)/z,abs(rel)/z)))
