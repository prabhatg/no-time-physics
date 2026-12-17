"""Exact invariant tetraquadric census, in polynomial tangent frames."""
import os, subprocess, sympy as s
from itertools import product,combinations
from ast import literal_eval
from random import Random
from csv import writer
from flint import nmod_mat
from functools import lru_cache
primes=(10009,10039)
allm=list(product(range(3),repeat=4))
even=[m for m in allm if sum(m)%2==m[0]%2==0]
odd=[m for m in allm if sum(m)%2==0 and m[0]%2==1]
assert len(even)==28 and len(odd)==13
lab=lambda m:''.join(map(str,m))
M=s.Matrix([literal_eval(l) for l in open('sign.txt')])
old={m:M[3*m[2]+m[3],3*m[0]+m[1]] for m in allm}
R=Random(162)
sharp={m:(R.choice([-1,1])*R.randint(1,30) if all(i!=1 for i in m) else 0) for m in allm}
def checkrank(A):
 rank=A.rank()
 for p in primes:
  X=nmod_mat([[int(x.p)*pow(int(x.q),-1,p)%p for x in row] for row in A.tolist()],p)
  assert X.rank()==rank
 return rank
def smooth(P):
 assert all(P[m] for m in allm if 1 not in m)
 assert all(m in even for m in allm if P[m])
 for p in primes:
  code=[f'ring R={p},(a,b,c,d),dp; ideal I; poly P;']
  for h in product(range(2),repeat=4):
   poly=[str(v)+''.join(f'*{z}^{2-i if t else i}' for i,t,z in zip(m,h,'abcd')) for m,v in P.items() if v]
   code+=['P='+('+'.join(poly).replace('+-','-'))+';I=std(ideal(P)+jacob(P));print(I[1]);']
  task=subprocess.run([os.environ.get('SINGULAR','Singular'),'-q'],input='\n'.join(code+['quit;'])+'\n',text=True,capture_output=True,check=True)
  ans=[l for l in task.stdout.splitlines() if l and not l.startswith('//')]
  assert ans==['1']*16
  print('Jacobian patch unit tests',p,ans)
def basis(P):
 # coordinate quotient in the d-invariant subspace
 G=s.Matrix([[P[m]]+[(1-i)*P[m] for i in m] for m in even])
 assert checkrank(G)==5
 folds=G.T.rref()[1]
 free=[m for j,m in enumerate(even) if j not in folds]
 assert len(free)==23
 print('even shape representatives',' '.join(map(lab,free)))
 print('odd shape representatives',' '.join(map(lab,odd)))
 return free,G
def characters(m,S):
 return (-1)**sum(x+int(i in S) for i,x in enumerate(m)),(-1)**(m[0]+int(0 in S))
def image(P,S):
 # multiplication H^m(O(-4,...,0)) -> H^m(O(-2,...,2))
 I=[m for m in allm if all(q==0 or j in S for j,q in enumerate(m))]
 J=[m for m in allm if all(q==0 or j not in S for j,q in enumerate(m))]
 A=s.Matrix([[P[tuple(i+j for i,j in zip(a,b))] for a in I] for b in J])
 return I,J,A
def terms(x,b):
 return ' '.join(f'{u}*{lab(m)}' for u,m in zip(x,b) if u)
def species(P,tag,S,d,r,free,G,w,bw):
 sy=''.join('-' if i in S else '+' for i in range(4))
 m=len(S)
 I,J,A=image(P,S)
 cd=lambda t:[i for i,v in enumerate(t) if characters(v,S)[0]==d]
 cc=lambda t,f:[i for i,v in enumerate(t) if characters(v,S)==(d,f)]
 # dimensions of extension and obstruction, separating r signs
 h1=[];h2=[]
 for f in (r,-r):
  Id=cc(I,f);Jd=cc(J,f)
  D=A.extract(Jd,Id)
  k=len(Id)-D.rank();c=len(Jd)-D.rank()
  h1.append(k if m==2 else c if m==1 else 0)
  h2.append(c if m==2 else k if m==3 else 0)
 assert all(characters(I[j],S)==characters(J[i],S) for i,j in product(range(len(J)),range(len(I))) if A[i,j])
 if not h1[0]:
  w.writerow([tag,sy,d,r,*h1,*h2,'absent','-','-','-'])
  return []
 if m!=2:
  assert m==1 and sum(h2)==0
  w.writerow([tag,sy,d,r,*h1,*h2,'unstable in ambient cone',0,0,36])
  return []
 Is=cc(I,r);Js=cd(J)
 Adeck=A.extract(Js,cd(I))
 E=A.extract(Js,Is).nullspace();U=s.Matrix.hstack(*Adeck.T.nullspace())
 assert len(E)==h1[0] and U.cols==sum(h2)
 assert h2[0]==0 # invariant H2 vanishes -> parity guarantees no loss to unfiltered quotient
 # all e have same obstruction rank since full d-equivariant delta maps are available
 w.writerow([tag,sy,d,r,*h1,*h2,'extension',h2[0],h2[1],36-sum(h2)])
 R=[]
 for no,e in enumerate(E):
  def entry(m):
   a=tuple(i if j in S else 0 for j,i in enumerate(m))
   b=tuple(i if j not in S else 0 for j,i in enumerate(m))
   if I.index(a) in Is and J.index(b) in Js:return U[Js.index(J.index(b)),:].T*e[Is.index(I.index(a))]
   return s.zeros(U.cols,1)
  evenmap=s.Matrix.hstack(*map(entry,even))
  assert (evenmap*G).is_zero_matrix and evenmap.is_zero_matrix
  O=s.Matrix.hstack(*map(entry,odd))
  assert checkrank(O)==U.cols
  N=s.Matrix.hstack(*O.nullspace())
  assert (O*N).is_zero_matrix and checkrank(N)==13-U.cols
  key=[tag,sy,d,r,no]
  bw.writerow(key+['extension',terms(e,[I[j] for j in Is])])
  for v in O.tolist():bw.writerow(key+['odd covector',terms(v,odd)])
  for v in N.T.tolist():bw.writerow(key+['odd null',terms(v,odd)])
  if tag=='old' and sy=='--++' and d==-1 and no==0:
   target=O[:,[odd.index(m) for m in ((1,0,0,1),(1,0,1,0))]]
   print('LAW-0160 mixed matrix',target,'det',target.det())
   assert target.det()==s.Rational(10,17)
   print('original odd null basis')
   for v in N.T.tolist():print(terms(v,odd))
  R.extend(O.tolist())
 return R
with open('census.csv','w',newline='') as f,open('basis.csv','w',newline='') as g:
 w=writer(f,lineterminator='\n');bw=writer(g,lineterminator='\n')
 w.writerow('shape L d r h1even h1odd h2even h2odd status rankEven rankOdd nullShape'.split())
 bw.writerow('shape L d r extensionID kind polynomial'.split())
 for tag,P in [('old',old),('sharp',sharp)]:
  print('shape',tag,'nonzero',[(lab(k),v) for k,v in P.items() if v])
  smooth(P);free,G=basis(P)
  Q=[]
  for bits in product(range(2),repeat=4):
   S=[i for i,j in enumerate(bits) if j]
   for d,r in product([1,-1],repeat=2):
    if tag=="sharp" and not (len(S)==2 and 0 in S and r==1):continue
    Q+=species(P,tag,S,d,r,free,G,w,bw)
  H=s.Matrix(Q)
  print('aggregate odd span',checkrank(H),'null basis',[terms(v,odd) for v in H.nullspace()])
  assert H.rank()==(12 if tag=='old' else 13)
  if tag=='old':
   from math import lcm,gcd
   v=H.nullspace()[0]
   v=v*lcm(*(int(k.q) for k in v))
   assert H*v==s.zeros(H.rows,1) and gcd(*map(int,v))==1
   bw.writerow([tag,'ALL','*','*','*','common odd null',terms(v,odd)])
   print('common primitive vector',list(v))
   print('aggregate minor',H[:12,list(H[:12,:].rref()[1])].det())
  print('independent rows' ,H.T.rref()[1])
