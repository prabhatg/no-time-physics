"""All-degree selection by min-cost flow. Use every family copy."""
from itertools import combinations,permutations,product
from collections import Counter
from functools import cache
import csv
from extract import writer
I='12345'
pairs=tuple(''.join(k) for k in combinations(I,2))
perm=list(permutations(range(3)))
def rank(M):return max(sum(M[i][j] for i,j in enumerate(p)) for p in perm)
def text(M):return '/'.join(''.join(str(int(v)) for v in r) for r in M)
@cache
def net(left,right=''):
 k,r=divmod(len(left)-len(right),5)
 assert not r
 return tuple(left.count(i)-right.count(i)-k for i in I)
def subsets(s):
 for n in range(len(s)+1):yield from combinations(s,n)
INF=99
@cache
def dist(s):
 d={(i,j):0 if i==j else 1 if j+i in s else INF for i in I for j in I}
 for k,i,j in product(I,repeat=3):d[i,j]=min(d[i,j],d[i,k]+d[k,j])
 return d
queries={}
@cache
def cost(s,q):
 d=dist(s)
 a=''.join(i*n for i,n in zip(I,q))
 b=''.join(i*(-n) for i,n in zip(I,q))
 assert len(a)==len(b)
 c=min(INF,min(sum(d[i,j] for i,j in zip(a,p)) for p in permutations(b)))
 queries[s,q]=c
 return c
def mask(A,B,f):return [[f(i,j) for j in B] for i in A]
def matrix(T,F,H,S):
 def up(a,b):return any(cost(S,net(a+b,h))<INF for h in H)
 def down(a,b):return any(cost(S,net(a+b+h))<INF for h in H)
 return mask(T,T,up),mask(T,F,down)
def disp(k):return 'inf' if k==INF else str(k)
@cache
def score(T,F,H,S,preferred):
 U,D=matrix(T,F,H,S)
 ur,dr=rank(U),rank(D)
 by={h:tuple(rank(m) for m in matrix(T,F,[h],S)) for h in H}
 common=[h for h in H if by[h]==(3,3)]
 mu=mask(H,H,lambda u,d:cost(S,net(d,u))<INF)
 assert all(mu[i][i] for i in range(len(H)))
 b=min(cost(S,net(t+f+g)) for t,f,g in product(T,F,F))
 b2=min(cost(S,net(t+f+g)) for t in T for f,g in combinations(F,2))
 c=min(cost(S,net(a+b+c+f)) for a,b,c,f in product(T,T,T,F))
 c2=min(cost(S,net(T[i]+T[j]+T[k]+f)) for i,j,k in product(range(3),repeat=3) if len({i,j,k})>1 for f in F)
 def gate(b,c):return ('a_up' if ur<3 else 'a_down' if dr<3 else 'b' if b<INF else 'c' if c==0 else 'd' if not common else 'PASS')
 pu,pd=preferred
 selected=int(by[pu][0]==by[pd][1]==3 and cost(S,net(pu,pd))<INF)
 return (gate(b,c),gate(0 if b==0 else INF,c),gate(b2,c2),ur,dr,text(U),text(D),disp(b),disp(c),disp(b2),disp(c2),text(mu),' '.join(common) or '-',selected,' '.join(h+':'+str(a)+str(d) for h,(a,d) in by.items()))
def main():
 w=writer('completions.csv','row model S first bareB distinct up down upMask downMask TFF TTTF TFFdistinct TTTFdistinct mu common preferredWorks ranksByH')
 a=writer('models.csv','row model status first possibleFirst maxUp maxDown minTFF minTTTF upperFirst anyVEV barePossible')
 v=writer('survivors.csv','row model S common')
 c=Counter();u=Counter();vec=Counter();b=Counter();near=[];dd=Counter()
 for row in csv.DictReader(open('charges.csv')):
  i,code=row['row'],row['model']
  if not row['T']:
   a.writerow([i,code,'REFUTED' if row['source']=='nonSM' else 'UNRESOLVED',row['source']]+['']*8)
   continue
  T,F,H,S,O,p=[tuple(row[k].split()) for k in ('T','F','H','S','uncertain','preferred')]
  outcomes=set();bare=set();sensitivity=set()
  for extra in subsets(O):
   s=tuple(sorted(S+extra))
   f=score(T,F,H,s,p)
   w.writerow([i,code,' '.join(s),*f])
   outcomes.add(f[0]);bare.add(f[1]);sensitivity.add(f[2])
   if f[0]=='PASS':v.writerow([i,code,' '.join(s),f[12]])
  can=False
  if f[3]==f[4]==3:
   for small in subsets(s):
    U,D=matrix(T,F,H,small)
    if rank(U)==rank(D)==3 and score(T,F,H,small,p)[0]=='PASS':
     can=True;break
  key=lambda g:'|'.join(sorted(g))
  a.writerow([i,code,'VERIFIED' if len(outcomes)==1 else 'UNRESOLVED',key(outcomes) if len(outcomes)==1 else 'varies',key(outcomes),f[3],f[4],f[7],f[8],f[0],int(can),key(bare)])
  c[key(outcomes)]+=1;u[f[0]]+=1;vec[can]+=1;b['PASS' in bare]+=1;dd['PASS' in sensitivity]+=1
  if f[0] in ('c','d','PASS'):near.append((i,code,f))
 for name,x in [('all completions grouped',c),('all listed granted',u),('any VEV subset',vec),('bare-only b possible',b),('distinct sensitivity',dd)]:print(name,sorted(x.items()))
 print('past b granting every listed arrow',near[:12],len(near))
 print('distinct charge decisions including optional subsets',len(queries))
if __name__=='__main__':main()
