from panel import rows,group,rt,L,A,spatial
def prob(n,p):
 x=(1-p)**n
 q=p/(1-p)
 yield x
 for i in range(n):
  x=x*q*(n-i)/(i+1)
  yield x
def cdf(n,p):
 y=[A(0)]
 for x in prob(n,p):y.append(y[-1]+x)
 assert y[-1].contains(1)
 return y
def floor(u):
 j=int(u.floor().unique_fmpz())
 assert j<u<j+1
 return j
def window(C,lo,hi):
 return C[floor(hi)+1]-C[floor(lo)+1]
def G(x):
 return (1+x.cos())/2
X=A(2).log()/(3000*A('.00011638'))
P,R=G(X),G(X/rt)
Q=(1+spatial(L))/2
lo,hi=[(1+spatial(L*v))/2 for v in [A('1.1'),A('.9')]]
def one(s,w,k):
 T=B=A(0)
 if k:B=window(cdf(k,Q),lo*k,hi*k)
 if s and w:
  C=cdf(w,R)
  for i,p in enumerate(prob(s,P)):
   if i==s:continue
   x=(A(i*2)/s-1).acos()/rt
   T+=p*window(C,w*G(A('1.1')*x),w*G(A('.9')*x))
 return T,B,T*B
def challenge(groups):
 for P in zip(*groups):
  C=[A(1)]
  for p in P:
   C=[a*(1-p)+b*p for a,b in zip(C+[0],[0]+C)]
  assert sum(C).contains(1)
  yield sum(C[29:])
def run():
 for m in (199,150):
  groups=[]
  for q in rows('echo.csv'):
   if q['window'] and group(q)=='b64' and q['mass']==m:
    n=(q['s'],q['w'],q['positive']+q['negative'])
    v=one(*n)
    print(m,q['key'],*n,*[x.str(12) for x in v])
    groups.append(v)
  assert len(groups)==32
  print('conditional 29/32 T L both',m,*[x.str(13) for x in challenge(groups)])
if __name__=="__main__":run()
