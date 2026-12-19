"""Positive timelike, zero spatial momentum. M denotes mass squared."""
import csv
from itertools import product
from math import pi,cos,exp,expm1,log,sqrt,ceil
import numpy as np
from scipy.integrate import quad
from scipy.special import kv
beta=1.3
def modes(s,M,L,f):
    N=ceil(L*sqrt(s)/(4*pi)+abs(f))+1
    return [(2*pi*(n+f)/L)**2 for n in range(-N,N+1) if 4*(M+(2*pi*(n+f)/L)**2)<s]
def direct(s,M,L,f):
    J=T=0.
    for k in modes(s,M,L,f):
        r=s/4-M-k
        ang=lambda a:sqrt(r)*cos(a)
        J+=quad(lambda a:(2*ang(a))**2,0,2*pi)[0]
        T+=quad(lambda a:(sqrt(2*k)*ang(a))**2,0,2*pi)[0]
    return np.array([J,T])/(16*pi*pi*L*sqrt(s))
def run(s,M,L,f):
    ks=modes(s,M,L,f)
    edges=[4*(M+k) for k in ks]
    def current(u):return sum(max(0,u-y) for y in edges)/(16*pi*L)
    D=current(s)
    area=quad(current,0,s,points=edges)[0]
    J,T=direct(s,M,L,f)
    test=((s-4*M)*D-2*area)/(8*sqrt(s))
    assert abs(test-T)<1e-9 and abs(D/sqrt(s)-J)<1e-10
    h=1e-5
    a=-4*(direct(s,M+h,L,f)[1]-direct(s,M-h,L,f)[1])/(2*h)
    b=J+(direct(s,M,L*(1+h),f)[0]-direct(s,M,L*(1-h),f)[0])/(2*h)
    fd=abs(a-b)/max(1,abs(a))
    assert fd<1e-6
    n=1/expm1(beta*sqrt(s)/2)
    up=J*n*n
    down=J*(1+n)**2
    boost=1+2*n
    assert abs(down-up-boost*J)<1e-12
    if J:
        assert abs(log(down/up)/sqrt(s)-beta)<1e-12
        assert abs((s*D-2*area-8*sqrt(s)*T)/(4*D)-M)<1e-10
    raw=quad(lambda u: current(u)*(1+2/expm1(beta*sqrt(u)/2)),0,s,points=edges)[0]
    bias=((s-4*M)*boost*D-2*raw)/(8*sqrt(s))-boost*T
    return [M,L,f,s,len(ks),J,T,test,abs(test-T),fd,up,down,bias,area]
rows=[run(4*m*m+r,m*m,L,f) for m,L,f,r in product([.5,1,2],[2,5,9],[0,.17,.5],[.9,7,27,90])]
with open('pairs.csv','w') as fh:
    w=csv.writer(fh,lineterminator='\n')
    w.writerow('M L f s modes current shear inferred abs_err fd_error up down thermal_bias area'.split())
    w.writerows(rows)
print('grid, silent, max abs/FD/untreated thermal error',len(rows),sum(r[4]==0 for r in rows),*[max(abs(r[i]) for r in rows) for i in (8,9,12)])
for s in [7,18,40,100]:
    q=[run(s,m,5,.17) for m in (1,4)]
    D,T,I=[sum(r[i] for r in q) for i in (5,6,13)]
    rec=(s*D-2*I/sqrt(s)-8*T)/(4*D)
    assert abs(rec-(q[0][5]+4*q[1][5])/D)<1e-10
    print('s, mixture M, hidden neutral excess, curvature excess',s,rec,q[1][6]/q[0][6],(1+.005*s)**2-1)
def vacuum(m,L,f):
    # Infinite proper-time finite-size difference. P = -d(LV)/dL.
    i=np.arange(1,151)
    z=i*m*L
    w=m*m*np.cos(2*pi*f*i)/(pi*L*i)**2
    V=-sum(w*kv(2,z))
    P=-sum(w*(3*kv(2,z)+z*kv(1,z)))
    return np.array([V,P])
def integral(m,L,f):
    c=cos(2*pi*f)
    def a(k,p):
        E=sqrt(k*k+m*m)
        y=exp(-L*E)
        den=1-2*c*y+y*y
        return k*k/(2*pi**2)*(-2*E*y*(c-y)/den if p else log(den)/L)
    return np.array([quad(a,0,50,args=(p,),epsabs=1e-14)[0] for p in (False,True)])
L=5
f=.17
def th(n,f):return 4*(1+(2*pi*(n+f)/L)**2)
open_lines=[run(s,1,L,f) for s in (7,11,31)]
b=log(open_lines[0][11]/open_lines[0][10])/sqrt(7)
for row in open_lines:
    assert abs(row[10]/row[11]-exp(-b*sqrt(row[3])))<1e-12
z=[b*b*th(n,f) for n in range(4)]
A=(z[2]-2*z[1]+z[0])/2
r=((z[1]-z[0])/A-1)/2
ell=4*pi/sqrt(A)
mu=sqrt(z[0]-A*r*r)/2
assert abs(z[3]-(3*z[2]-3*z[1]+z[0]))<1e-10
print('b, thresholds, L/b, m*b, f',b,z,ell,mu,r)
pred=vacuum(mu,ell,r)/b**4
ref=integral(1,L,f)
print('V P',*pred,'max error',max(abs(pred-ref)))
assert max(abs(pred-ref))<1e-9
for phases,ratio,mult,F in [([0,1/3,-1/3],3,3,0),([.25],2,1,.5)]:
    diffs=[]
    for s in np.linspace(4,110,101):
        diffs.extend(abs(sum(direct(s,1,L,p) for p in phases)-mult*direct(s,1,L*ratio,F)))
    diffs.extend(abs(sum(vacuum(1,L,p) for p in phases)-mult*integral(1,L*ratio,F)))
    assert max(diffs)<1e-10
    print('twin',phases,'max error',max(diffs),'loop real traces',sum(cos(2*pi*p) for p in phases),mult*cos(2*pi*F))
    for delta in [0,.01]:
        print('flux shift, J difference, V difference',delta,sum(direct(7,1,L,p+delta)[0] for p in phases)-mult*direct(7,1,L*ratio,F+delta)[0],sum(vacuum(1,L,p+delta)[0] for p in phases)-mult*vacuum(1,L*ratio,F+delta)[0])
    for l,g in [(L,phases[-1]),(L*ratio,F)]:
        dv=(vacuum(1,l,g+1e-6)[0]-vacuum(1,l,g-1e-6)[0])/2e-6
        print('dV/df',l,g,dv)
h=.01
for n in (0,-1,2):
    a,c,d,e=[th(n,f+j*h)*b*b for j in (-1,0,1,2)]
    C=(a+d-2*c)/2
    B=(d-a)/2
    radius=4*pi*h/sqrt(C)
    mass=sqrt(c-B*B/(4*C))/2
    assert abs(radius-ell)+abs(mass-mu)+abs(e-(c+2*B+4*C))<1e-9
    print('n, radius, mass, max per-reading abs error for 1% L',n,radius,mass,C*(1-1/1.01**2)/2)
