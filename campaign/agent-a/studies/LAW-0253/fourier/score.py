import ctypes as ct,sys
from flow import *
from concurrent.futures import ThreadPoolExecutor
from scipy.integrate import DOP853
lib=ct.CDLL(sys.argv[1])
ptr=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
lib.go.argtypes=[ct.c_double]*5+[ptr]*4+[ct.c_int,ptr]
lib.go.restype=None
C=3*(M*5e-12)**2;u2=1500**4/C
A=np.ascontiguousarray(DOP853.A)
B=np.ascontiguousarray(DOP853.B)
def one(arg):
 w,dt,start,stop=arg
 s=np.zeros(8)
 lib.go(w,start,dt,stop,u2,A,B,grid,poly,count,s)
 y,v,b,N,yf,vf,peak,n=s
 h=hub(b,y,v)
 assert 0<b<=peak<u2 and np.isfinite(s).all()
 if count:
  F=float(trace(C*b))/C;T=float(temp(C*b));Tp=float(temp(C*peak))
 else:
  F=0
  T,Tp=(C*np.array([b,peak])*30/(106.75*np.pi**2))**.25
 p=y-F
 c=(p*p+v*v+3*h*p*v-(p/2+3*F/4)*p*p)*3*T/(4*(4*b-F)*target)
 return [w,dt,start,stop,c,Tp,T,p,v,F,b,h,N,n,yf-F,vf]
print('mode W dt start stop C Tmax T p v F b h N n pf vf')
for name,sign,width in [('ideal',0,.12),('base',0,.12),('plus',1,.12),('minus',-1,.12),('wide',0,.24)]:
 trace,temp,energy,_=bath(sign,width)
 grid=np.ascontiguousarray(trace.x/C)
 poly=np.ascontiguousarray(trace.c.T*[C*C,C,1,1/C])
 count=0 if name=='ideal' else len(grid)
 widths=[.01,2.,4.,6.]+[i/100 for i in range(800,1201)]
 with ThreadPoolExecutor(4) as pool:
  a=list(pool.map(one,[(w,.2,22.,3000.) for w in widths]))
  select=set(list(range(4))+list(range(4,len(a),50)))
  for i in range(1,len(a)):
   if (a[i][4]-1)*(a[i-1][4]-1)<0:select.update([i-1,i])
  extra=[(widths[i],.1,22.,3000.) for i in sorted(select)]
  for w in [.01,2,4,6,8,10,10.06,12]:
   extra.extend([(w,.05,22.,3000.),(w,.1,max(8.,.4/w),400.+6*w),(w,.1,22.,400.+6*w)])
  for row in a+list(pool.map(one,extra)):print(name,*['%.13g'%x for x in row])
 sys.stdout.flush()
