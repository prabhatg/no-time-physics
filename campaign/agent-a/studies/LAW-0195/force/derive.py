"""Proposal, integer lower gains in 1e-8 units and action ceilings in 1e-5."""
from fractions import Fraction as F
from itertools import permutations
import math

def area(a,b):
 # Commute time (label 0) forward on each half. Then align spatial orders.
 n=a.index(0)+b.index(0)
 for i,j in enumerate(a):
  for l in a[:i]:
   if j and l and b.index(j)<b.index(l):n+=1
 return n

d=F(151,100)
base=F(1,108)
for M in (16,32):
 coeff=[]
 for k in range(1,5):
  weight=F(3*2**k,162*(2**k*math.factorial(k))**2)
  coeff.append(weight*math.comb(3,k-1)*2**(k-1)*sum(max(0,1-F(4,M)*area(a,b)**2)
      for a in permutations(range(k)) for b in permutations(range(k))))
 const=sum(F(math.comb(4,k),54*math.factorial(k)) for k in range(5))
 gain=sum(coeff)/(d-const)
 B=M//2+1
 for N in ((1,8,32,64,128,256) if M==16 else (1,8,32,64,128,256,320)):
  h=1/(6*B+4*N*5/27+1)
  u=(1/N+.00015)**.25
  if N==1:u=.8
  print(M,N,int(gain*10**8),math.ceil(-math.log(gain)*10**5)+1,math.floor(.5*h*10**6),
        math.floor(2*math.asinh(.1*math.sqrt(1-1.01*u))*10**6)-1)
