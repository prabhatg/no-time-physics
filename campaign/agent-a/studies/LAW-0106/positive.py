"""Independent SSP RK3 transfer in the original cooling coordinate."""
from plasma import bath,H,rate,rho0,s0,start,end,loadcases,rinit,runs,ent1
from math import exp,log,pi
import numpy as np,csv
from scipy.special import expit
def solve(f,b,total,maxh):
    n=24
    grid=np.arange(241)/n
    y=np.zeros(246)
    y[0]=1 # scale factor, not log
    y[1]=total*rinit
    y[3]=1
    def stage(x,u,h):
        a,X,J,S,W=u[:5]
        r,w,c=bath(start*exp(-x))
        P=u[5:]
        z=rate/H(r+(X+J+sum(P))*rho0/a**4)
        k=10*expit(2*(log(a)-grid))
        gain=k@P
        step=h*c/(3*w-z*gain*rho0/a**4)
        assert step>0
        t=step*z
        # Forward Euler loss factors on all positive components must remain nonnegative.
        if t*(10+b)>.96:return None
        g=log(a)*n
        i=int(g)
        v=np.empty_like(u)
        v[0]=a*(1+step)
        v[1]=(1+step-t)*X+t*b*P.sum()
        v[2]=J+t*(1-f)*X
        v[3]=S+t*gain*rho0/(a*start*exp(-x)*s0)
        v[4]=W+step*((4*r-3*w)*a**4/rho0+X)
        v[5:]=(1-t*(b+k))*P
        v[5+i]+=t*f*X*(1-(g-i))
        v[6+i]+=t*f*X*(g-i)
        assert min(v[5:])>=0 and min(v[1:4])>=0
        return v
    x=0;h=maxh;j=0;smallest=1.
    while x<log(start/end):
        h=min(h,log(start/end)-x)
        a=stage(x,y,h)
        z=stage(x+h,a,h) if a is not None else None
        v=stage(x+h/2,.75*y+.25*z,h) if z is not None else None
        if v is None:
            h*=.5
            continue
        y=y/3+v*(2/3)
        x+=h;j+=1
        smallest=min(smallest,y[1],y[2],min(y[5:]))
        h=min(maxh,h*1.1)
    a,X,J,S,W=y[:5]
    tot=bath(end)[0]*a**4/rho0+X+J+y[5:].sum()
    return [j,smallest,S,J*rho0/a**4/(7*pi*pi/120*end**4),abs(tot-1-total*rinit-W)/tot,abs(a**3*ent1/(end*s0)-S)]
with open('positive.csv','w') as file:
    w=csv.writer(file,lineterminator='\n')
    w.writerow('case maxstep steps minimum entropy extra residual entropy_error dS dExtra'.split())
    for name,f,b,e,s in runs:
        if name not in ['base','dissolve','mixed','delay']:continue
        ref=next(r for r in loadcases() if r['case']==name)
        for h in [.008,.004]:
            a=solve(f,b,e+s,h)
            row=[name,h,*a,a[2]-float(ref['D']),a[3]-float(ref['delta'])]
            print(*row,flush=True);w.writerow(row)
