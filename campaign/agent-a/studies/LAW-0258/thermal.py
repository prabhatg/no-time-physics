import numpy as np,ctypes as c,sys,os
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import ellipk,ellipe
sys.path.insert(0,os.path.abspath('eos'));os.chdir('eos')
from eos import bath
for branch in (0,1,-1):bath(branch)
os.chdir('..')
from math import pi
M=2.435e18;mp=.938272;f2=M*mp;f=f2**.5;chi=.0755**4;eps=f/M/6**.5;m=(2*chi/f2)**.5
G=1500.;R=G**4;H0=G**2/M/3**.5
evolve=c.CDLL('./rotor.so').run;P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
evolve.argtypes=[c.c_int,c.c_double,c.c_double,P,P];evolve.restype=None
def emit(g,*v):print(*['%.12g'%z for z in v],file=g)
def model(mode,g,dx):
 tr,T,E,diag=bath(mode)
 b0=E(.005);shift=b0/R/g
 # Use log N to traverse the first heating crossing without seed cancellation.
 def rhs(w,y):
  D,b=R*np.exp(y);frac=tr(b)/b
  r=g*np.sqrt(R/(D+b))
  h=shift*np.exp(w)
  return [-h*(3+r),h*(r*D/b-4+frac)]
 def stop(w,y):return y[1]-np.log(E(5)/R)
 stop.direction=-1;stop.terminal=True
 sol=solve_ivp(rhs,(0,np.log(1+10/shift)),np.log([(R-b0)/R,b0/R]),method='DOP853',atol=3e-12,rtol=1e-12,dense_output=True,max_step=.04,events=stop)
 assert sol.success and len(sol.t_events[0])==1
 def values(N):
  return R*np.exp(sol.sol(np.log1p(N/shift)))
 def level(N,t):return np.log(values(N)[1]/E(t))
 def peak(N):
  D,b=values(N)
  return g*np.sqrt(R/(D+b))*D/b-4+tr(b)/b
 end=shift*np.expm1(sol.t[-1])
 pk=brentq(peak,1e-12,end);Tpk=T(values(pk)[1])
 hit=lambda t:brentq(level,pk,end,args=(t,))
 up=brentq(level,0,pk,args=(.155,),xtol=1e-30)
 tail=hit(10)
 n=int(np.ceil(tail/dx));h=tail/n
 N=np.linspace(0,tail,n+1)
 D,b=values(N);F=tr(b);S=D+b;H=np.sqrt(S/3)/M
 t=T(b);ent=(4*b-F)/(3*t)
 a=g*H0/H;dp=-(3+a)*D;bp=a*D-4*b+F
 sp=(F-4*b-3*D)/S
 trp=tr(b,1)*bp
 # Hot limit on first node of the rotor grid. The initial angle remains the cold plateau value.
 z=(t/.155)**8;z[0]=1e90
 X=chi*(1+1/(1+z));Y=eps*(D+F)
 xp=-chi*8*z/(1+z)**2*T(b,1)*bp/t;yp=eps*(dp+trp)
 X0=X/(f2*H**2);Y0=Y/(f2*H**2)
 # Avoid early spline derivative at b0 for the almost trace-free injected plasma:
 # derivative at first grid point is left as given, vary spacing to test sensitivity.
 co=np.column_stack([X0,Y0,3+sp/2,xp/(f2*H**2)-X0*sp,yp/(f2*H**2)-Y0*sp,((trp-4*bp-3*dp)/S-sp**2)/2])
 omega=np.sqrt(np.hypot(X0,Y0));p0=np.arctan2(X,Y);u=(Y*xp-X*yp)/(X*X+Y*Y)
 idx=np.where(np.signbit(Y[1:])!=np.signbit(Y[:-1]))[0]
 def atzero(s):
  d,b=values(s)
  return (d+tr(b))/R
 zeros=[]
 for j in idx:
  k=brentq(atzero,N[j],N[j+1],xtol=1e-15)
  d0,r0=values(k);w=g*np.sqrt(R/(d0+r0))
  der=eps*(-(3+w)*d0+tr(r0,1)*(d0*w-4*r0+tr(r0)))
  x=chi*(1+1/(1+(T(r0)/.155)**8))
  zeros.append((k,T(r0),abs(der)/x*f*np.sqrt((d0+r0)/3)/M/np.sqrt(x)))
 B=values(end)[1];U=values(up)[1]
 def entropy(b):return (4*b-tr(b))/(3*T(b))
 # beyond 5 GeV use entropy conservation after verifying negligible residual dust
 down=end+np.log(entropy(B)/entropy(E(.155)))/3
 return locals()
def main():
 with open('plasma.log','w') as pl,open('rotor.log','w') as rr,open('path.log','w') as log,open('zeros.log','w') as zlog:
  print('mode g dx up peakT Npeak down dust5 SdownSup minTheta maxRate maxAbsP minOmega',file=pl)
  print('mode g dx sub start N T steps x v omega energyScaled actionTarget sRatio dustRatio',file=rr)
  print('mode g N T trace X Y xeq x xprime',file=log)
  print('mode g dx N T angularRateOverMass',file=zlog)
  for mode in [0,1,-1]:
   for g in [.1,1,10,100]:
    for dx in [2e-4,5e-5]:
     a=model(mode,g,dx);N,D,b,X,Y,T,H,ent,omega,p0,u,t,co=[a[k] for k in 'N D b X Y T H ent omega p0 u t co'.split()]
     de,be=a['values'](a['end']);entropy=a['entropy']
     emit(pl,mode,g,dx,a['up'],a['Tpk'],a['pk'],a['down'],de/be,entropy(be)*np.exp(3*(a['end']-a['up']))/entropy(a['U']),min(Y/eps),max(abs(u)/omega),max(abs(u)),min(omega))
     for z in a['zeros']:emit(zlog,mode,g,dx,*z)
     for res in (20,50,100):
      out=np.zeros((len(N),3))
      out[0,0]=np.arctan2(chi*(1+np.cos(.005)),4*eps*R+chi*np.sin(.005))
      evolve(len(N)-1,a['h'],res,co,out);x,v,steps=out.T
      assert np.isfinite(x).all()
      for s in (40,20,10):
       j=np.argmin(abs(N-a['hit'](s))) if s!=10 else -1
       k2=np.sin((x[j]-p0[j])/2)**2+((v[j]-u[j])/(2*omega[j]))**2
       act=k2*2*(1+k2/8+3*k2**2/64) if k2<1e-4 else 8/pi*(ellipe(k2)-(1-k2)*ellipk(k2)) if k2<1 else -1
       yield0=act*f2*omega[j]*H[j]*m/ent[j]/.4374643e-9
       emit(rr,mode,g,dx,res,out[0,0],N[j],t[j],steps[j],x[j],v[j],omega[j],k2,yield0,ent[j]*np.exp(3*(N[j]-N[-1]))/ent[-1],D[j]/b[j])
      if dx<1e-4 and res==100:
       for j in np.linspace(0,len(N)-1,81).astype(int):emit(log,mode,g,N[j],t[j],Y[j]/eps,X[j],Y[j],p0[j],x[j],v[j])
if __name__=='__main__':main()
