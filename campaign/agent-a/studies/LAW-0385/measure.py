"""Signed area by line integral. Enclose each arc between its chord and a derivative bound."""
from locus385 import R,pi,locus,L,H,close
def Phi(x):return (1+(x/R(2).sqrt()).erf())/2
def phi(x):return (-x*x/2).exp()/(2*pi).sqrt()
def pair(x):
 a,b,da,db=locus(x)
 return [(a,b,da,db),(Phi(a),Phi(b),da*phi(a),db*phi(b))]
def area(n):
 step=(H-L)/n
 z=[R(0),R(0)]
 U=pair(L)
 with open('loop.tsv','w') as out:
  print('x\ta\tb',file=out)
  for i in range(n):
   x=L+i*step
   V=pair(x+step)
   if i%(n//512)==0:print(*['%.10g'%float(t) for t in (x,*U[0][:2])],sep='\t',file=out)
   for j,((a,b,_,_),(c,d,_,_),(_,_,A,B)) in enumerate(zip(U,V,pair(x.union(x+step)))):
    # Y-Y_chord bounded by step * width(B)/2; integral of chord*dX
    # differs from chord*dX_chord by - integral (X-X_chord)*dY_chord.
    e=step**2*(B.rad()*abs(A)+A.rad()*abs(B))
    z[j]+=(c-a)*(d+b)/2+R(0,e.upper())
   U=V
 z[1]/=Phi(1/R(2).sqrt())
 print('cells',n,'area',z[0].str(13),'prior',z[1].str(13))
 return z
if __name__=='__main__':
 close()
 a,b=area(8192)
 assert a>R('.00307') and a<R('.00308') and b>R('.000641') and b<R('.000643')
