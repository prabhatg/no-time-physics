from probe import *
from mean import coef
ctx.prec=960
coeff[:]=[coef(j) for j in range(2,162)]
mp.mp.dps=200
def matrix(z,s=0):
 m=len(z)
 X=[1/F(x) for x in z]
 r=[]
 for i,x in enumerate(z):
  a=A(1)
  for j,y in enumerate(z):
   if i!=j:a*=y-x
  r.append(1/a)
 W=[(1-f)/x*g for x,g,f in zip(z,r,X)]
 moments=[sum(w*(-x)**i for x,w in zip(z,W))+(i==m) for i in range(m+1)]
 absmo=[sum(abs(w/x)*(-x)**i for x,w in zip(z,r))*(-1)**s for i in range(m+1)]
 n=(m-s)//2+1
 def mat(mm):
  a=[mp.mpf(x.mid().str(180,radius=False)) for x in mm]
  return mp.matrix([[a[i+j+s] for i in range(n)] for j in range(n)])
 H=mat(moments)
 L=mp.cholesky(mat(absmo))**-1
 E,V=mp.eigsy(L*H*L.T)
 vec=L.T*V[:,0]
 v=[int(mp.nint(k/max(abs(y) for y in vec)*10**66)) for k in vec]
 W2=[g*(-x)**s*sum(w*(-x)**j for j,w in enumerate(v))**2/x for x,g in zip(z,r)]
 b=sum(w*(1-f) for f,w in zip(X,W2)) + (v[-1]**2 if m==2*n+s-2 else 0)
 return -b/sum(map(abs,W2)),v
if __name__=='__main__':
 for end,N in [('.098',[20,24,28,32,36,40,44,48]),('1',[6,8,10,12,14]),('4',[4,6,8]),('16',[2,4,6]),('32',[2,4,6])]:
  for n in N:
   z,_=atoms(n,end)
   d,v=matrix(z)
   print(end,n,d.str(9))
