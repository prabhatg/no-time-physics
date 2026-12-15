from flint import arb as A,ctx
import csv
ctx.prec=170
def interval(l,h):return (A(l+h)+A(0,h-l))/(2*10**10)
def out(x):
 def lo(x):return int((x*10**7).lower().floor().unique_fmpz())
 return lo(x),-lo(-x)
def gate(x,k):
 a=100*abs(x-1)
 assert a<k or a>k
 return int(a<k)
def prediction(p):
 r=(p*p/(4+p*p)).sqrt()
 y=2*(r.atanh()/r**3-1/r**2-A(1)/3)/3
 if p<=2:
  t=r*r
  a=sum(2*t**j/(3*(2*j+3)) for j in range(1,21))
  assert a<y<a+2*t**21/(3*45*(1-t))
 return y/(16*A.pi()**2)
if __name__=="__main__":
 print('W,L,q,nullLo,nullHi,runRatioLo,runRatioHi,null1,run1,run5,run10')
 for row in csv.reader(open('cert.csv')):
  W,L,b,q,*ticks=map(int,row)
  z,Z,M,T,C,tw,K,H,v,R,U,*_=map(interval,ticks[::2],ticks[1::2])
  p=A(W*q)/L
  null=R*K/Z;ratio=(K-Z)/prediction(p)
  print(W,L,q,*out(null),*out(ratio),gate(null,1),*[gate(ratio,k) for k in [1,5,10]],sep=',')
