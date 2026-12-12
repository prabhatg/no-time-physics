import numpy as np,json
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
from evaluate import matter,echo
from contextlib import redirect_stdout
with open('flavor.log','w') as log, redirect_stdout(log):
    from flavor import l,y,stripe,travel,edges
def sensitivity(L,a):
    z=a-np.arange(-6,7)
    h=6*np.pi*L*z*z
    return 2/np.sqrt(3)*(.5-h@np.exp(-h)/np.exp(-h).sum())
alpha=sensitivity(l,y)
step=1.e-6
test=lambda v:np.log(stripe(l*np.exp(2*v/np.sqrt(3)),y)[0])
assert abs((test(step)-test(-step))/(2*step)-alpha)<1.e-7
print('electron coupling',alpha,'corners',[sensitivity(*e) for e in edges])
ti=.90*22/47.9+.06*13/27+.04*23/50.9
pt=.9*78/195.1+.1*45/102.9
A=6371;B=A+710
def weight(L):
    if np.isinf(L): return 1.
    x=A/L; z=B/L
    return 1.5*((x-1)*np.exp(x-z)+(x+1)*np.exp(-x-z))*(1+z)/x**3
def eta(L,f=.48):
    k=(alpha*5.485799090441e-4)**2*f*weight(L)
    return (ti-pt)*k/(1+.5*(ti+pt)*k)
for f in [.4,.48,.6]:
    limit=brentq(lambda L:eta(L,f)-1.3e-14,10,1000)
    x=A/limit;z=B/limit
    check=quad(lambda r:3*r*np.sinh(r*x)/x,0,1,epsabs=1.e-24)[0]*(1+z)*np.exp(-z)
    assert abs(check/weight(limit)-1)<1.e-10
    print('Earth Z/A',f,'eta',eta(np.inf,f),'limit km',limit)
d={}
for M in [0,.5,2,4]:
    vals=[]
    for g in [40,80]:
        path=('unlike' if M==0 else 'mass'+str(M)+'_')+str(g)+'.bin'
        a=np.fromfile(path).reshape(-1,21+8*g)
        src=CubicSpline(a[:,0],a[:,[6,15]])
        P=travel(src,1/80)
        fixed=travel(src,1/80,fixed=True)
        vals.append([a[:,4].max(),a[:,14].max(),echo(a,g),
           *[matter(a,*w)['phase'] for w in [(.65,0),(1.3,.8)]],np.max(abs(P-fixed)),P[0,1],max(abs(a[:,1]-a[0,1]))])
    print('mass',M,'results',np.round(vals[1],9),'refine',np.round(abs(np.subtract(*vals)),9))
    d[M]=vals
json.dump(d,open('screen.json','w'),indent=2)
