"""Certified box tests on the paper's printed local interpolation only."""
from flint import arb as A,ctx
ctx.prec=180
def show(x):return x.str(8,radius=False)
def bounds(x):
 return str(x.lower().str(10))+' to '+str(x.upper().str(10))
T=A('172.10 +/- 1.2')
H=A('125.13 +/- .22')
S=A('.1180 +/- .0018')
s=(S-A('.1184'))/A('.0007')
d=T-A('173.34')
g1=A('.6154')+A('.0003')*d
g2=A('.5055')
g3=A('.4873')+A('.0002')*s
yt=A('.3825')+A('.0051')*d-A('.0021')*s
for x,l,h in [(g1,'2.60','2.68'),(g2,'3.87','3.96'),(g3,'4.14','4.27')]:
 b=1/x**2
 print('1/g²',bounds(b))
 assert A(l)<b<A(h)
print('gap',bounds(1/g3**2-1/g1**2))
print('sin² theta at cutoff',bounds(3*g1**2/(3*g1**2+5*g2**2)))
# At lambda=0 a conservative necessary lower bound on top Yukawa if beta is zero
L=1/(16*A.pi()**2)
a,b,c=g1**2,g2**2,g3**2
def beta(y):
 u=y**2
 one=9*b*b/16+27*a*a/400+9*b*a/40-3*u*u
 two=u*u*(15*u-16*c-4*a/5)+u*(-9*b*b/8-171*a*a/200+63*b*a/20)+305*b**3/32-3411*a**3/4000-289*b*b*a/160-1677*b*a*a/800
 return 2*L*(one+L*two)
# cover the entire interval below threshold, with guard against dependency inflation
assert yt>A('.355')
low=A(1)
for i in range(3550,3820):
 y=(A(i)/10000).union(A(i+1)/10000)
 bb=beta(y)
 if bb.lower()<low:low=bb.lower()
print('beta lower to .382 inclusive',bounds(low))
assert low>0
# Yukawa along the quartic-zero plane eliminating Mt. The expression is affine.
v=[]
for hh in (H.lower(),H.upper()):
 for ss in (s.lower(),s.upper()):
  tt=(-A('.0143')+A('.0018')*ss+A('.0029')*(hh-A('125.15')))/A('.0066')
  v.append(A('.3825')+A('.0051')*tt-A('.0021')*ss)
print('yt on plane before top cut',show(min(v)),show(max(v)))
assert max(v)<A('.382')
print('beta at lambda zero central gauge envelope and all allowed plane yt',bounds(beta(min(v).union(max(v)))))
