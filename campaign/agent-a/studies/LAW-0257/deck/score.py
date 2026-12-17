import numpy as np,ctypes as c
from scipy.integrate import simpson
from search import candidate
a,b,_=candidate()
solve=c.CDLL('./wave.so').solve
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
solve.argtypes=[c.c_int,c.c_double,c.c_int,P,P]
def run(s,L,D,A,step):
 x=8*(np.arange(L)/L-.5);v=np.zeros(L)
 inside=np.abs(x)<1
 v[inside]=A*np.exp(1-1/(1-x[inside]**2))
 out=np.zeros((121,4))
 solve(L,D,step,np.kron(np.array(list(map(int,s))),v),out)
 assert np.isfinite(out).all()
 return out
def emit(f,*values):
 print(*['%.10g'%q for q in values],file=f)
def W(u):return u[:,1]/u[:,0]
print('D A L sub E0 drift leakage integral integralViaQ peakTime wA wB gap atFinePeak splitTime')
with open('samples.log','w') as f:
 print('D A t wA wB dP dN dQ',file=f)
 for D in (1,4,8):
  for A in (.25,.5):
   trials=[(48,5),(96,5),(192,5),(192,10)]
   pairs=[(run(a,L,D,A,k),run(b,L,D,A,k)) for L,k in trials]
   x,y=pairs[2];idx=abs(W(y)-W(x)).argmax()
   t=D*np.arange(121)/20
   for (u,v),(L,k) in zip(pairs,trials):
    E=u[0,0]
    drift=max(np.abs(q[:,0]-E).max()/E for q in (u,v))
    wA,wB=W(u),W(v)
    i=abs(wB-wA).argmax()
    z=np.where((wB+1/3)*(wA+1/3)<0)[0]
    sec=t[:38];weight=sec[-1]-sec
    delta=(v-u)[:38]
    p=simpson(delta[:,1]*weight,x=sec)
    q=(16*delta[-1,3]+4*simpson(delta[:,2]*weight,x=sec))/3
    emit(None,D,A,L,k,E,drift,abs(wB[:28]-wA[:28]).max(),p,q,t[i],wA[i],wB[i],wB[i]-wA[i],wB[idx]-wA[idx],t[z[0]] if len(z) else -1)
   for j in range(len(t)):emit(f,D,A,t[j],W(x)[j],W(y)[j],*(y-x)[j,1:])
   shift=run(a[7:]+a[:7],96,D,A,5)
   print('shift',D,A,'%.9g'%abs(shift-pairs[1][0]).max())
