from itertools import permutations,combinations,product
from collections import Counter
def permgraph(p):
 s=(0,)+p+(len(p)+1,)
 n=len(s); t=n-1
 E=[(i,j) for i,j in combinations(range(n),2) if s[i]<s[j] and not any(s[i]<x<s[j] for x in s[i+1:j])]
 leq=lambda i,j:i<=j and s[i]<=s[j]
 adj=[[k for k,(u,v) in enumerate(E) if leq(b,u)] for a,b in E]
 M={}
 def aug(i,V):
  for j in adj[i]:
   if j in V:continue
   V.add(j)
   if j not in M or aug(M[j],V):
    M[j]=i;return 1
  return 0
 w=len(E)-sum(aug(i,set()) for i in range(len(E)))
 ideals=[{0}|{j+1 for j in range(t-1) if (m>>j)&1} for m in range(1<<(t-1))]
 cuts=[[(x,y) for x,y in E if y not in I and x in I] for I in ideals if all(y not in I or x in I for x,y in E)]
 assert w==max(map(len,cuts))
 one=all(len(C)==w for C in cuts)
 # automorphism enumeration
 deg=lambda i:(sum(b==i for a,b in E),sum(a==i for a,b in E))
 aut=[]
 for q in permutations(range(1,t)):
  f=(0,)+q+(t,)
  if all((f[i],f[j]) in E for i,j in E):aut.append(f)
 edgeorb=lambda i,j:min((f[i],f[j]) for f in aut)
 ORB={e:edgeorb(*e) for e in E}
 if len(set(ORB.values()))==len(E):return w,one,w
 # outgoing edges grouped by orbit
 O=[Counter(ORB[i,j] for a,j in E if a==i) for i in range(n)]
 I=[Counter(ORB[i,j] for i,b in E if b==j) for j in range(n)]
 def feasible(w):
  A={}
  def rec(i):
   if i==t:return True
   budget=w if i==0 else sum(A[e]*c for e,c in I[i].items())
   missing=[e for e in O[i] if e not in A]
   def alloc(k,b):
    if k==len(missing):return b==0 and rec(i+1)
    e=missing[k];c=O[i][e]
    for z in range(1,1+b//c):
     A[e]=z
     if alloc(k+1,b-z*c):return True
     del A[e]
    return False
   return alloc(0,budget-sum(c*A[e] for e,c in O[i].items() if e in A))
  return rec(0)
 return w,one,next(x for x in range(w,100) if feasible(x))
if __name__=='__main__':
 D={p:permgraph(p) for p in permutations(range(1,7))}
 print(Counter(a for a,b,c in D.values()))
 print(Counter(a for a,b,c in D.values() if b))
 print(Counter((a,c) for a,b,c in D.values() if a!=c))
 print(Counter(c for a,b,c in D.values()))
 print(max(D.items(),key=lambda pc:pc[1][-1]))
