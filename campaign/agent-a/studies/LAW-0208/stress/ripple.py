from wave import *
xi=A(1)/1024; eta=A(1)/4096
def wavepair(P,k):
 q=P*P; r=q+k
 D=fields(str(q))[2]; E=fields(str(r))[2]
 u,v,y=compare(str(q),str(r))
 check(q*u+v,E)
 # Source modulation maps to a pure source at the shifted wave number
 def pair(z):
  gain=1+2*z*k*D
  L=E*gain
  B=E*gain*gain/2
  check(B,L*L/(2*E))
  return L,B
 L,B=pair(xi)
 L1,B1=pair(xi+eta*(k-1))
 check((L/E-1)/(2*k*D),xi)
 f=2*k*k*D*D
 return E,L,B,L1,B1,f
def inferred(k):
 _,_,B,_,B1,f=wavepair(0,k)
 return (B1-B)/f
alpha=inferred(.25)
gamma=(inferred(1)-alpha)*4/3
beta=alpha-gamma/4
out('single, double0, double1',alpha,beta,gamma)
print('P Q minimalL L B rivalL rivalB rivalOneB rivalTwoB errorOne errorTwo')
for P in (0,5,6,8):
 for k in (.25,1,4):
  E,L,B,L1,B1,f=wavepair(P,k)
  one=B1-alpha*f;two=B1-(beta+gamma*k)*f
  if k==1:check(L,L1)
  else:assert abs(L-L1)>0
  if not P and k==.25:check(one,B);check(two,B)
  if not P and k==1:check(two,B)
  if k==4:assert abs(one-B)>0 and abs(two-B)>0
  for x in (one,two):assert abs(x/B-1)<A('.01') or abs(x/B-1)>A('.01')
  out(str(P)+' '+str(k),E,L,B,L1,B1,one,two,one/B-1,two/B-1)
