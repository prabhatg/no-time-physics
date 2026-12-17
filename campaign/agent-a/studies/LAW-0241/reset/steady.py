from math import sqrt
from fractions import Fraction as F
from itertools import product
import z3 as z
def check(name,*terms,outcome=z.unsat):
    s=z.SolverFor("QF_NRA")
    s.add(*terms)
    assert (a:=s.check())==outcome
    print(name,a)
g,E,I,D,n,a,q,b,f=z.Reals('g E I D n a q b f')
check('shared information bound',g>0,n>0,g*a<=4*D*E,I<=n*a,g*I>4*n*D*E)
check('discarded records cost',g>0,E>=0,D>0,I>=0,a>=0,q>0,g*(a+q*I)<=4*D*E,g*I*q>4*D*E)
check('cross score',a>=0,b>=0,a+b==1,q*a+n*b==0,a*(I+q)**2+b*(I+n)**2!=I**2+a*q*q+b*n*n)
check('sharp epigraph convex reduction',0<=q,q<=1,a>=0,b>=0,f>=0,
      f*f==q*a*a+(1-q)*b*b,f<q*a+(1-q)*b)
def envelope(I):return 4.1-sqrt(18.25-(2.4-1.2*sqrt(1-I/.36))**2)
w1,w2=.4,.8
I1,I2=.36*w1*w1,.36*w2*w2
point=envelope((I1+I2)/2)
mixed=(envelope(I1)+envelope(I2))/2
assert mixed>point
print('stationary mean I, sharp floor, achieved','%.10g %.10g %.10g'%((I1+I2)/2,point,mixed))
# Instrument with one quantum memory. Enumerate all sign strings
# to check the full measurement derivative against the analytic expression.
N=8
for m in [8,32,256]:
    c=F(m*m-1,m*m+1)
    s=F(2*m,m*m+1)
    def gain(Y):
        r,i=1,0
        for y in Y:r,i=r*c-i*y*s,i*c+r*y*s
        return i
    assert sum(gain(Y) for Y in product([-1,1],repeat=N))==0
    grad=sum(sum(Y)*gain(Y) for Y in product([-1,1],repeat=N))/2**N
    assert grad==N*s*c**(N-1)
    E=F(N,m*m+1)
    I=grad**2
    J=N*s*s
    assert I>4*E>=J and I<4*N*E and I<=N
    print('m, E, I joint, I separate, I/4E',m,*('%.10g'%float(x) for x in [E,I,J,I/(4*E)]))
