import sys
sys.path.insert(0,'.')
from thermal import *
from scipy.interpolate import CubicHermiteSpline
R=Response(model,mfit)
x,f,d,alt,da=np.loadtxt('curve.csv',delimiter=',',skiprows=1).T
xq=np.linspace(0,xmax,40001)
def make(f1,d1):
    h=History()
    h.f=CubicHermiteSpline(x,f1,d1)
    h.p=h.f.antiderivative()
    h.n=h.f(x[0]).size
    return h
cases=[]
def run(name,f1,d1,probe=True):
    z=np.array([.999,1.,1.001]) if probe else np.array([1.])
    h=make(f[:,None]+np.outer(f1-f,z),d[:,None]+np.outer(d1-d,z))
    core=make(f1,d1)
    sel=(xdata>0)&(xdata<xmax)
    X=xdata[sel]
    E,A,D=core.at(X)
    out(name,'w rho s',max(abs(A/E-1+3*w[sel])/(3*dw[sel])),max(abs(E*30/np.pi**2-gr[sel])/dgr[sel]),max(abs((4*E-A)*7.5/np.pi**2-gs[sel])/dgs[sel]))
    y=core.f(xq)
    dx=core.f(xq,1)
    g=4*y+dx
    central=make(f,d)
    g0=4*central.f(xq)+central.f(xq,1)
    out(name,'f10 min_G max_dx cs2_min max',y[-1],min(g),max(dx),min(1/(3*core.at(xq)[2])),max(1/(3*core.at(xq)[2])))
    for t in [500.,1000.,2000.,10000.]:
        a=np.log(t/170)
        f0=central.f(a)
        f2=core.f(a)
        out(name,'GeV f_ratio G_ratio',t,f2/f0,(4*f2+core.f(a,1))/(4*f0+central.f(a,1)))
    cases.append((name,z,h,probe))
run('central',f,d,False)
run('prior',alt,da,False)
for name in ['abs','down','u','tight','tail']:
    xx,y,dy=np.loadtxt('shape/'+name+'.csv',delimiter=',',skiprows=1).T
    assert np.array_equal(x,xx)
    run(name,y,dy)

batch=make(*(np.hstack([item[2].f(x,j) for item in cases]) for j in (0,1)))
for step in [.01,.004]:
    co=screen(R,batch,step=step)
    i=0
    for name,z,h,probe in cases:
        for scale,(a,c) in zip(z,co[2:4,i:i+len(z)].T):
            out(name,'step scale A cold',step,scale,a,c)
            if probe and scale==1:assert a<.001 and abs(c-1)<.005
        i+=len(z)
