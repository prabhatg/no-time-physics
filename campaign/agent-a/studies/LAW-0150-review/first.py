from ambient import Model,compute,char
import sympy as s
M=Model((0,1,1,1))
for E,expect in [(False,9),(True,26)]:
 B,_=compute(M,E)
 assert sum(not char(k) for k in B[1])==expect
print('VERIFIED first-order bundle plus shape space',26+9)
u=s.symbols('X0 xi Y0 eta b01 b10 j k n h0:15')
xi,eta,T=u[1],u[3],u[19]
def raw(path,order):
 r=s.zeros(26,1)
 for l in open(path):
  i,c,*m=map(int,l.split())
  r[i]+=s.Rational(c,12**order*(1 if order==5 else 275**2*3**m.count(1)))*s.prod(u[j] for j in m)
 return r
f=raw('five.dat',5)
g=raw('dual.dat',6)
assert s.expand(f[16]-xi**2/6)==0
h=f[17]+5*f[7]/2
assert s.expand(h+2*xi*T/3)==0
rad=s.expand(g[16]+3*g[21]+g[24])
assert rad==2*xi*eta**2/27
P=rad/4+s.integrate(h,T)
print('VERIFIED direct fifth row',f[16],'and dual radial term',rad)
print('CONDITIONAL dxi on fifth locus',P.diff(xi))
assert P.diff(xi)==-T**2/3+eta**2/54
