from bath import *
import subprocess
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
b=cooling()
grid=np.linspace(0,brentq(lambda n:b(n)[0]-3,0,2),4001)
C=CubicHermiteSpline(grid,b(grid)[:,:5],b(grid,1)[:,:5])
data=np.c_[np.diff(grid),C.c.transpose(1,2,0).reshape(-1,20)]
print('kappa mid s res phi4 Nstop Tcross peakAbs maxLag maxKinFraction',flush=True)
out=subprocess.check_output('./fields',input=str(len(data))+'\n'+'\n'.join(' '.join(map(str,row)) for row in data),text=True)
print(out,end='')
previous={}
for row in out.splitlines():
 kap,mid,s,r,p,n,t,*_=row.split()
 if r=='12':previous[kap,mid,s]=float(n)
 else:assert abs(float(n)/previous[kap,mid,s]-1)<.001
 if float(kap):continue
 assert (t!='--')==((int(s)>0) != bool(int(mid)))
 if t!='--' and int(mid)==0:assert abs(float(t)-3.07781833)<.0001
