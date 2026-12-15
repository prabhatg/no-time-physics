"""Provide 10^-14 directed grid inputs to the interval verifier."""
import sys
from flint import arb,ctx
ctx.prec=140
L=int(sys.argv[1]); a=arb.pi()/4
def send(x):
 n=round(float(x)*10**14)
 assert abs(n)<2**53 and abs(x*10**14-n)<1
 print(n)
send(a)
for j in range(L):
 t=2*arb.pi()*j/L
 c=t.cos()
 w=(3*(a.cosh()+2)/(2+c)-2).acosh()/a
 send(c)
 send(2*(t/2).sin()/a)
 send(w)
 send((9/(2+c)-2).acosh()/a if j else arb(0))
 send((2+(a*w).cosh())*t.sin()/((2+c)*(a*w).sinh()))
