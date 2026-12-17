"""Grid choice and certified T-band separation. In the 439 GeV band the lock correction is absent."""
import numpy as np
import csv
from scipy.interpolate import CubicHermiteSpline
from flint import arb as A,ctx
from z3 import Solver, Reals
ctx.prec=128
T=np.arange(180,2071)
def read(path):
    x,y,d=np.loadtxt(path+'.csv',delimiter=',',skiprows=1).T[:3]
    return CubicHermiteSpline(x,y,d)(np.log(T/170))
names='sub0 subw sub2 free0 freew free2 free3 lock80 lock90 lock100 lock110'.split()
a=read('curve')
M=np.array([read(name) for name in names])
i=np.argmax(np.min(abs(a-M),axis=0))
print('temperature, central value, minimum gap',T[i],a[i],np.min(abs(a-M),axis=0)[i])
assert T[i]==439
for name in ['curve']+names:
    with open(name+'.csv') as f:
        t=[list(map(A,r[:3])) for r in list(csv.reader(f))[1:]]
    u=1
    v=0
    for k in range(64):
        x=((437+A(2*k+1,1)/32)/170).log()
        assert 30<x*32<31
        _,f,g=t[30]
        _,h,j=t[31]
        y=32*x-30
        p=f+y*(g/32+y*(3*(h-f)-(2*g+j)/32+y*(2*(f-h)+(g+j)/32)))
        if name=='curve':assert p<A('.032')
        else:assert p>A('.075')
        u=min(u,p.lower());v=max(v,p.upper())
    print(name,float(u),float(v))
D,R,H,E,Y=Reals('D R H E Y')
def check(tag,p,status='unsat'):
    s=Solver();s.add(*p)
    print(tag,s.check());assert str(s.check())==status
    if status=='sat':print(s.model())
check('separation',[D<=.032,R>=.075,Y-D<=.021,R-Y<=.021])
check('overlap allowed by envelopes',[D==.032,R==.075,Y-D<=.022,R-Y<=.022],'sat')
check('subconformal',[E>44,H>0,R*(3*E+H)==E,3*R>=1])
check('free speed',[E>44,H>=-.951,R*(3*E+H)==E,R>=.33576])
check('lock80 speed',[E>44,H>=-.934,R*(3*E+H)==E,R>=.33572])
t,w,dw,e=np.loadtxt('sm.csv',delimiter=',',skiprows=1).T[:4]
j=np.argmin(abs(t-439))
err=3*dw[j]*e[j]*np.pi**2/30
print('nearest T, w-only error, improvement ratio',t[j],err,err/.021)
