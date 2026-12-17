"""Exploratory finite receiver setting and likelihood threshold after scoring."""
from flint import arb as A,ctx
ctx.prec=150
w,r,t,*ticks=map(int,list(open('front.log'))[8].split())
assert (w,r,t)==(16,1,1)
G,H,F,d,J,L,O=[A(2*i+1,1)/(2*10**40) for i in ticks]
# Scanned the interval around the nominal optimum .2254.
for i in range(22000,23000):
    u=A(2*i+1,1)/200000
    f,h=F+u*L,H+u*O
    dv=G*f*f-2*f*h
    shift=dv/(4*(G+J*u*u)+2*dv)
    assert shift>A(2161)/10**9
p=A(1)/2
q=p+A(215)/10**8
assert A(995)/1000*A(2161)/10**9 > q-p
n=10**12
b=(q/2).sqrt()+((1-q)/2).sqrt()
assert b**n<A(1)/10
def ll(k):
    return k*(2*q).log()+(n-k)*(2-2*q).log()
m=500001075001
assert ll(m-1)<0<ll(m)
assert G*n<75*10**9
print('W=16 pulse if successes >=',m,'in',n,'trials')
