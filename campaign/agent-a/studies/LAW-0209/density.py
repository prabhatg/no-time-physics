from towers import *
def primitive(a,u):
 y=(1-a/u).sqrt()
 p=y.atanh()
 R=(y*u/a+p)/2
 T=(y*(u/a)**2+3*R)/4
 x=[]
 for i in range(3):
  T-=R;R-=p;p-=y**(2*i+1)/(2*i+1)
  x.append(2*a*a*T)
 return x[1:]
def nu(M,g):
 v=P/2
 for a,u,c,d in stressrows(5,M,g):
  f,t=primitive(a,u)
  v+=c*f+d*t
 return v
v,z,r,_=addtail(1);M,g,_,_=mass(v,z)
main=nu(M,g)
target=main+r
scale=lambda t:A('.0652038379215')*t.sqrt().sqrt()/MP
pr('visible plus Maxwell, total rate and causal k/MP',main,target,scale(target))
for p in [A('.04699818'),A('.11342376')]:
 pr('target ratio and required rate',scale(target)/p,(p*MP/A('.0652038379215'))**4)
 assert abs(scale(target)/p-1)>A('.01')
# Widen just shell 40 by 10, retaining asymptotic exponent. Bracket the cost of a refit.
n=40;a=A(4)**n
def add(j):
 h=j*a**(-A('1.64'))/10
 x=(h/(1+h)).sqrt()
 t=a**3*((1+h)*x**3-3*(x.atanh()-x))/6
 return t,a**2*4*(x.atanh()-x),t*a*A(1).union(1+h)
d,e,f=[u-w for u,w in zip(add(10),add(1))]
pr('cost, electric, additional density',d,e,f)
# For fixed M and g, the exact normalized charge changes by e. Refit at two nearby g endpoints.
def check():
 def geo(m):
  l=A('16.05420899368')-A('1e-8');h=A('16.05420899368')+A('1e-8')
  def diff(x):return B-v-d-score(5,m,x,True)[0]
  assert diff(l)<0<diff(h)
  for i in range(53):
   y=(l+h)/2
   if diff(y)<0:l=y
   elif diff(y)>0:h=y
   else:break
  return l.union(h),score(5,m,l.union(h),True)[1]+z+e
 ml=M.mid()*(1-A('1e-8'));mh=M.mid()*(1+A('1e-8'))
 gl,x=geo(ml);gh,y=geo(mh)
 assert x>Z>y
 total=nu(ml.union(mh),gl.union(gh))+r+f
 pr('new total and causal k/MP',total,scale(total))
check()
