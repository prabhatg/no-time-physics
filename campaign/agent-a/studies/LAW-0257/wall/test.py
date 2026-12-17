import numpy as np,ctypes as c
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
f=c.CDLL('./lattice.so').run
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
f.argtypes=[c.c_int,c.c_int,c.c_int,c.c_double,P,P]
kink=solve_ivp(lambda t,y:(1-y**4)/4,[0,60],[0.],atol=1e-14,rtol=1e-12,dense_output=True,method='DOP853')
def trial(mode,n,delta=0,sub=8):
 u=((np.arange(n)+.5)/n-.5)*60
 z,y,x=np.meshgrid(u,u,u,indexing='ij')
 if mode=='sphere':d=np.sqrt(x*x+y*y+z*z)-14
 if mode=='slab':d=abs(x)-15
 if mode=='twist':d=x-3*np.cos(2*np.pi*y/60)*np.cos(2*np.pi*z/60)
 if mode=='wave':d=x
 w=np.linspace(0.,57,57001)
 a=np.sign(d)*np.interp(abs(d),w,kink.sol(w)[0])
 root=brentq(lambda j:j**3*(1-j**4)/4-7*delta*j**6*(j-1)/64,-1.2,-.5)
 gap=(1-root**4)**2+delta*(1-8*root**7+7*root**8)/16
 a=(1+root)/2+(1-root)*a/2
 if mode=='wave':a=.15*np.sin(2*np.pi*x/60)
 log=np.zeros((51,14))
 f(n,-1 if mode=='twist' else 1,sub,delta,np.stack([a,a*0]),log)
 U,K,X,Y,Z,J,neg,deep,L,rows,span,A,D,flux=log.T
 E=U+K+X+Y+Z;drift=max(abs(E/E[0]-1))
 W=(K-U-(X+Y+Z)/3)/E
 dp=(2*X-Y-Z)/E
 assert np.isfinite(log).all()
 for j in (0,5,10,15,20,25,30,35,40,45,50):
  print(mode,n,delta,sub,j,*['%.10g'%v for v in [gap,E[j],W[j],dp[j],J[j],flux[j],neg[j],deep[j],L[j],rows[j],span[j],U[j],K[j],X[j],Y[j],Z[j],drift,min(rows),min(span),min(E)*60,max(A*D**.5)**2*30/n]],flush=True)
print('mode n delta sub z gap E w normalStressContrast J force neg deep area1 rowCross rowSpan U K X Y Z drift minCross minSpan minEL B')
for n in [48,72]:
 trial('slab',n)
 trial('slab',n,.15)
 trial('sphere',n)
 trial('twist',n)
trial('wave',48)
