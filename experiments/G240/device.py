import numpy as np
from functools import lru_cache
I=np.eye(2,dtype=complex);X=I[::-1].copy();Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.]);H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
A=X+1j*Y;B=Z-1j*Y;SING=np.array([0,1,-1,0])/np.sqrt(2);SWAP=np.eye(4)[[0,2,1,3]]
GRAPHS={'four_paths':2,'six_paths':3}
def signed(v):return (v+2)%5-2
def rot(M,t):return np.cos(t/2)*I-1j*np.sin(t/2)*M
def variants(id):return {'T175':['locked','susceptible'],'T176':['blind','dimer_Z','dimer_X'],'G238':['work_out','heat_out','lean'],'G239':['active','commuting','bypass'],'G240':['matter','vacuum']}[id]
def initial(id):
 if id[0]=='T':return np.kron(H[:,0],I[:,0])
 if id=='G239':return np.kron(SING,I[:,0])
 return I[:,0] if id=='G240' else np.ones(1)
def bank(id,var):
 if id=='G238':return ([3],12) if var=='lean' else ([9],22)
 return ([6,7,8,9,10],22)
@lru_cache(None)
def geometry(graph):
 n=GRAPHS[graph];arcs=[]
 for a in (0,1):arcs.append((0,1+a,(1,2)[a]))
 for a in (0,1):
  for b in range(n):arcs.append((1+a,3+b,1+(2*a+b)%3))
 for b in range(n):arcs.append((3+b,0,(2,1,3)[b]))
 arcs.extend([(0,3+n,1),(3+n,0,2)])
 return arcs
def path(n,a,b):return (a,2+a*n+b,2+2*n+b)
@lru_cache(None)
def source(graph):
 n=GRAPHS[graph];L=len(geometry(graph));routes=[]
 for a in (0,1):
  for b in range(n):
   z=np.zeros(L,int);z[list(path(n,a,b))]=1;routes.append(z)
 base=[2*routes[0],2*routes[-1],-2*routes[1],2*routes[0]-2*routes[-1],np.zeros(L,int)]
 masks=[np.zeros(L,int),*routes]
 return sorted({tuple(map(int,signed(v+p))) for v in base for p in masks})
def energy(graph,E):return sum(v*v*y[2] for v,y in zip(E,geometry(graph)))
@lru_cache(maxsize=45000)
def gate(id,rank,a,b,w,e,q,th,k,c,d,h,s,zeta,var):
 f=signed(e-1);wrap=e==-2 and f==2;yd=d+h*(q>=6)+s*max(0,q-6)+zeta*(q==8)
 phase=np.exp(-1j*w*(k*(e*e+f*f)/2+c*(max(abs(e),abs(f))==2)+yd*wrap))
 if id[0]=='T':
  u=th*(.17+.21*abs(f))*(1+.22*w)
  return phase*np.kron(np.diag([1,np.exp(1j*u)]),rot(X,2*u*(1+.62*(var=='susceptible' and wrap)))),[]
 if id=='G238':return np.array([[phase]]),[]
 if id=='G239':
  ax=X if var=='commuting' or rank%2==0 else Z;t=(.88 if rank%2==0 else .73)*th
  sw=.49*th if var!='bypass' and rank==1 and a==1 else 0.
  return phase*np.kron(I,np.kron(rot(ax,t),I)@(np.cos(sw)*np.eye(4)-1j*np.sin(sw)*SWAP)),[]
 v=rot(.78*X+np.sqrt(1-.78**2)*Z,.41*th)
 if var=='matter' and w>=2:v=rot(Z,.47*th*(1+abs(f)))@v
 p=(I+X)/2;t,r=np.exp(-np.array([.035,.14])/2)
 return phase*(t*p+r*(I-p))@v,[np.sqrt(1-t*t)*p@v,np.sqrt(1-r*r)*(I-p)@v]
@lru_cache(None)
def reset(id,var):
 # Finite 1-gap weight, 4 independent heat cells, and retained 1-gap latch.
 n=len(initial(id));one=np.eye(n)
 if id=='T176' and var!='blind':
  U=I if var=='dimer_Z' else H;v=np.array([.15,.75])
  def f(x):return np.kron(I,U@np.diag(np.sqrt(x))@U.conj().T)
  return f(v),f(.90-v),np.sqrt(.1)*one
 w=.20 if var=='heat_out' else .70
 return np.sqrt(w)*one,np.sqrt(.9-w)*one,np.sqrt(.1)*one
class Record:
 def __init__(self,id,var,g):self.id=id;self.var=var;self.g=g;self.amps={};self.visits={}
 def add(self,where,key,v):
  db=self.amps if where=='end' else self.visits;db[key]=db.get(key,0.)+v
 def output(self):
  id=self.id;n=len(initial(id));rho={k:np.zeros((n,n),complex) for k in ('home','side','work','heat')};m={};ac=np.zeros(7);fine=[]
  for (tag,idx,step,E,q,total),v in sorted(self.amps.items()):
   p=np.vdot(v,v).real;e=energy(self.g,E);work=int(tag=='work');heat=int(tag=='heat');latch=int(tag=='retained')
   assert 0<=q<=bank(id,self.var)[1] and q+e+2*(work+heat+latch)==total
   m[tag]=m.get(tag,0.)+p
   if tag in ('work','heat','retained','side'):
    r=np.outer(v,v.conj());rho['side' if tag=='side' else 'home']+=r
    if tag in ('work','heat'):rho[tag]+=r
   ac+=p*np.array([q/2,e/2,work,heat,latch,total/2,(total-bank(id,self.var)[0][0])/2 if id=='G238' else 0])
   fine.append((tag,idx,step,','.join(map(str,E)),q/2,e/2,work,heat,latch,total/2,p))
  visits=[(*key[:2],','.join(map(str,key[2])),key[3]/2,key[4]/2,np.vdot(v,v).real) for key,v in sorted(self.visits.items())]
  obs={w:m.get(w,0.) for w in ('blocked','timeout','side','work','heat','retained')}
  obs['home']=obs['work']+obs['heat']+obs['retained']
  obs['missed_visits']=sum(r[-1] for r in visits if r[0]=='miss')
  obs['incident_visits']=sum(r[-1] for r in visits if r[0]=='incident')
  if id=='G238':
   for name,v in zip('bank field work_export heat_export latch initial_total initial_field'.split(),ac):obs[name]=v
   obs['field_work']=ac[1]-ac[-1];obs['bank_supply']=bank(id,self.var)[0][0]/2-ac[0]
  if id=='G240':obs.update({w:m.get(w,0.) for w in ('lost_plus','lost_minus')})
  for tag in (('home','side','work','heat') if id=='T176' else ('home','side')):
   r=rho[tag];p=np.trace(r).real;assert p>1e-9
   if id[0]=='T':
    for key,op in [('A',np.kron(A,I)),('B',np.kron(I,B)),('exchange',np.kron(A.conj().T,B))]:obs[tag+'_'+key]=np.trace(op@r)/p
   if id=='G239':
    obs[tag+'_flip']=np.trace(np.kron(np.eye(4),np.diag([0,1]))@r)
    if tag=='home':obs['home_singlet']=np.trace(np.kron(np.outer(SING,SING),I)@r)
   if id=='G240':obs[tag+'_converted_mass']=r[1,1].real;obs[tag+'_converted_fraction']=r[1,1].real/p
  return obs,fine,visits
