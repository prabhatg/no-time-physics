from itertools import product
from fractions import Fraction as F
import sympy as s
# At one sink fix the winning path (first) and remove its common phase.
# Other F_j on {0,1,2} are relative transports, weighted (30,1,1).
w=F(29,32)
def expo(k):
    ans=[0]*6
    for phases in product(range(3),repeat=k-1):
        p=(0,)+phases
        weight=30**phases.count(0)
        probes=(p[1],p[1]-p[2],sum(p[:3]),sum(p[1:4]),sum(p[:6]),sum(p[1:7]))
        for i,x in enumerate(probes):
            ans[i]+=weight*(3*int(x%3==0)-1)
    return [F(a,2*32**(k-1)) for a in ans]
out=expo(7)
assert out==[w,w**2,w**2,w**3,w**5,w**6]
print('direct seven-path phase enumeration',*out)
# Charge-3 and charge-6 interference with missing winner on arbitrary k.
k=s.symbols('k',positive=True)
x=s.symbols('x',positive=True)
assert s.expand((1+2*x)**3-(1+3*x)**2)==3*x*x+8*x**3
assert s.expand((1+3*x)**2-(1+6*x))==9*x*x
print('hidden winner deficits 3x^2+8x^3 and 9x^2')
# Closed-triangle action calibrated to the unmarked k=3 measurement.
b=s.symbols('b',real=True)
Z=M=T=0
for i,j in product(range(3),repeat=2):
    h=b**(int(i==0)+int(j==0)+int(i==j))
    Z+=h;M+=h*(3*int(i==0)-1)/2;T+=h*(3*int((i+j)%3==0)-1)/2
assert Z==b**3+6*b+2 and M==b**3-1 and T==b**3-3*b+2
m=(2*w+w**2)/3
f=s.Poly(M-m*Z,b)
[(seg,n)]=[(q,t) for q,t in f.intervals(eps=s.Rational(1,10**15)) if q[0]>1]
a,c=seg
assert n==1
low=T.subs(b,a)/Z.subs(b,c);hi=T.subs(b,c)/Z.subs(b,a)
assert n==1 and (low>w*w or hi<w*w)
print('closed k=3 witness',m,'root',a,c,'triple floors at 1e-10',
      s.floor(low*10**10),s.floor(hi*10**10),'star',w*w)
