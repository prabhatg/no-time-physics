"""Equivariant E1 and exact ranks for all symbolic singlet pairs."""
from paths import *
import json,random,sympy as sp
G,V=json.load(open('actions.json'))
def sign(n):return (-1)**(n%2)
def inv(p):return sum(a>b for a,b in it.combinations(p,2))
def rep(B,X,K):
 ix={b:i for i,b in enumerate(B)}
 M=sp.zeros(len(B))
 for j,(J,e) in enumerate(B):
  s=sum(t for t,k in zip(e,X) if k<0)
  # Cech top simplex orientation on negative factors
  s+=inv([abs(k) for k,t in zip(X,e) if t<0])
  u=[0]*len(e)
  for t,k in zip(e,X):u[abs(k)-1]=t
  f=[abs(K[i])-1 for i in J]
  s+=inv(f)+sum(K[i]<0 for i in J)
  M[ix[tuple(sorted(f)),tuple(u)],j]=sign(s)
 assert M*M==sp.eye(len(B))
 return M
def basis(d,n):
 if d<0:
  if d<=-n:yield from (tuple(-1-v for v in u) for u in basis(-n-d,n))
 elif n==1:yield (d,)
 else:
  for i in range(d+1):
   for w in basis(d-i,n-1):yield (i,)+w
def mon(d,D):
 for u in it.product(*(basis(v,n) for v,n in zip(d,D))):yield sum(u,())
def projector(B,X,K,char):
 p=sp.eye(len(B))
 for x,k,c in zip(X,K,char,strict=True):
  p=p*(sp.eye(len(B))+sign(int(c))*rep(B,x,k))/2
 assert p*p==p
 return p
def page(geom,v):
 Q=geom['Q'];D=list(map(sum,Q))
 groups=co.defaultdict(list)
 for J in allsets(range(len(Q[0]))):
  d=[a-sum(col[j] for j in J) for col,a in zip(Q,v)]
  q=sum(n-1 for z,n in zip(d,D) if z<0)
  for e in mon(d,D):groups[len(J),q].append((J,e))
 assert all((m-d,q-d+1) not in groups for m,q in groups for d in range(2,m+1))
 return groups
@cache
def polynomials(key,seed):
 X,K,Q=map(G[key].get,('X','K','Q'))
 rnd=random.Random(seed)
 B=[((i,),e) for i,q in enumerate(zip(*Q)) for e in mon(q,list(map(sum,Q)))]
 p=projector(B,X,K,'0'*len(X))
 vals=p*sp.Matrix([rnd.randint(-200,200) for b in B])*2**len(X)
 for x,k in zip(X,K):assert rep(B,x,k)*vals==vals
 L=co.defaultdict(list)
 for ((i,),e),a in zip(B,vals):
  if a:L[i].append((e,a))
 return L
def diff(src,tgt,L):
 M=sp.zeros(len(tgt),len(src));ix={b:i for i,b in enumerate(tgt)}
 for j,(J,e) in enumerate(src):
  for b,r in enumerate(J):
   for u,v in L[r]:
    key=(J[:b]+J[b+1:],tuple(a+t for a,t in zip(e,u)))
    if key in ix:M[ix[key],j]+=sign(b)*v
 return M
@cache
def calc(k,v,char,seed):
 geo=G[k];X,K=map(geo.get,('X','K'))
 groups=page(geo,v)
 L=polynomials(k,seed)
 P={d:projector(B,X,K,char) for d,B in groups.items()}
 h=co.Counter();dims={};cert=[]
 for (m,q),p in P.items():
  dims[m,q]=int(p.trace());h[q-m]+=dims[m,q]
 for (m,q),B in groups.items():
  if (m-1,q) not in groups:continue
  M=diff(B,groups[m-1,q],L)
  W=M*P[m,q]
  assert P[m-1,q]*M==W
  rank=W.rank();a=dims[m,q];b=dims[m-1,q]
  cert.append('%s,%s=%s>%s@%s'%(m,q,a,b,rank))
  h[q-m]-=rank;h[q-m+1]-=rank
  assert rank==min(a,b), (k,v,char,cert)
 assert h[0]==h[3]==0
 return h[1],h[2],' '.join(cert),' '.join('%s,%s=%s'%(m,q,d) for (m,q),d in dims.items())
def main():
 w=write('singlets','row model pattern formalCharacter testedEdge h1 h1Reverse E1 d1 genericActive genericUp genericDown genericR genericR1 genericR2 genericR3 genericU genericD firstGeneric')
 c=co.Counter()
 for r,a in zip(read('rows'),read('inputs'),strict=True):
  assert r['row']==a['row']
  i,m,n,num=r['model'].split('.')
  k=i+'.'+n
  T,F,H,S,O=[tuple(r[y].split()) for y in ('T','F','H','definite','formal')]
  g=r['pattern'];char=a['formalCharacter']
  e=h1=h2=cert=dims='-'
  if O:
   entry=V[g+'.'+i];e=entry['arrow'];v=tuple(entry['degree'])
   assert O==(e,e[::-1])
   h1,h2,cert,dims=calc(k,v,char,153)
   assert (h1,h2,cert,dims)==calc(k,v,char,15307)
   S+=tuple(x for x,h in zip(O,[h1,h2]) if h)
   c['symbolic',h1,h2]+=1
  S=tuple(sorted(S))
  d={u:flows(S,q) for u,q in targets(T,F,H[0])}
  z=active(d,S);up,down,repl,b=state(z)
  assert up<3 or (down==3 and repl and b)
  c['ranks',up,down]+=1
  w([r['row'],r['model'],g,char,e,h1,h2,dims,cert,' '.join(S),up,down,repl,*(mono(z['R'+str(j+1)]) for j in A),fmt(z,'U'),fmt(z,'D'),'up' if up<3 else 'replacement'])
 print('VERIFIED generic E1 maps at two exact integer specializations',calc.cache_info())
 print(sorted(c.items()))
if __name__=='__main__':main()
