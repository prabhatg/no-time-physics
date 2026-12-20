"""Exploratory. A shared zero-temperature qubit bounds the same timelike vertex."""
from predict import calibration,fmt,I,bounds,odds
import numpy as np
from math import log,sqrt,exp
u,v=4/5,16/17
def g(x):return np.sqrt(x*(1-x))/2
def ratio(x):return (2*x-1)**3/(32*(x*(1-x))**1.5)
def chord(f,x):return (f(u)*(v-x)+f(v)*(x-u))/(v-u)
def f(x):return x/(2*x-1)
z=np.linspace(u,v,201)
assert np.min(g(z)-chord(g,z)-ratio(u)*(chord(f,z)-f(z)))>-1e-11
assert np.max(g(z)-chord(g,z)-ratio(v)*(chord(f,z)-f(z)))<1e-11
print('minimum maximum ratio',fmt(ratio(u),ratio(v)))
def sec(x):return (85/144)*(2*u-1)*(2*v-1)*(2*x-1)/(2*(g(x)+chord(g,x)))
assert abs(sec(u)-15/64)<1e-12 and min(np.diff(sec(z)))>0
assert np.max(abs((g(z)-chord(g,z))-sec(z)*(chord(f,z)-f(z))))<1e-12
print('sharp scalar secant limits',fmt(sec(u),sec(v)))
# Account for .0000000001 rounding on ideal matrices in the comparison tolerances.
for name,B,F,t in calibration():
    L,U=bounds(B,F,0);W=U-L
    K=(g(u)*(v*B-F)+g(v)*(F-u*B))/(v-u)
    h=np.arange(1,7)*(-1.)**np.arange(6)
    V=np.linalg.cholesky(B)@np.hstack([I,I-2*np.outer(h,h)/(h@h)])/sqrt(2)
    m=np.array([4,5,6,7,8,5,8,7,6,5,4,7]) if name!='single' else np.full(12,6.)
    y=m*m/(m*m+4)
    A=(V*g(y))@V.T
    Y=(V*f(y))@V.T
    for D in [A-K-ratio(u)*(U-Y),ratio(v)*(U-Y)-(A-K)]:
        assert np.linalg.eigvalsh(D)[0]>-1e-9
    C=exp(-4*A[0,0])
    print(name,'visibility, gap G, gap C and actual branch',fmt(C,A[0,0]-K[0,0],U[0,0]-Y[0,0],t*Y[0,2]**2/(Y[0,1]**2+t*Y[0,2]**2)))
    strain=2*(V*(y*(1-y)))@V.T
    Q=8*A@np.linalg.solve(B,A)
    assert np.linalg.eigvalsh(strain-Q)[0]>-1e-9
    print('strain00, scalar visibility lower, matrix lower',fmt(strain[0,0],8*A[0,0]**2/B[0,0],Q[0,0]))
    for tol in [0,.0001,.0005,.001,.002,.005]:
        # From a lower confidence limit on the measured visibility.
        delta=min(W[0,0],max(0,(-log(C-tol)/4-K[0,0]+1e-10)/sec(u)))
        r=U[0,1];s=U[0,2]
        a=r*r-delta*W[1,1];b=r*s-delta*W[1,2];c=s*s-delta*W[2,2]
        roots=(b+np.array([-1,1])*sqrt(max(0,b*b-a*c)))/a
        vals=t*roots**2/(1+t*roots**2)
        old,_=odds(L,U,t)
        low=max(old[0],vals[0]);high=min(old[1],vals[1])
        x=F[0,0]/B[0,0]
        d2=min(W[0,0],max(0,B[0,0]*f(x)+(B[0,0]*g(x)+log(C+tol)/4)/ratio(u)-L[0,0]+1e-10))
        r2=L[0,1];s2=L[0,2]
        a2=r2*r2-d2*W[1,1];b2=r2*s2-d2*W[1,2];c2=s2*s2-d2*W[2,2]
        rJ=(b2+np.array([-1,1])*sqrt(max(0,b2*b2-a2*c2)))/a2
        vJ=t*rJ**2/(1+t*rJ**2)
        assert a2>0 and min(rJ)>0
        low=max(low,vJ[0]);high=min(high,vJ[1])
        actual=t*Y[0,2]**2/(Y[0,1]**2+t*Y[0,2]**2)
        assert min(roots)>0 and a>0 and low-1e-9<=actual<=high+1e-9
        print(tol,fmt(delta,d2,low,high,high-low))
for tol in [.0001,.0005,.001]:
    print('Hoeffding 95%, independent +/-1 outcomes',tol,int(np.ceil(2*log(40)/tol**2)))
