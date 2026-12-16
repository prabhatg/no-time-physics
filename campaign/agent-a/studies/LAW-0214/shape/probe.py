from mean import *
import mpmath as mp
mp.mp.dps=75
def atoms(m,end,o=0):
 z=[(A(i)+A(o))/(m+A(o))*A(end) for i in range(1,m+1)]
 r=[]
 for i,x in enumerate(z):
  a=A(1)
  for j,y in enumerate(z):
   if i!=j:a*=y-x
  r.append(1/a)
 return z,r
def attempt(m,end,o=0):
 z,r=atoms(m,end,o)
 X=[1/F(x) for x in z]
 W=[(1-f)/x*g for x,g,f in zip(z,r,X)]
 moments=[sum(w*(-x)**i for x,w in zip(z,W))+(i==m) for i in range(m+1)]
 moments2=[mp.mpf(t.mid().str(74,radius=False)) for t in moments]
 ret=[]
 for s in range(2):
  n=(m-s)//2+1
  H=mp.matrix([[moments2[i+j+s] for i in range(n)] for j in range(n)])
  # LDL Schur pivot.
  try:
   vec=mp.lu_solve(H,[0]*(n-1)+[1])
  except:continue
  if vec[n-1]>0:continue
  # rational direction
  v=[int(mp.nint(k/max(abs(y) for y in vec)*10**30)) for k in vec]
  a=sum(moments[i+j+s]*v[i]*v[j] for i in range(n) for j in range(n))
  W2=[g*(-x)**s*sum(w*(-x)**j for j,w in enumerate(v))**2/x for x,g in zip(z,r)]
  b=sum(w*(1-f) for f,w in zip(X,W2)) + (v[-1]**2 if m==2*n+s-2 else 0)
  assert b.overlaps(a)
  if b<0:ret.append((-b/sum(map(abs,W2)),s,v))
 return ret
if __name__=='__main__':
 for end in ['1','.1','.25','.5','2','4','8','16','32']:
  print(end)
  for m in range(2,17):
   for d,s,v in attempt(m,end):print(m,s,d.str(5))
