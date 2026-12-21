from locus385 import R,D,P,scale,N,coef
from fractions import Fraction
from math import factorial
S=1024;T=708
ell=R(6).sqrt()/4*105/100
q=R(T)**2/(2*(N+1)*(N+2)*(N+3))*((R(N+4)/(N+2))**4)
tail=sum(coef[n]*R(T)**(n+2)*(n+2)**3*(n+18)/(1-q) for n in (N,N+1))
assert q<1 and S/scale<T and tail<R('1e-58')
H=P([v*(1+R(n)/50+R(3)*n*n/100)*(-1)**n/ell for n,v in enumerate(D.coeffs())][2:])
def neg(a,b,depth=0):
 x=(a+b)/2;l=(b-a)/2
 Q=H(P([x,1]))
 y=Q(R(0,l))
 if y>0:return [R(0)]*5
 if y<0:
  vals=[]
  for i in range(5):
   U=Q.integral()
   vals.append(U(-l)-U(l))
   Q*=P([x,1])
  return vals
 if depth==36:return [R(0,abs(y).upper()*(2*l)*b**j) for j in range(5)]
 return [r+s for r,s in zip(neg(a,x,depth+1),neg(x,b,depth+1))]
def E(q,a):return [(4*i+a)*u-4*v for i,(u,v) in enumerate(zip(q+[0],[0]+q))]
M=24
c=R.pi()/24
q=[Fraction(i,100*factorial(j)) for j,i in enumerate([108,-1292,4168,-6696,5632,-1920])]
for m in range(M):q=E(E(q,-2*m),-2*m+2)
J=sum(u*v*factorial(i+j-M)/2**(i+j-M+1) for i,u in enumerate(q) for j,v in enumerate(q) if u and v)
J=R.pi()**2/2*c**(M-1)*R(J.numerator)/J.denominator
vals=[sum(v) for v in zip(*(neg(R(a),R(a+8)) for a in range(0,S,8)))]
for i,j in enumerate(range(-1,4)):
 err=2*J.sqrt()/ell*R(S)**(j-M-1)/R(2*M+2-2*j).sqrt()+tail/ell*R(S)**j
 vals[i]+=R(0,err.upper())
 print('h_neg moment',j,vals[i].str(14),'err',err.str(4))
for k in (1,2):
 A=1+k*vals[0]
 diag=(1/ell+k*vals[1])/A
 P0=k*vals[2]/A
 P1=(-8*R.pi()*R('1.08')/ell+k*vals[3])/A
 P2=k*vals[4]/A
 print(k,'K∞ cone const sqrt αtot',*(t.str(14) for t in (diag,P0,-P1/(8*R.pi()),P2/(64*R.pi()*c.sqrt()),P0/diag**2-1)))
 propagator=P0/diag**2
 mass=(P1-P0**2/diag)/diag**2
 if k==1:
  assert propagator>R("2.699") and mass<60 and mass>0
  assert vals[0]>R('.04539') and vals[0]<R('.04540') and vals[1]>R('.6916') and vals[2]<R('13.035')
 print('S,Q',propagator.str(11),mass.str(11))
