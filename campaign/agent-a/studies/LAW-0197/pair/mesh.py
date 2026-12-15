import sys
from flint import arb as A,ctx
ctx.prec=144
L=int(sys.argv[1]);a=A.pi()/4
def emit(x):
 k=round(float(x)*10**14)
 assert abs(k)<2**53 and abs(x*10**14-k)<1
 print(k)
emit(a)
for i in range(L):
 t=2*A.pi()*i/L
 b=(2+t.cos())/3
 e=((2+a.cosh())/b-2).acosh()
 for x in (e/a, (3/b-2).acosh()/a if i else A(0), 2*(t/2).sin()/a,
           (2+e.cosh())*t.sin()/((2+t.cos())*e.sinh()), (b*e.sinh()).sqrt(),
           (e/4).cosh(),(e/4).sinh(),(e/2).cosh()):emit(x)
for j in range(4*L):emit((A.pi()*j/(2*L)).sin())
