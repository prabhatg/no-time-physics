"""Operators shared by the physical apparatus and the route-sum prediction."""
from itertools import product
import numpy as np
I=np.eye(2,dtype=complex);X=I[::-1].copy();Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.])
UP=I[:,0];PLUS=(I[:,0]+I[:,1])/np.sqrt(2);SING=np.array([0,1,-1,0])/np.sqrt(2)
SWAP=np.eye(4)[[0,2,1,3]];A=X+1j*Y;B=Z-1j*Y
GRAPHS={'fork':[[1,1],[1,3]],'theta':[[1,2,1],[3,1,2],[2,1,3]]}
TRUNK=2
def signed(e):return (int(e)+2)%5-2
def rot(M,t):return np.cos(t/2)*I-1j*np.sin(t/2)*M
def initial(id):
 if id[:1]=='T':return np.kron(PLUS,UP)
 if id=='G209':return np.kron(SING,UP)
 return UP.copy() if id=='G210' else np.ones(1)
def variants(id):
 return {'T145':['ratio','susceptible'],'T146':['coherent','halfmark','fullmark'],
         'G208':['electric_meter','unmetered'],'G209':['active','decoupled'],'G210':['slabs','vacuum']}[id]
def coin(d,theta):return np.eye(d)+np.expm1(1j*theta)*np.ones((d,d))/d
def initial_flux(d):
 return [(*v,(-sum(v))%5) for v in product(range(5),repeat=d-1)]
def hop(id,j,h,scale,e,theta,k,chi,var):
 """Outgoing exchange; j=-1 is the common trunk. Return survivor and loss matrices."""
 a,b=signed(e),signed(e-1)
 phase=np.exp(-1j*(.5*k*scale*(a*a+b*b)+chi*scale*(abs(a)==2 or abs(b)==2)))
 u=theta*(.17+.21*abs(b))*(1+.22*scale)
 if id[0]=='T':
  susceptibility=1+.62*(var=='susceptible' and j==0 and h==0)
  return phase*np.kron(np.diag([1,np.exp(1j*u)]),rot(X,2*u*susceptibility)),[]
 if id=='G208':return np.array([[phase]]),[]
 if id=='G209':
  U=I
  if j>=0 and h<=1:
   axis,angle=(X,.88) if ((j!=1)==(h==0)) else (Z,.73)
   U=rot(axis,(-1 if j>=2 else 1)*angle*theta)
  return phase*np.kron(I,np.kron(U,I)),[]
 vac=rot(.78*X+np.sqrt(1-.78**2)*Z,.41*theta)
 U=rot(Z,.47*theta*(1+abs(b)) if var=='slabs' and scale>=2 else 0)@vac
 p=(I+X)/2;q=I-p;s,t=np.exp(-np.array([.035,.14])/2)
 return phase*(s*p+t*q)@U,[np.sqrt(1-s*s)*p@U,np.sqrt(1-t*t)*q@U]
def contact(id,j,d,theta,var):
 n=len(initial(id))
 if id=='G209' and var=='active' and j==d-1:
  a=.49*theta;return np.kron(I,np.cos(a)*np.eye(4)-1j*np.sin(a)*SWAP)
 return np.eye(n)
def marks(id,var,j):
 if id!='T146' or var=='coherent':return [(-1,1.)]
 if var=='fullmark':return [(j,1.)]
 return [(-1,1/np.sqrt(2)),(j,1/np.sqrt(2))]
def electrical(arms,flux):return sum(sum(w)*signed(e)**2 for w,e in zip(arms,flux))
class Record:
 def __init__(self,id):
  n=len(initial(id));self.id=id;self.rho=np.zeros((2,n,n),complex);self.loss=np.zeros(2)
  self.meters=np.zeros((2,4));self.fine=[]
 def exit(self,p,y,w,energy,initial_energy,mark,field):
  mass=np.vdot(y,y).real
  self.rho[p]+=np.outer(y,y.conj())
  self.meters[p]+=mass*np.array([energy/2,w/2,max(w,0)/2,max(-w,0)/2])
  if w!=0 or initial_energy>=0:
   assert initial_energy<0 or w==energy-initial_energy
  self.fine.append((p,mark,str(tuple(int(x) for x in field)),initial_energy/2,w/2,energy/2,mass))
 def readings(self,var):
  id=self.id;ans={}
  for j,port in enumerate(('home','far')):
   r=self.rho[j];p=np.trace(r).real;z={'yield':p}
   def mean(op):return np.trace(op@r)/p
   if id[0]=='T':
    z.update(A=mean(np.kron(A,I)),B=mean(np.kron(I,B)),exchange=mean(np.kron(A.conj().T,B)))
   elif id=='G208':
    z['electric_energy_mass']=self.meters[j,0]
    if var=='electric_meter':
     for l,key in enumerate(('signed_drive_work','positive_drive_work','recovered_work'),1):z[key]=self.meters[j,l]
   elif id=='G209':
    z['impurity_flip_mass']=np.trace(np.kron(np.eye(4),np.diag([0,1]))@r)
    if j==0:z['singlet_mass']=np.trace(np.kron(np.outer(SING,SING),I)@r)
   else:z.update(converted_mass=r[1,1].real,converted_fraction=r[1,1].real/p)
   ans.update({port+'_'+k:v for k,v in z.items()})
  ans['lost_plus']=self.loss[0];ans['lost_minus']=self.loss[1]
  if id!='G210':del ans['lost_plus'],ans['lost_minus']
  return ans
