"""Conditional independent Bernoulli readout. Lower and upper tests for all probes,
optimal likelihood-ratio risk at the two boundary counts of the best probe."""
import csv
from fractions import Fraction as R
from flint import arb as A,ctx
ctx.prec=160
def ball(x):return A(x.numerator)/x.denominator
def tick(x):return int((x*10**13).floor().unique_fmpz())
def ceil(x):return int(x.ceil().unique_fmpz())
with open('probes.csv') as f:
 T=list(csv.reader(f));norm=R(T[1][1])
for z,u,v in T[-4:]:
 p=ball(R(u)/norm);q=ball(R(v)/norm)
 h=(p*q).sqrt()+((1-p)*(1-q)).sqrt()
 low=ceil(A('.19').log()/(2*h.log()))
 high=ceil(A('.1').log()/h.log())
 assert h**(2*(low-1))>A('.19') and h**high<A('.1')
 print('Q2',z,'lower and upper n',low,high)
def tail(n,k,p):
 # sum Bin(n,p) from k on upward, only when adjacent ratio is decreasing from below one
 log=A(n+1).lgamma()-A(k+1).lgamma()-A(n-k+1).lgamma()
 val=(log+k*p.log()+(n-k)*(1-p).log()).exp()
 total=val
 odds=p/(1-p)
 for i in range(k,n):
  ratio=(n-i)*odds/(i+1)
  assert ratio<1
  if val<A('1e-20'):
   return total+A(0,1)*val*ratio/(1-ratio)
  val*=ratio
  total+=val
 return total
def error(n):
 a=((1-p)/(1-q)).log()
 k=ceil(n*a/(a+(q/p).log()))
 return (tail(n,k,p)+tail(n,n-k+1,1-q))/2
l=low-1;r=high
while r-l>1:
 m=(l+r)//2
 t=error(m)
 assert t>A('.05') or t<A('.05')
 if t>A('.05'):l=m
 else:r=m
assert error(l)>A('.05')>error(r)
print('optimal n at Q2 256',r,'boundary risks',tick(error(l)),tick(error(r)))
