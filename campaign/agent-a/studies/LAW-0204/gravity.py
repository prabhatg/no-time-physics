from math import factorial
from fractions import Fraction as F
from flint import arb as A,acb as C,ctx
ctx.prec=180
S=[64,0,84,0,2];D=[0,64,0,11,0]
m=[F(2)**i for i in range(-1,4)]
B=8*A(2).log()/3
M=(B/(2*A.pi())).sqrt()
def coefficient(n):
 b=F(factorial(n)**2,factorial(2*n+1))
 return (-1)**n*b*sum((s+d*(2*n+1))*x**(1-n) for s,d,x in zip(S,D,m))/(n*(n-1)*(2*n+3))
a=[A(str(coefficient(n))) for n in range(2,100)]
def R(q):
 assert q>0 and q<=1
 v=A(0)
 for x in reversed(a[:-1]):v=x+q*v
 return (v+A(0,abs(a[-1])*q**(len(a)-1)))*q*q/B
def direct(q):
 def kernel(z,analytic):
  w=q*z*(1-z);u=(1-2*z)**2
  ans=C(0)
  for s,d,x in zip(S,D,m):
   x=A(str(x))
   if not (x+w).real>0:return C('nan')
   ans+=(s*u+d*(1-2*u))*((x+w)*(1+w/x).log()-w)
  return ans
 val=C.integral(kernel,0,1,abs_tol=1e-32,rel_tol=1e-32)
 assert val.imag.contains(0)
 return val.real/B
def pair(k):return R(4*k*k)-4*R(k*k)
def ticks(v,p=12):
 n=int((v*10**p).floor().unique_fmpz())
 return f'{n//10**p}.{n%10**p:0{p}}'
def root(fn,target):
 lo,hi=0,5*10**14
 while hi-lo>1:
  mid=(lo+hi)//2
  w=fn(A(mid)/10**15)
  if w<target:lo=mid
  else:assert w>target; hi=mid
 a=A(lo)/10**15;b=A(hi)/10**15
 assert fn(a)<target<fn(b)
 return a.union(b)
if __name__=='__main__':
 print('lower decimal ticks, mass',ticks(M),'log magnitude',F(sum(S)+3*sum(D),30),'IR k^4 coefficient',ticks(12*a[0]/B))
 for i in [16,8,4,2,1]:
  k=1/A(i);q=k*k
  g=direct(4*q)-4*direct(q)
  if i!=1:assert pair(k).overlaps(g)
  print('1/'+str(i),ticks(g,14),'best shear error',ticks(g/5))
  if i==2:
   assert abs(g-A('.443923313482'))<A('5e-13')
   print('at half need A0 multiplier >=',ticks(g*20))
 for label,f,t in [('minimax lower',pair,5),('literal difference',pair,1),('single zero slope',lambda k:R(k*k),1)]:
  k=root(f,A(t)/100)
  print(label,ticks(k),'Planck',ticks(k/M),'upper wave (if paired)',ticks(2*k/M))
  if t==5:
   q=k*k
   print('negative common slope magnitude',ticks((R(q)+R(4*q))/(5*q)))
   for n,d in [(0,1),(1,0)]:
    # Maximum extra multiplicity at k=1/4 for a single mass-one cut
    orig=a[:];ss,dd=S,D;S=[0,n];D=[0,d]
    a[:]=[A(str(coefficient(j))) for j in range(2,100)]
    extra=pair(A(1)/4)
    a[:]=orig;S,D=ss,dd
    room=(A('.05')-pair(A(1)/4))/extra
    print('extra unit mass (S,D)',n,d,'limit',ticks(room,8))
