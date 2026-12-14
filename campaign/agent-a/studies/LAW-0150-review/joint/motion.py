from order4 import *
from functools import lru_cache
def ex(M):return M.applyfunc(s.expand)
xi,eta,jj,kk=w[1],w[3],w[6],w[7]
normal=s.Symbol('n')
sh1=s.Matrix([0,xi,0,eta,0,0,jj,kk,0])
sh2=s.Matrix([*second,0])
W,r,k=X[11],X[12],X[14]
dirs=[X[0],X[6],X[8],W,r,k,x,v,y]
U=a.jacobian(dirs)
def combo(z):
 t=z.copy()
 t[9]+=z[11];t[10]+=z[8];t[21]-=3*z[24]
 return t
@lru_cache(None)
def table(n):
 rows=[]
 for l in open(f'A{n}.dat'):
  i,*m,c=map(int,l.split())
  rows.append((i,tuple(m),s.Rational(c,12**n)))
 return rows
def res(d,*terms,sh=(sh1,sh2)):
 V=[combo(t).col_join(sh[i] if i<len(sh) else s.zeros(9,1)) for i,t in enumerate([a,*terms])]
 @lru_cache(None)
 def val(m,o):
  if not m:return int(o==0)
  return sum(V[i][m[-1]]*val(m[:-1],o-i) for i in range(min(o+1,len(V))) if V[i][m[-1]])
 acc=[[] for _ in range(26)]
 for n1 in range(3,d+1):
  for i,m,t in table(n1):
   z=val(m,d-n1)
   if z:acc[i].append(t*z)
 q=s.Matrix([s.Add(*row) for row in acc])
 for l in open('mixed.dat'):
  t,i,k,_,idx,c=map(int,l.split())
  if t==0 and d>=5 and d-5<len(V):
   q[idx]+=normal*s.Rational(c,144)*[a,*terms][d-5][k]
 return ex(q)
bm=ex(bmove.xreplace({beta:0}))
zero(res(3))
zero(res(4,bm)-rhs.subs(beta,0)+J*bm)
print('VERIFIED orders three and four',flush=True)
q5=res(5,bm,s.zeros(26,1))
proj5=ex(K.T*q5)
show('fifth',proj5)
assert s.expand(3*proj5[13]+proj5[14]-xi**2*x*x*y/6)==0
p5=proj5.subs(xi,0)
# free variables on fifth locus
S,B,N,H=s.symbols('S B N H')
flat=s.symbols('f0:9')
params=[S,B,N,H,*flat]
sol5={xi:0,**s.solve([p5[4],p5[13]],(u[4],u[13]),dict=True)[0]}
pchange=dict(zip([u[i] for i in (0,1,2,3,5,6,7,8,9,10,11,12,14)],[flat[0],(S+B)/2,(S-B)/2,flat[1],-flat[2],flat[3],flat[4],flat[5],flat[6],H,flat[7],N,flat[8]]))
def sub5(v):return ex(v.xreplace(sol5).xreplace(pchange))
zero(sub5(proj5))
b=sub5(bm)
D=b.jacobian(params)
Q=sub5(q5)
c=ex(L*Q)
zero(J*c-Q)
dbK=sub5(q5.jacobian(u))
zero(D.T*dbK)
zero(U.T*dbK)
P=ex(K.T*dbK)
assert P==P.T and P[4,13]==2*x*x*y and not P[4,4] and not P[13,13]
show('b on fifth locus',b)
print('VERIFIED fifth solution and tangent identities',flush=True)
sh=(sh1.subs(xi,0),sh2,s.zeros(9,1),s.Matrix([0]*8+[normal]))
