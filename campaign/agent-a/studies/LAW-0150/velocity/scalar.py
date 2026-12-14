"""Exact scalar identities, conditional on the comparison in scalar.md."""
from solve import *
import normal
d=h[13]-3*h[14]
P6=xi**2/12
P7=(2*(h[4]+h[5])+xi*h[6]/9+xi*w[2]/27)*d+xi**2*(h[9]/6+h[13]/9-h[14]/6)+xi*(eta**2/54-T**2/3)
def eq(a,b):
 assert s.expand(a-b)==0,(a,b)
eq(A.dot(f),4*P6)
eq(G[9],xi**2/6)
for k,j in zip(h,G):eq(j,P7.diff(k))
assert not any(G.xreplace(fixed).applyfunc(s.expand))
eq(A.dot(rd),4*P7.xreplace(dict.fromkeys(h,0)))
eq(A.dot(r6),0)
eq(P7.xreplace(fixed),0)
print('P6',P6,'P7 normalized',s.expand(P7))
chi=s.Symbol('chi')
F8all=F8+chi*P7.diff(xi).xreplace(fixed)+chi**2/12+32*N**2/55
eq(F8all.diff(w[8]),normal.F)
eq(F8all.diff(chi),chi/6+eta**2/54-T**2/3)
assert not any((G6-s.Matrix([F8.diff(i) for i in act])).applyfunc(s.expand))
theta=s.Symbol('theta')
point=dict.fromkeys(list(w)+list(h)+[chi],0)
point.update({h[1]:3*theta/2,h[2]:3*theta/2,T:-3*theta**2/2})
for k0 in (eta,w[0],w[2],w[4],w[5],w[6],w[7]):
 eq(F8all.diff(k0).xreplace(point),0)
base=F8all.xreplace(dec)
eq(F8all,base.xreplace({P:h[1]+h[2],Q:h[1]-h[2],Z:h[12]-4*h[11]/3,U:N}))
weights={P:2,Q:2,Z:2,U:2,chi:2,eta:1,T:1}
eq(4*base-sum(i*k*base.diff(k) for k,i in weights.items()),54*T)
for i in (P,Q,Z):eq(base.diff(i).subs(sol),0)
Ftr=s.expand(base.subs(sol))
eq(Ftr.diff(U),9*U/5+2*eta*T/5)
final={U:-2*eta*T/9,chi:2*T**2-eta**2/9}
for k0 in final:eq(Ftr.diff(k0).subs(final),0)
red=s.expand(Ftr.subs(final))
print('known part after normal, delayed X1 and three transverse eliminations',red)
eq(red.diff(T),18-4*eta**2*T/9)
print('necessary on joint jets: 2*T*eta^2=81, 4*P8-E(P8)=54*T')
assert [d for d in range(7) if (8-d)%3==1]==[1,4]
def read_weights():
 with open('basis.txt') as inp:
  assert inp.readline().split()==['26','342']
  for j in range(26):
   for _ in range(int(inp.readline())):
    i,k,m,*row=map(int,inp.readline().split())
    if j in (16,21,24):
     yield tuple((row[l]-row[l+4]+(i==l+2)-(k==l+2)-(i==l+6)+(k==l+6))%3 for l in range(4))+((row[0]+(i==2)-(k==2))%3,)
a1,a2=sorted(set(read_weights()))
print('tangent weights',a1,a2)
for i in range(8):
 assert tuple((i*m+(7-i)*n)%3 for m,n in zip(a1,a2))!=(0,0,0,0,2)
print('linear b22,b33 excluded by top weight')
