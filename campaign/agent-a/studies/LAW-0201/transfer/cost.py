"""Uniform-time path bound, independent of spatial period."""
from flint import arb as A,ctx
ctx.prec=380
def lo(x):
 k=(10**10*x).floor().unique_fmpz()
 assert k is not None,x
 return int(k)
def prop(h,M):
 t=2*(h*M/2).asinh()
 g=h/(M*(4+(h*M)**2).sqrt())
 return t,g
def sums(t,x):
 assert t>x>=0
 z=(-(t-x)).exp()
 w=(-(t+x)).exp()
 U0=1+z/(1-z)+w/(1-w)
 U1=z/(1-z)**2+w/(1-w)**2
 U2=z*(1+z)/(1-z)**3+w*(1+w)/(1-w)**3
 d=z/(1-z)**2-w/(1-w)**2
 return U0,U1,U2,d

def test(W,h,E0,E1,C):
 a=2*A.pi()/W
 b=6/a**2
 t,g=prop(h,1)
 u,k=prop(h,(1+b).sqrt())
 def limits(E):
  V,j,l,d=sums(2*t,h*E)
  cot=1/t.tanh()
  chi=C/(2*a*h)
  r0=(-chi).exp()+3*b*b*g*g*cot
  r1=3*b*b*g*g
  err=g*g*(r0*V+r1*j)/h
  slope=g*g*(r0*j+r1*l)
  s,y,z,ds=sums(2*u,h*E)
  return k*k*s/h,k*k*ds,err,slope
 z,d,r,_=limits(E0)
 y,_,s,f=limits(E1)
 return y-z-r-s,d-f,t/h,C/(2*a*h)

if __name__=='__main__':
  print('L j target W E0 firstPassingExponent earlierMisses passAt80')
  for line in open('moments.log'):
   if not line.startswith('sum'):continue
   L,j,T,N,Z,e,tick=map(int,line.split()[1:])
   C=A(tick)/10**10
   for W in [8,16,32]:
    for mass in [1500,1990]:
      E0=A(mass)/1000;E1=E0+A(1)/1000
      passlist=[]
      for k in range(4,81):
       h=A(1)/2**k
       v,d,M,chi=test(W,h,E0,E1,C)
       if v>0 and d>0:passlist.append(k)
      assert passlist==list(range(passlist[0],81))
      print(L,j,T,W,mass,passlist[0],passlist[0]-4,passlist[-1])
  # Uniform independent check for all C at minimum tested coefficient
  C=min(A(line.split()[-1])/10**10 for line in open('moments.log') if line.startswith('sum'))
  print('minimum C',lo(C+A(1)/10**11))
  for W in [8,16,32]:
   for mass in [1500,1990]:
    E0=A(mass)/1000;E1=E0+A(1)/1000
    h=A(1)/2**60
    v,d,M,chi=test(W,h,E0,E1,C)
    assert v>0 and d>0
    print('margin',W,mass,lo(v),lo(d),lo(M),lo(chi))
    for P in (1,2):
     vmax=(E1**2-E0**2).sqrt()/P
     Smin=(2*M-E1)/((A(4)+P*P).sqrt()-(E0*E0+P*P).sqrt())
     assert vmax<A('.07') and Smin>(A('1.0001') if P==1 else A('1.22'))
     print('transfer',W,mass,P,lo(vmax)+1,lo(Smin))
