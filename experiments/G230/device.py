"""Local charge, gauge, spin, bank and detector operators in registered native units."""
import numpy as np
from itertools import product
from functools import lru_cache
I=np.eye(2,dtype=complex);X=I[::-1].copy();Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.])
H=np.array([[1,1],[1,-1]])/np.sqrt(2);UP=I[:,0];PLUS=H[:,0];SING=np.array([0,1,-1,0])/np.sqrt(2)
SWAP=np.eye(4)[[0,2,1,3]];A=X+1j*Y;B=Z-1j*Y
GRAPHS={'return_fork':((1,3),(2,)),'two_junctions':((1,2),(2,),(3,1))}
LAPS={'return_fork':3,'two_junctions':2}
def signed(e):return (int(e)+2)%5-2
def rot(M,t):return np.cos(t/2)*I-1j*np.sin(t/2)*M
def variants(id):return {'T165':['locked','susceptible'],'T166':['unmarked','record_Z','record_X'],
 'G228':['funded','lean'],'G229':['active','commuting','bypass'],'G230':['matter','vacuum']}[id]
def initial(id):
 if id=='T165':return np.kron(PLUS,UP)
 if id=='T166':return np.kron(np.kron(PLUS,UP),UP)
 if id=='G229':return np.kron(SING,UP)
 return UP.copy() if id=='G230' else np.ones(1)
def source(graph):
 g=GRAPHS[graph];parts=[[(t,-t) for t in range(-2,3)] if len(w)==2 else [(0,)] for w in g]
 return [sum(s,()) for s in product(*parts)]
def bank(id,var):
 if id=='G228':return ([2],10) if var=='lean' else ([9],22)
 return ([5,6,7,8,9],22)
def weights(graph):return sum(GRAPHS[graph],())
def energy(w,E):return sum(t*e*e for t,e in zip(w,E))
@lru_cache(maxsize=30000)
def hop(id,stage,j,w,e,q,th,k,c,d,gamma,var):
 b=signed(e-1);wr=(e==-2 and b==2)
 phase=np.exp(-1j*w*(k*(e*e+b*b)/2+c*(max(abs(e),abs(b))==2)+d*wr+gamma*(wr and q>=6)))
 if id.startswith('T'):
  u=th*(.17+.21*abs(b))*(1+.22*w)
  z=1+.62*(var=='susceptible' and wr);U=np.kron(np.diag([1,np.exp(1j*u)]),rot(X,2*z*u))
  if id=='T166':U=np.kron(U,X if stage==0 and j==1 and var!='unmarked' else I)
  return phase*U,[]
 if id=='G228':return np.array([[phase]]),[]
 if id=='G229':
  ax= X if var=='commuting' or (stage+j)%2==0 else Z
  ang=(.88 if (stage+j)%2==0 else .73)*th
  angle=.49*th if stage==0 and j==1 and var!='bypass' else 0
  exchange=np.cos(angle)*np.eye(4)-1j*np.sin(angle)*SWAP
  return phase*np.kron(I,np.kron(rot(ax,ang),I)@exchange),[]
 U=rot(.78*X+np.sqrt(1-.78**2)*Z,.41*th)
 if var=='matter' and w>=2:U=rot(Z,.47*th*(1+abs(b)))@U
 p=(I+X)/2;s,t=np.exp(-np.array([.035,.14])/2)
 return phase*(s*p+t*(I-p))@U,[np.sqrt(1-s*s)*p@U,np.sqrt(1-t*t)*(I-p)@U]
@lru_cache(maxsize=256)
def detector(id,var,q,th):
 n=len(initial(id))
 if q<2:return np.zeros((n,n)),np.eye(n)
 p=np.sin(th/2)**2
 if id!='T166':return np.eye(n)*np.sqrt(p),np.eye(n)*np.sqrt(1-p)
 # A home-only reversible analyzer changes which material pointer triggers the latch.
 U=H if var=='record_X' else I
 P=U@np.diag([p,.88])@U.conj().T
 cap=U@np.diag(np.sqrt([p,.88]))@U.conj().T
 pas=U@np.diag(np.sqrt([1-p,.12]))@U.conj().T
 return np.kron(np.eye(4),cap),np.kron(np.eye(4),pas)
class Record:
 def __init__(self,id,var,graph):
  self.id=id;self.var=var;self.graph=graph;self.amps={};self.enc={}
 def add(self,where,key,v):
  db=self.amps if where=='exit' else self.enc
  db[key]=db.get(key,0.)+v
 def output(self):
  id=self.id;w=weights(self.graph);qs,cap=bank(id,self.var)
  n=len(initial(id));rho=np.zeros((2,n,n),complex);m={};le=np.zeros(9);fine=[]
  for (port,lap,stage,ch,E,q,total,latch),v in sorted(self.amps.items()):
   e=energy(w,E);assert 0<=q<=cap and e+q+latch==total
   p=np.vdot(v,v).real;m[port]=m.get(port,0.)+p
   if port in ('home','side'):rho[int(port=='side')]+=np.outer(v,v.conj())
   if id=='G228':
    q0=qs[0];drive=(q0-q)/2;field=(e-total+q0)/2
    le+=p*np.array([q/2,e/2,latch/2,drive,max(0,drive),max(0,-drive),field,total/2,(total-q0)/2])
   fine.append((port,lap,stage,ch,','.join(map(str,E)),q/2,e/2,latch/2,total/2,p))
  visits=[]
  for (tag,lap,E,q,total),v in sorted(self.enc.items()):visits.append((tag,lap,','.join(map(str,E)),q/2,total/2,np.vdot(v,v).real))
  out={k:m.get(k,0.) for k in ['blocked','timeout','home','side']}
  if id=='G230':out.update({k:m.get(k,0.) for k in ['lost_plus','lost_minus']})
  out['missed_home_encounters']=sum(r[-1] for r in visits if r[0]=='miss')
  out['home_encounters']=sum(r[-1] for r in visits if r[0]=='incident')
  if id=='G228':
   for key,val in zip('bank field latch net_bank_supply positive_supply recovered field_change initial_total initial_field'.split(),le):out[key]=val
  for t,name in enumerate(('home','side')):
   r=rho[t];p=np.trace(r).real
   if id.startswith('T'):
    assert p>1e-9
    for tag,M in [('A',np.kron(A,I)),('B',np.kron(I,B)),('exchange',np.kron(A.conj().T,B))]:
     op=np.kron(M,I) if id=='T166' else M
     out[name+'_'+tag]=np.trace(op@r)/p
    if id=='T166':out[name+'_pointer1_mass']=np.trace(np.kron(np.eye(4),np.diag([0,1]))@r)
   if id=='G229':
    out[name+'_impurity_flip_mass']=np.trace(np.kron(np.eye(4),np.diag([0,1]))@r)
    if t==0:out['returned_singlet_mass']=np.trace(np.kron(np.outer(SING,SING),I)@r)
   if id=='G230':out[name+'_converted_mass']=r[1,1].real;out[name+'_converted_fraction']=r[1,1].real/p
  return out,fine,visits
