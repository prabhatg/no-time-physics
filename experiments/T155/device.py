"""Local material response, field moves and registered readouts."""
import numpy as np
from itertools import product
from functools import lru_cache
I=np.eye(2,dtype=complex);X=I[::-1].copy();Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.])
UP=I[:,0];PLUS=(I[:,0]+I[:,1])/np.sqrt(2);SING=np.array([0,1,-1,0])/np.sqrt(2)
SWAP=np.eye(4)[[0,2,1,3]];A=X+1j*Y;B=Z-1j*Y
GRAPHS={'double':((1,3),(2,1)),'trident':((3,1,2),(1,3))}
PLATES={'plain':0.,'biased':np.pi/3}
def signed(e):return (int(e)+2)%5-2
def rot(M,t):return np.cos(t/2)*I-1j*np.sin(t/2)*M
def variants(id):
 return {'T155':['locked','susceptible'],'T156':['blank','held','reversed','copied_reversed'],
 'G218':['ready','lean'],'G219':['exchange','bypass'],'G220':['matter','vacuum']}[id]
def initial(id):
 if id[0]=='T':return np.kron(PLUS,UP)
 if id=='G219':return np.kron(SING,UP)
 return UP.copy() if id=='G220' else np.ones(1)
def sectors(d):
 # coherent finite packet: vacuum and oriented flux strings; duplicate-free.
 return [(t,-t)+((0,) if d==3 else ()) for t in (-2,-1,0,1,2)]+([(-1,-1,2),(-1,0,1),(0,-1,1)] if d==3 else [])
def bank(id,var):
 if id=='G218':return ([2],12) if var=='lean' else ([10],25)
 return ([7,8,9,10,11],25)
def weights(graph):return GRAPHS[graph][0]+GRAPHS[graph][1]+(2,)
def energy(w,E):return sum(a*signed(e)**2 for a,e in zip(w,E))
def coin(n,th):return np.eye(n)+np.expm1(1j*th)*np.ones((n,n))/n
@lru_cache(maxsize=32000)
def gates(id,stage,j,w,e,th,k,c,wrap,var):
 a,b=signed(e),signed(e-1)
 phase=np.exp(-1j*w*(k*(a*a+b*b)/2+c*int(max(abs(a),abs(b))==2)+wrap*int(a==-2 and b==2)))
 if id[0]=='T':
  u=th*(.17+.21*abs(b))*(1+.22*w)
  scale=1+.62*(var=='susceptible' and stage==0 and j==0)
  return phase*np.kron(np.diag([1,np.exp(1j*u)]),rot(X,2*u*scale)),[]
 if id=='G218':return np.array([[phase]]),[]
 if id=='G219':
  M=I
  if stage<2:
   axis,angle=(X,.88) if (stage+j)%2==0 else (Z,.73)
   M=rot(axis,angle*th)
  z=.49*th if stage==1 and j==1 and var=='exchange' else 0
  exch=np.cos(z)*np.eye(4)-1j*np.sin(z)*SWAP
  return phase*np.kron(I,np.kron(M,I)@exch),[]
 vac=rot(.78*X+np.sqrt(1-.78**2)*Z,.41*th)
 U=rot(Z,.47*th*(1+abs(b)) if var=='matter' and w>=2 else 0)@vac
 p=(I+X)/2;q=I-p;s,t=np.exp(-np.array([.035,.14])/2)
 return phase*(s*p+t*q)@U,[np.sqrt(1-s*s)*p@U,np.sqrt(1-t*t)*q@U]
def marker(id,var,j):
 # Registers begin blank. Modular addition j+1, copying, and optional inverse.
 if id!='T156' or var=='blank':return 0,0
 written=(j+1)%4
 return (written if var=='held' else (written-(j+1))%4, written if var=='copied_reversed' else 0)
class Record:
 def __init__(self,id,graph,var):
  self.amps={};self.id=id;self.var=var;self.graph=graph
 def put(self,key,v):
  self.amps[key]=self.amps.get(key,0.)+v
 def summarize(self):
  n=len(initial(self.id));rho=np.zeros((2,n,n),complex);m={};led=np.zeros((2,6));fine=[]
  cap=bank(self.id,self.var)[1];ws=weights(self.graph);accounts=np.zeros((2,6))
  for (place,tag,E,q,total,mark,copy),v in sorted(self.amps.items()):
   p=np.vdot(v,v).real
   e=energy(ws,E)
   assert 0<=q<=cap and e+q==total
   m[place]=m.get(place,0.)+p
   if self.id=='G218':
    q0=bank(self.id,self.var)[0][0];ww=(q0-q)/2
    accounts[int(place=='blocked')]+=p*np.array([q/2,e/2,ww,max(0,ww),max(0,-ww),(total-q0)/2])
   if place in ('mid','far','home'):
    z=0 if place=='home' else 1
    rho[z]+=np.outer(v,v.conj())
    if self.id=='G218':
     q0=bank(self.id,self.var)[0][0];work=(q0-q)/2
     led[z]+=p*np.array([q/2,e/2,work,max(0,work),max(0,-work),(total-q0)/2])
   fine.append((place,tag,','.join(map(str,E)),q/2,e/2,total/2,mark,copy,p))
  out={};out['blocked']=m.get('blocked',0.)
  out['mid_mass']=m.get('mid',0.);out['far_mass']=m.get('far',0.)
  if self.id=='G218':
   for label,vec in [('all',accounts.sum(axis=0)),('blocked',accounts[1])]:
    for name,val in zip(['bank','field','work','supplied','recovered','initial_field'],vec):out[label+'_'+name]=val
  if self.id=='G220':out['lost_plus']=m.get('lost_plus',0.);out['lost_minus']=m.get('lost_minus',0.)
  for j,label in enumerate(['home','nonhome_pad']):
   r=rho[j];p=np.trace(r).real;out[label+'_yield']=p
   if self.id[0]=='T':
    assert p>1e-8
    for k,op in [('A',np.kron(A,I)),('B',np.kron(I,B)),('exchange',np.kron(A.conj().T,B))]:
     out[label+'_'+k]=np.trace(op@r)/p
   if self.id=='G218':
    for k,a in zip(['bank','field','work','supplied','recovered','initial_field'],led[j]):out[label+'_'+k]=a
   if self.id=='G219':
    out[label+'_flip']=np.trace(np.kron(np.eye(4),np.diag([0,1]))@r)
    if j==0:out['home_singlet']=np.trace(np.kron(np.outer(SING,SING),I)@r)
   if self.id=='G220':out[label+'_converted_mass']=r[1,1].real;out[label+'_converted_fraction']=r[1,1].real/p
  return out,fine
