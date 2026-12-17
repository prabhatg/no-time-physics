from flint import acb as c,arb as r,acb_mat as M,ctx
from band import e2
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
 def term(d):
  V,W=v-d,w-d
  if avg:out=-2*C/(V+W)
  else:out=-C*(1/V+1/W)/2-jp*kp*(m-n)*(m-n)/(4*V*W)
  if abs(p)>r('1e-20'):
   R=2/(V+W) if avg else (1/V+1/W)/2
   check(out-jp*kp/(p*p)-((t-jp*x/p)*(u-kp*x/p)+d*jp*kp/(p*p))*R)
  return out
 return -e2*(term(r(1)/4)+term(r(1))/16)/(E*F).sqrt()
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
def slope(K,H,m):
 f=[(1+k*k).sqrt().sqrt() for k in K]
 D=[4*(1+k*k) for k in K]
 u=M([[a/(b-m*m)] for a,b in zip(f,D)])
 norm=u.transpose()*u
 lam=(u.transpose()*H*u)[0,0]/norm[0,0]
 check(lam.imag)
 # Independently differentiate the polynomial determinant by symmetric
 # exact coefficient extraction for the 3x3 mass-squared matrix.
 a=1/sum(v*v/(z-m*m) for v,z in zip(f,D))
 A=M([[((D[i]-m*m) if i==j else 0)-a*f[i]*f[j] for j in range(3)] for i in range(3)])
 check(A*u)
 I=M([[int(i==j) for i in range(3)] for j in range(3)])
 def coeff(H):return ((A+H).det()-(A-H).det())/2-H.det()
 check(coeff(H)-lam*coeff(I))
 return lam.real/(2*m)
print('inverse h denominator mass*100 slope M_T slope M_L slope gap ratio finite gap ratio (lower 1e-10 ticks)')
for inv in (1,2):
 K=[r(i)/inv for i in (-1,0,1)]
 for avg in (0,1):
  T,L=[build(K,r(1),a,avg) for a in [0,1]]
  check(T[0,2]-L[0,2])
  for P in (2,4,5,6):
   for a,H in enumerate((T,L)):
    check(build(K,r(P),a,avg)-H)
  for m0 in (150,199):
   m=r(m0)/100
   t,l=[slope(K,H,m) for H in [T,L]]
   v=(t-l)/(2-m)
   assert abs(v)>0
   x,y=[mass(K,H,m,1) for H in (T,L)]
   print(inv,'meanV' if avg else 'meanG',m0,tick(t),tick(l),tick(v),
         'unstable' if x is None or y is None else tick((2-y)/(2-x)))
