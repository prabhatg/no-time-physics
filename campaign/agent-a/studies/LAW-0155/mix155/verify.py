from mix import *
import os,subprocess
def check(P,p):
 # g=Z,X,ZX fixed point sets
 assert all(P[q]%p for q in product((0,2),repeat=4))
 for m in [0,1]:
  for x in product([-1,1],repeat=4):
   assert sum(c*(-1)**(m*sum(q)//2+sum(v for v,t in zip(q,x) if t==-1)) for q,c in P.items())%p
 script=[f'ring R={p},(t,x,y,z),dp;poly F; ideal I;']
 for bits in product((0,1),repeat=4):
  poly='+'.join('*'.join([str(c)]+[f'{x}^{(2-i if b else i)}' for b,i,x in zip(bits,q,'txyz')]) for q,c in P.items())
  script+=[f'F={poly}; I=std(ideal(F)+jacob(F)); if (I[1]==1) {{print("yes");}} else {{print("no");}}']
 out=subprocess.run([os.environ.get('SINGULAR','Singular'),'-q'],input='\n'.join(script+['quit;','']),text=True,capture_output=True,check=True)
 assert [s.strip() for s in out.stdout.splitlines() if s.strip() and not s.startswith('//')]==['yes']*16,out.stdout
 print('smooth, free',p,16,48)
def line(v):
 if -1 in v:return []
 return list(box(*[n if n>=0 else -n-2 for n in v]))
def h(v,P):
 A=line(tuple(i-2 for i in v));B=line(v)
 ka=sum(i<=0 for i in v);kb=sum(i<0 for i in v)
 rank=0
 if A and B and ka==kb:
  mat=Matrix([[P.get(tuple((b-a if i>=0 else a-b) for i,a,b in zip(v,x,y)),0) for x in A] for y in B])
  rank=mat.to_DM().rank()
 out=[0]*5
 if A:out[ka-1]+=len(A)-rank
 if B:out[kb]+=len(B)-rank
 return tuple(out)
def cohom(P):
 L=[(-1,0,0,1),(-1,-3,2,2),(0,1,-1,0),(1,1,0,-2),(1,1,-1,-1)]
 sums={'T'+str(i):d for i,d in enumerate(L,1)}
 sums.update({'F'+str(i)+str(j):tuple(a+b for a,b in zip(u,v)) for i,u in enumerate(L,1) for j,v in enumerate(L,1) if i<j})
 sums.update({'S'+str(i)+str(j):tuple(a-b for a,b in zip(u,v)) for i,u in enumerate(L,1) for j,v in enumerate(L,1) if i!=j})
 HH={n:h(v,P) for n,v in sums.items()}
 assert not any(u[0] or u[3] for u in HH.values())
 print('chiral cohom', {n:u[1] for n,u in HH.items() if u[1]})
 print('H2', {n:u[2] for n,u in HH.items() if u[2]})
 return HH
def certify():
 for r in mons:
  p={i:1 for i in {r,dual(r)}}
  M,B=mats(p)
  extra=Matrix([[-2*sum(c*p.get((a,b-1,1,j-l),0) for (a,b,k,l),c in s.items() if k==0) for s in S] for j in [0,2]])
  assert B[0]==B[1]==M[10:,:]+extra
  if (r[0]+r[1])%2==0:assert extra[0,:].is_zero_matrix
  if r[2]!=1:assert extra.is_zero_matrix
 print('all 21 orbit generators verified')
if __name__=='__main__':
 certify()
 for key,p,rank in special():
  print(key);check(p,10007);cohom(p);assert probe(p)==(12,rank)
  print('mix rank',rank)
