"""Follow-up. Exact scalar loop Hessian, two independent kernels, trial waves."""
from common import *
from flint import fmpz_mat
from math import sin,asinh,sqrt,log,pi
from scipy.integrate import quad
from csv import writer
def matter(x,q,e,d,G,h):
 # pair bilinear tr(G H'')-tr(G H' G H')
 i,j=e.T
 def first(a):
  z=np.zeros_like(G);z[i,j]=-h*a;z[j,i]=h*a;return G@z
 return 2*h*((x*q)@G[i,j])+np.einsum('ij,ji',first(x),first(q))
with open('sea.csv','w') as f:
 out=writer(f,lineterminator='\n');out.writerow('d rep smear bareT bareX bareNull seaT seaX seaNull boostMean rank'.split())
 for d in (2,4):
  for k in range(-1,4):
   P,R=grid(d,round(81**(1/d))) if k<0 else sample(d,81,k,'fixed')
   E,Q,n=diamonds(R);i,j=E.T;B=np.eye(len(R))[i]-np.eye(len(R))[j]
   D=np.zeros((len(Q),len(E)),dtype=int);D[np.arange(len(Q))[:,None],Q]=[1,1,-1,-1]
   h=.25;G=np.linalg.inv(.01*np.eye(len(R))+h*B.T@B)
   a=np.sin(P[:,0]);assert abs(matter(B@a,B@a,E,d,G,h))<1e-8
   for s in range(1 if k<0 else 2):
    w=.75**(n-2) if s else (n==2)*1.
    r=fmpz_mat(D[w>0].tolist()).rank()
    b=[];l=[]
    for x in (P[:,0],P[:,1],P[:,0]-P[:,1],(5*P[:,0]+3*P[:,1])/4,(5*P[:,0]-3*P[:,1])/4):
     q=(x[i]+x[j])*(P[j,-1]-P[i,-1])*.5
     b.append(w@(D@q)**2)
     l.append(matter(q,q,E,d,G,h))
    y=np.array(b)+l;boost=(y[3]+y[4])/(2*y[0])
    assert boost>=25/16-1e-9
    out.writerow([d,k,s,*np.round(b[:3]+l[:3]+[boost],10),r])
a=np.loadtxt('sea.csv',skiprows=1,delimiter=',')
assert np.array_equal(a[:,-1],np.loadtxt('rank.csv',skiprows=1,delimiter=',')[:,6])
for s in range(2):
 u=a[(a[:,0]==4)&(a[:,1]>=0)&(a[:,2]==s)]
 ratio=(u[:,5]+u[:,8])/(u[:,3]+u[:,6])
 print('4D smear',s,'total null/t',ratio.round(5),'boost mean/t',u[:,9].round(5),'sea fraction null',(u[:,8]/(u[:,5]+u[:,8])).round(5))
for p in (.5,.25,.125,.0625,.03125):
 for n in (1,3):
  k2=n*(2*sin(p/(2*sqrt(n))))**2
  E=lambda m:2*asinh(sqrt(k2+(m*m/.25))/2)
  photon=E(0);scalar=E(.1)
  e0=2*asinh(.1)
  print('Euclidean |p|',p,'axes',n,'Eγ Eφ cγ cφ/cγ quartic',np.round([photon,scalar,photon/p,sqrt(scalar**2-e0**2)/photon,(k2-p*p)*n/p**4],9))
print('OPAL delta alpha in 1e-5')
per=1e5*log(6.07/1.81)/(137.036*3*pi)
def lepton(m):
 return 1e5*2/(137.036*pi)*quad(lambda x:x*(1-x)*log((m*m+6.07*x*(1-x))/(m*m+1.81*x*(1-x))),0,1)[0]
print('massless unit',round(per,5),'one-loop checks e,mu,tau',np.round([lepton(m) for m in [.000511,.10566,1.7769]],5))
err=sqrt(58**2+43**2+30**2+8**2)
cap=440-460+1.645*err
print('delta, combined err, cap, fraction',-20,err,cap,cap/460)
for w in (460,202,258,per,per/4,per*.01):
 z=3*cap/w
 print('weight epsMax rMax signal(r=1.25)',np.round([w,cap/w,1+.5*(z+sqrt(z*z+4*z)),w/60],6))
s=cap/(per/2)
print('additional light quartet rMax',round((s+sqrt(s*s-4))/2,6))
print('4,5,5.1 additional scalar units',np.round(np.array([4,5,5.1])*per/4,6))
