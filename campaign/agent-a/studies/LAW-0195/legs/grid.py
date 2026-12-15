from trig import face
from math import pi,cos,cosh,acosh,floor
def grid(W,L,j,f,weight):
 a=2*pi/W
 w=[10**10]+[floor(1e10*acosh(3*(cosh(a)+2)/(2+cos(2*pi*i/L))-2)/a) for i in range(1,L//2+1)]
 for i,t in enumerate(w[1:],1): face(W,i,L,t)
 from math import isqrt
 w=w+w[-2:0:-1]
 assert weight in (2,3,4)
 b=[isqrt(10**20//x) for x in w]
 if weight>=3:
  from flint import arb,ctx
  ctx.prec=128
  aa=2*arb.pi()/W
  C=aa.cosh()+2
  b=[100000]
  for i in range(1,L//2+1):
   B=(2+(2*arb.pi()*i/L).cos())/3
   v=(aa.sinh()/((C-2*B)**2-B**2).sqrt()).sqrt()*100000
   k=int(float(v))
   assert k<v<k+1
   b.append(k)
  b+=b[-2:0:-1]
 return ' '.join(map(str,[W,L,j,f,weight]+w+b))+'\n'
if __name__=='__main__':
 import sys
 print(grid(*map(int,sys.argv[1:])))

def cases():
 import itertools
 for mode in (2,3):
  yield from itertools.product([8,16],[16,32,48,64],[2,4,16],[1],[mode])
  yield from itertools.product([8],[48,64],[1],[1],[mode])
 yield from itertools.product([8,16],[16,32,48,64],[4],[1],[4])
 yield from itertools.product([8,16],[16],[16],[1],[4])
 yield from itertools.product([8],[48,64],[1],[1],[4])
