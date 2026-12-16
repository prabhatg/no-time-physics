from flint import acb as c,arb as r,acb_mat as M,ctx
from wave import factor
def check(y):
 for z in y.entries() if isinstance(y,M) else [c(y)]:
  assert z.contains(0) and abs(z)<r('1e-39'),z
def tick(x):
 x=c(x)
 check(x.imag)
 return int((x.real*10**10).floor().unique_fmpz())
def state(k,P,L):
 x,z=(r(0),k) if L else (k,r(0))
 E=(1+k*k).sqrt()
 # boost rest u of length sqrt(2E) to a common P+
 b=(P/(2*E)).sqrt()
 a=(b+1/b)/2;d=(b-1/b)/2
 def line(s):
  u=(E+1).sqrt();v=s*c(z,x)/u
  plus=(E+s*z)*P/(2*E)
  return (a*u+d*v,d*u+a*v),plus,(1+x*x)/plus,s*x
 return E,line(1),line(-1)
def current(i,j):
 (a,b),p,m,x=i
 (h,k),q,n,y=j
 h=h.conjugate();k=k.conjugate()
 plus=(h+k)*(a+b);minus=(h-k)*(a-b)
 t=c(0,1)*(k*a-h*b)
 check((p-q)*minus+(m-n)*plus-2*(x-y)*t)
 return p-q,m-n,x-y,plus,minus,t
def kernel(i,j,avg):
 E,a,b=i;F,h,k=j
 p,m,x,jp,jm,t=current(a,h)
 q,n,y,kp,km,u=current(k,b)
 # Second current is the reversed transition, same momentum transfer
 kp=kp.conjugate();km=km.conjugate();u=u.conjugate()
 check(q-p);check(y-x)
 v=p*m-x*x;w=q*n-y*y
 assert v<0 and w<0
 C=(jp*km+jm*kp)/2-t*u
 # average virtuality or average propagator
 if avg:out=-2*C/(v+w)
 else:out=-C*(1/v+1/w)/2-jp*kp*(m-n)*(m-n)/(4*v*w)
 if abs(p)>r('1e-20'):
  R=2/(v+w) if avg else (1/v+1/w)/2
  check(out-jp*kp/(p*p)-(t-jp*x/p)*(u-kp*x/p)*R)
 return -factor(length,-(v+w)/2)*out/((E*F).sqrt()*8)
def build(K,P,L,avg):
 S=[state(k,P,L) for k in K]
 H=M(3,3)
 for i in range(3):
  for j in range(3):
   if i!=j:H[i,j]=kernel(S[i],S[j],avg)
 check(H-H.conjugate().transpose())
 return H
def mass(K,H,m,W):
 f=[(1+k*k).sqrt().sqrt() for k in K]
 D=[4*(1+k*k) for k in K]
 a=1/sum(t*t/(u-m*m) for t,u in zip(f,D))
 B=M([[(D[i] if i==j else 0)-a*f[i]*f[j] for j in range(3)] for i in range(3)])
 check((B-M([[m*m if i==j else 0 for i in range(3)] for j in range(3)])).det())
 ev=(B+H/W).eig()
 for e in ev:check(e.imag)
 l=min(e.real for e in ev)
 if l<0:return None
 assert l>0 and l<4
 return l.sqrt()
print('inverse spacing, denominator rule, inverse weight, target*100, M_T, M_L, gap L/T, 1% gate (masses and ratios in lower 1e-10 ticks)')
for length in [0,r(1)/2,1,2,4]:
 print('length_x2',int(float(length)*2))
 for inv in (1,2):
  K=[r(j)/inv for j in [-1,0,1]]
  for avg in [False,True]:
   T,L=[build(K,r(1),l,avg) for l in (False,True)]
   check(T[0,2]-L[0,2])
   for P in (2,4):
    for l,H in zip([False,True],[T,L]):check(build(K,r(P),l,avg)-H)
   for W in (1,100):
    for tag in (150,199):
     t,l=[mass(K,H,r(tag)/100,W) for H in (T,L)]
     labels=[inv,'meanV' if avg else 'meanG',W,tag]
     if t is None or l is None:
      print(*labels,*['unstable' if x is None else tick(x) for x in (t,l)])
     else:
      S=(2-l)/(2-t)
      assert abs(S-1)>r('.01') or abs(S-1)<r('.01')
      print(*labels,tick(t),tick(l),tick(S),int(abs(S-1)<r('.01')))
length=0
mix=[]
for inv in (1,2):
 K=[r(j)/inv for j in [-1,0,1]]
 diff=[]
 for avg in (False,True):
  T,L=[build(K,r(1),l,avg) for l in (False,True)]
  for H in (T,L):
   check(H[0,1]-H[2,1])
   check(H[0,1].imag)
   assert H[0,1].real<0
   check(H[0,2]+r(1-K[0]*K[0])/(8*K[0]*K[0]*(1+K[0]*K[0]).sqrt()))
  diff.append(T[0,1].real-L[0,1].real)
 g,v=diff
 assert g>0 and v<0
 t=-v/(g-v)
 print('inverse spacing, T-L (meanG,meanV) and required meanG fraction',inv,tick(g),tick(v),tick(t))
 mix.append(t)
assert mix[0]>mix[1]
