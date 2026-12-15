from flint import arb as A,ctx
import sys
ctx.prec=160
L,W,b=map(int,sys.argv[1:])
a=2*A.pi()/W
def emit(x):
 k=round(float(x)*10**14)
 assert abs(k)<2**53 and abs(x*10**14-k)<1
 print(k)
emit(a)
for i in range(L):
 t=2*A.pi()*i/L
 f=2+t.cos()
 c=3*(2+a.cosh())/f
 e=(c-2).acosh()
 v=c*t.sin()/f/e.sinh()
 acc=a*(c*(t.cos()/f+2*(t.sin()/f)**2)-e.cosh()*v*v)/e.sinh()
 k=2*(t/2).sin()/a
 for x in (e/a,(9/f-2).acosh()/a if i else A(0),k,v,v*v+e/a*acc,(-int(b==1)*k*k).exp()):emit(x)
