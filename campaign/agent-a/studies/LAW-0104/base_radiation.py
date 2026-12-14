"""Line of sight integral of the massive test-species hierarchy in the radiation era."""
from relic import *
from scipy.interpolate import CubicSpline
q,y1,y2=np.loadtxt('distribution.csv',delimiter=',',skiprows=1).T
W=y1+y2
W/=W.sum()
dq=leggauss(len(q))[1]*35
slope=-CubicSpline(np.log(q),np.log(W/(q*q*dq)))(np.log(q),1)
print('nonrelativistic slope moment',W@slope)
def j02(u):
    b=u<.06
    x=np.where(b,.06,u)
    j=np.sin(x)/x
    s=(j-np.cos(x))/x
    p=3*s/x-j
    t=s-3*p/x
    y=u[b]**2
    j[b]=1-y/6+y**2/120-y**3/5040
    s[b]=u[b]*(1/3-y/30+y*y/840-y**3/45360)
    p[b]=y*(1/15-y/210+y*y/7560)
    t[b]=u[b]*(2/15-4*y/210+6*y*y/7560)
    return j,-s,p,t
def solve(row,k,step):
    factor=k*299792.458/(100*h0*np.sqrt(rr))
    x0=aend*factor
    X=1e-5*factor
    a0=T0/2*(entropy(2,3.91)/s0/float(row['D']))**(1/3)
    c=2*q*a0*factor/float(row['mass_GeV'])
    x=np.r_[np.geomspace(x0,1,129)[:-1],np.linspace(1,X,2*int(np.ceil((X-1)/(2*step)))+1)]
    y=x/np.sqrt(3)
    phi=3*(np.sin(y)-y*np.cos(y))/y**3
    grad=(3*np.sin(y)/y-3*phi)/x
    b=x<.1
    phi[b]=1-y[b]**2/10+y[b]**4/280-y[b]**6/15120
    grad[b]=(-y[b]/5+y[b]**3/70-y[b]**5/2520)/np.sqrt(3)
    def integrate(u):
        return simpson(u[...,:129],x=x[:129],axis=-1)+simpson(u[...,128:],x=x[128:],axis=-1)
    cold=-1.5*phi[0]+3*(phi[-1]-phi[0])-integrate(x*phi*np.log(X/x))
    z=[]
    for g in np.array_split(c,14):
        g=g[:,None]
        stretch=x/g
        distance=g*(np.arcsinh(X/g)-np.arcsinh(stretch))
        force=phi*np.hypot(stretch,1)
        j,jp,h,hp=j02(distance)
        z.append([-.5*phi[0]*f[:,0]+integrate(grad*f+force*fp) for f,fp in [(j,jp),(h,hp)]])
    z=np.hstack(z)
    w=W*np.hypot(c,X)
    mono,quad=z@(w*slope)/w.sum()
    return [mono,cold,mono/cold,quad]
with open('radiation.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('case,k,step,density,cold,ratio,quadrupole'.split(','))
    for row in list(csv.DictReader(open('cosmos.csv')))[:3]:
        for k in [100,500,1000,1500,2000,3000]:
            for step in [.8,.4]:
                y=solve(row,k,step)
                out.writerow([row['case'],k,step,*y])
                if step==.8:ref=y
                else:print(row['case'],k,*y,'ratio change',y[2]-ref[2],flush=True)
