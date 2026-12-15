from trig import face
from math import pi,cos,cosh,acosh,floor
def grid(W,L,j,f,weight):
 a=2*pi/W
 w=[10**10]+[floor(1e10*acosh(3*(cosh(a)+2)/(2+cos(2*pi*i/L))-2)/a) for i in range(1,L//2+1)]
 for i,t in enumerate(w[1:],1): face(W,i,L,t)
 from math import isqrt
 w=w+w[-2:0:-1]
 b=[isqrt(isqrt(10**30//x)) if weight else 100000 for x in w]
 return ' '.join(map(str,[W,L,j,f,weight]+w+b))+'\n'
if __name__=='__main__':
 import sys
 print(grid(*map(int,sys.argv[1:])))

def cases():
 import itertools
 yield from itertools.product([8,16],[16,32,48,64],[2,4],[0,1],[0])
 yield from itertools.product([8,16],[16,32,48,64],[2,4],[1],[1])
 yield from itertools.product([8,16],[16,32,48,64],[16],[1],[0,1])
