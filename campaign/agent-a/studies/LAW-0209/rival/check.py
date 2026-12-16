from fractions import Fraction as F
from math import prod
from flint import arb as A,ctx
import sympy as s
ctx.prec=280
def ar(v):return A(str(v))
def out(key,*vals):
    print(key,*[u.str(18) for u in vals])
alpha=1/F("137.036")
eta=F(1,100)
q=[alpha**2/4,F(1,4),F(1),F(4),F(16)]
T=[10**i for i in range(12,23,2)]
Top=T[-1]
def coeff(i,R):
    t=R[i]
    return prod((1+u/t) for u in q)/prod((1-F(v,t)) for j,v in enumerate(R) if j!=i)
cs=[coeff(i,T) for i in range(6)]
assert sum(cs)==1
# For a variable final pole V >= Top the first five coefficients
# decrease in magnitude and the positive last is bracketed by 1 and cs[-1].
assert 1<cs[-1]<F(11,10) and max(map(abs,cs[:-1]))<F(1,50)
X,V=s.symbols('X V')
def symbolic():
    R=T[:-1]+[V]
    def num(z):return z*prod(z-u for u in q)
    def rest(i,z):return prod(z+t for j,t in enumerate(R) if j!=i)
    rat=[s.cancel(-num(-t)/(t*rest(i,-t))) for i,t in enumerate(R)]
    assert s.cancel(sum(rat))==1
    assert s.cancel(num(X)-prod(X+t for t in R)+sum(c*t*rest(i,X) for i,(t,c) in enumerate(zip(R,rat))))==0
symbolic()
print('symbolic residues, Thomson and 5 pins exact')
out('signed increments / eta at fixed poles',*map(ar,cs))
Z=4*A.pi()/ar(alpha)
cut=10**10
v=(1-4/A(cut)).sqrt()
def H(d):
    return (4*d-4*d*d/3)*(v/d.sqrt()).atanh()/d.sqrt()-4*v+4*(v**3/3+d*v)/3
def electron(u):
    return (H(A(1))-(H(1+4/u) if u>0 else 0))/Z
W=electron(A(0))
a=ar(eta)
b=(1-W-a)/6
assert 0<W<1 and b>a*ar(max(map(abs,cs)))
out('electron norm and B weight per heavy pole',W,b)
def inv(u):
    return a+electron(u)+b*sum(t/(u+t) for t in T)
out('calibration X',*[inv(ar(x)) for x in q])
u=A(Top)
h=prod((1-ar(j)/u) for j in q)/prod(1+t/u for t in T)
# V=T/y², average of h_V/h_T at Q=T is 2*(1-pi/4).
ib=inv(u);ic=ib-a*h;idyn=ib-2*a*h*(1-A.pi()/4)
assert 0<ic<idyn<ib
out('sixth X, B compact infinite',ib,ic,idyn)
out('sixth excess D over B, compact infinite',ib/ic-1,ib/idyn-1)
den=sum((b+a*ar(r))*t for t,r in zip(T,cs))
contact=1/(den+W*A(4).union(A(cut)))
assert contact>0
out('compact asymptotic contact in electron units',contact)
# The tail and B satisfy X >= eta*2/3 at Q <= Top, and
# X sqrt(Q) >= eta sqrt(Top)/2 above it.
L=(v**3/3-v**5/15)/Z+1/A(T[0])
assert L<ar('.000156')
Amax=(149*L).sqrt()
assert Amax>2/(a*u.sqrt())
c=8*ar(alpha)*Amax
assert 101*c<1
out('B and infinite caps L A c relative-binding-shift',L,Amax,c,c/(1-c))
