import numpy as np
from itertools import permutations,product
from scipy.integrate import quad
from scipy.special import i0e
from math import pi,sqrt,exp
from fractions import Fraction as F
def crossing(p,q):
 # exact all-path average at fixed incoming temporal link
 s=0
 for xyz in permutations(range(4)):
  t=xyz.index(3);s+=np.prod([p[i] for i in xyz[:t]])*np.prod([q[i] for i in xyz[t+1:]])
 return F(round(s),24*27)
A=(1,3,3);B=(3,1,3)
assert crossing(A,A)==crossing(B,B)==F(1,3) and crossing(A,B)==F(11,27)
print('P',crossing(A,A),crossing(A,B))
for R in [1,4,16,64,128]:
 x=R*R/2
 f=lambda t: np.log(i0e(t))+t
 print('R, log Bessel ratio, lower net vs 48 beta at beta8',R,round(f(x*11/27)-f(x/3),6),round(x*(.96*11/27-1/3)-3-48*8,6))
# phase-space integral a rho cancels sampling normalization; r=t*u
for n in [128,512,2048,8192,1_000_000]:
 rho=n/(2*pi/3); a=sqrt(rho/6)/(2*pi)
 g=lambda t:quad(lambda r:4*pi*r*r*exp(-rho*pi/24*(t*t-r*r)**2),0,t)[0]
 print('expected light integral',n,round(a*quad(g,0,.5)[0],8))
# match the full free 4D polynomial, including at all corners
for x in product(range(5),repeat=4):
 z=sum(F(2**sum(k),81)*np.prod([F(4-i,4) for i,u in zip(x,k) if u],initial=F(1),dtype=object) for k in product([0,1],repeat=4))
 assert z==np.prod([1-F(i,6) for i in x])
print('625 free checks')
