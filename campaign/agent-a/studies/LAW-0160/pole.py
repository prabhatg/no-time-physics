"""Double pole on the graph compactification."""
from geometry import v,w
from bench import shape,monad
from itertools import product,combinations
from flint import nmod_poly as pol
from functools import lru_cache
import sympy as sp,sys,json
p=int(sys.argv[1]);side=sys.argv[2]
T,*coords=[pol(row,p) for row in json.load(open(side+str(p)+'.tmp'))]
zero=pol([],p);one=pol([1],p)
def mul(a,b):
 if not a or not b:return zero
 return a*b%T
def inv(f):
 g,h,_=f.xgcd(T)
 assert g==1
 return h%T
def trace(a):return int(mul(a,T.derivative())[T.degree()-1])
def solve(M,r):
 A=[row.copy()+[y] for row,y in zip(M,r)]
 n=len(A);d=one
 for i in range(n):
  t=A[i][i];d=mul(d,t);u=inv(t)
  A[i]=[mul(x,u) for x in A[i]]
  for j in range(n):
   if i!=j:
    h=A[j][i];A[j]=[x-mul(h,y) for x,y in zip(A[j],A[i])]
 return [row[n] for row in A],d
# H_ij coefficients in r,t and u,v. Reduce rv=z tu.
vars=sp.symbols('a b c d m l')
a,b,c,d,m,l=vars
X=[1,0,a];N=[m,1,a*m+b];Y=[1,c,d];V=[0,1,l]
seq=[X+Y,N+V]
def swap(g):return {tuple(sorted((i+3)%6 for i in k)):t for k,t in g.items()}
P=shape(w)
if side=='y':P=swap(P)
def expr(poly):
 H={}
 for M,c0 in poly.items():
  for bits in product(range(2),repeat=len(M)):
   i=sum(b for b,k in zip(bits,M) if k<3)
   j=sum(bits)-i
   H[i,j]=H.get((i,j),0)+c0*sp.prod(seq[u][k] for u,k in zip(bits,M))
 return H
H=expr(P)
g=[sp.expand(H[i,0]) for i in range(4)]+[sp.expand(H[3,j]) for j in (1,2,3)]
gz=[0]+[sp.expand(H[i-1,1]) for i in range(1,4)]+[sp.expand(H[2,j]) for j in (2,3)]+[0]
@lru_cache(None)
def mon(exp):
 if not any(exp):return one
 i=next(i for i,k in enumerate(exp) if k)
 r=list(exp);r[i]-=1
 return mul(coords[i],mon(tuple(r)))
def ev(expr):return sum((mon(e)*int(k) for e,k in sp.Poly(expr,*vars).terms()),zero)
M=[[ev(sp.diff(f,x)) for x in vars] for f in g[:6]]
assert all(not ev(f) for f in g[:6])
velocity,D=solve(M,[-ev(f) for f in gz[:6]])
def rate(f):return sum((mul(ev(sp.diff(f,x)),y) for x,y in zip(vars,velocity)),zero)
def det(A):
 t={0:one}
 for row in A:
  u={}
  for mask,x in t.items():
   for i,y in enumerate(row):
    if mask>>i&1 or not y:continue
    k=mask+(1<<i)
    u[k]=u.get(k,zero)+mul(x,y)*(-1)**((mask>>(i+1)).bit_count())
  t=u
 return t.get(2**len(A)-1,zero)
def detdot(M,delta):
 return sum((det(M[:i]+[row]+M[i+1:]) for i,row in enumerate(delta)),zero)
assert det(M)==D
Md=[[rate(sp.diff(f,x))+ev(sp.diff(h,x)) for x in vars] for f,h in zip(g[:6],gz)]
G=ev(g[-1]);Gd=rate(g[-1]);Dd=detdot(M,Md)
Z=inv(mul(D,G));log=mul(Dd,inv(D))+mul(Gd,inv(G))
print(p,side,'checked six equations, remaining unit, flags',T.degree(),flush=True)
def vmatrix(s):
 vv=v[:]
 for j in range(2,5):vv[j]+=s
 src=monad(vv)
 if side=='y':src=[(swap(i),swap(j)) for i,j in src[3:]+src[:3]]
 A=[];Ad=[]
 for top,bot in src:
  h,k=expr(top),expr(bot)
  A.append([h[0,0],h.get((1,0),0),k.get((0,0),0),k.get((1,0),0),k.get((2,0),0),k.get((2,1),0)])
  Ad.append([0,h.get((0,1),0),0,k.get((0,1),0),k.get((1,1),0),k.get((1,2),0)])
 return A,Ad
def evalvm(s,full):
 A,Ad=vmatrix(s)
 B=[[ev(e) for e in r] for r in A]
 Bd=[[ev(t)+(rate(e) if full else zero) for e,t in zip(r,rd)] for r,rd in zip(A,Ad)]
 return det(B),detdot(B,Bd)
F,Fd=evalvm(0,True)
uu=[evalvm(k,False) for k in [1,0,-1]]
assert all(y==F for y,z in uu)
L=(uu[0][1]-uu[2][1])*pow(2,-1,p)
Q=(uu[0][1]+uu[2][1]-uu[1][1]*2)*pow(2,-1,p)
chars=[(1,0),(0,1),(1,1),(2,1)]
root=next(i for i in range(2,p) if pow(i,3,p)==1)
def form(r,d):
 A={(i,3+(i+d)%3):pow(root,(r*i)%3,p) for i in range(3)}
 return expr(swap(A) if side=='y' else A)
def wr(f,g,i,j):return f[i]*g[j]-f[j]*g[i]
def bez(r,d):
 f,g=form(r,d),form(-r,-d)
 aa,bb,cc,dd=(0,0),(1,0),(0,1),(1,1)
 R=wr(f,g,aa,bb);S=wr(f,g,aa,dd);U=wr(f,g,bb,dd)
 return ([[R,0],[S,U]],[[wr(f,g,aa,cc),S],[0,wr(f,g,cc,dd)]])
def convert(rate):
 return [([[ev(y) for y in row] for row in R],[[rate(e)+ev(t) for e,t in zip(row,q)] for row,q in zip(R,S)]) for R,S in [bez(*c) for c in chars]]
def hidden(TB,tri,t):
 out=[]
 for k in range(2):
  out.append([[sum((TB[n][k][i%2][j%2]*(v[i//2]*v[j//2]) for n,v in zip(tri,[(1,0),(0,1),(1,t)]) if v[i//2]*v[j//2]),zero) for j in range(4)] for i in range(4)])
 return det(out[0]),detdot(*out)
TB=convert(rate)
fin={}
for tri,t in product(combinations(range(4),3),range(1,5)):
 H,Hd=hidden(TB,tri,t)
 j=mul(Z,H)
 fin[tri,t]=[trace(mul(j,Fd-mul(log,F))+mul(Z,mul(F,Hd))),trace(mul(j,L)),trace(mul(j,Q))]

data=json.load(open('lines.json'))[side+str(p)]
T,aa,bb,cc,dd,Jac=[pol(data[k],p) for k in ['F','a','b','c','d','J']]
mon.cache_clear()
coords=[aa,bb,cc,dd,zero,zero]
X[:]=[0,-1,-b];N[:]=[1,0,a];seq[0]=X+Y;seq[1]=N+V
H=expr(P);A=ev(H[3,1]);B=ev(sp.diff(H[3,1],l))
coords[-1]=-mul(A,inv(B));mon.cache_clear()
assert not ev(H[3,1])
G2=ev(H[3,2])
K=inv(mul(mul(B,Jac),mul(G2,G2)))
F=det([[ev(e) for e in row] for row in vmatrix(0)[0]])
TB=convert(lambda _:zero)
for tri,t in fin:
 U=trace(mul(K,mul(F,hidden(TB,tri,t)[0])))
 x,y,z=fin[tri,t]
 print('row',p,side,''.join(map(str,tri)),t,x,U,(x+3*U)%p,(x-3*U)%p,(x-6*U)%p,y,z,flush=True)
