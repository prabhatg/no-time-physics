"""Recompute the old transverse metric by integrating each half rod's stress."""
from itertools import product
import hashlib, csv
import numpy as np
from numpy import pi,sin,cos,sqrt
assert hashlib.sha256(open('optics115.input','rb').read()).hexdigest()=='6c61f1891b27b640a028aca6e55b7cff08efd5867b241acf26d5bdaef081fc20'
def rods(name):
    if name=='x':return [(np.array([1,0,0]),1)]
    if name=='shear':return list(zip(np.eye(3),[1,-1]))
    weights={'three':[1,0,0],'seven':[.4,0,.45],'thirteen':[2/7,8/35,27/140]}[name]
    # Include both directions with half the weight.
    return [(np.array(v)/sqrt(n),weights[n-1]/2)
            for v in product([-1,0,1],repeat=3) if (n:=sum(map(abs,v)))]
x,w=np.polynomial.legendre.leggauss(48)
x=(x+1)/2
k=pi/2
with open('optics115.input') as old,open('optics115-corrected.csv','w') as new:
    src=csv.reader(old)
    dst=csv.writer(new,lineterminator='\n')
    dst.writerow(next(src))
    err=[]
    for name,chi,view,q,*vals in src:
        f=float(chi)
        az,z={'pole':(0,1),'tilt':(.31,.63),'edge':(pi/4,0)}[view]
        y=sqrt(1-z*z)
        n=np.array([y*cos(az),y*sin(az),z])
        P=np.array([[z*cos(az),z*sin(az),-y],[-sin(az),cos(az),0]])
        K=1e-7*(f/k)**2
        S=sum(-K*.001*k*wt*(w@(cos(k*x)*cos(f*x*(u@n))))*np.outer(u,u) for u,wt in rods(name))
        T=P@S@P.T
        h=2/1000*(2*(1-float(q))*T+(2*float(q)-1)*np.trace(T)*np.eye(2))
        corrected=np.array([(h[0,0]-h[1,1])/2,h[0,1],np.trace(h)/2,h[0,0]/2,h[1,1]/2])
        err.append(max(abs(corrected-2*np.array(vals,float)))/(K*.001/1000))
        dst.writerow([name,chi,view,q,*corrected])
assert len(err)==270 and max(err)<1e-11
print('Reintegrated rows, max residual scaled by KA/r:',len(err),max(err))
