from flint import arb as A, arb_mat,ctx
from itertools import product,permutations
from math import prod
import numpy as np
ctx.prec=140

def dot(x,y): return sum(a*b for a,b in zip(x,y))
def scale(x,b): return tuple(a*b for a in x)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def norm(x):return dot(x,x)
def pole(p,a):
 e=(1+norm(p)).sqrt()
 if a==0:return e
 b=sum(2*(u*a/2).sin()**2 for u in p)
 s=sum((u*a).sin()**2 for u in p)
 d=a.tanh()**2
 c=(((1-d)*(1+s)+d*b*b).sqrt()-d*b)/(1-d)
 assert c>b
 return c.acosh()/a
def orbits(N):
 # direction orbits under independent signs of x,y and exchange
 rules={6:[(1,A(1)/6)],14:[(1,A(1)/15),(3,A(3)/40)],26:[(1,A(1)/21),(2,A(4)/105),(3,A(9)/280)]}
 result=[]
 for d,w in rules[N]:
  s=set(permutations([1]*d+[0]*(3-d)))
  t={tuple(v*z for v,z in zip(i,j)) for i in s for j in product([1,-1],repeat=3)}
  for z in sorted(set(x[-1] for x in t)):
   rs=sorted(x for x in t if x[-1]==z)
   result.append((w,[scale(x,1/A(d).sqrt()) for x in rs]))
 assert sum(len(xs)*w for w,xs in result).contains(1)
 return result

def modes(n,N,P,a,R):
 dirs=orbits(N);modes=[]
 for i in range(n):
  u=A(2*i+1)/(2*n); r=R*u*u; w=r*r*R*u/n/A.pi()**2
  e=(1+r*r).sqrt();gamma=(1+P**2/(4*e*e)).sqrt()
  for dw,dirs0 in dirs:
   group=[]
   for direction in dirs0:
    x,y,z=scale(direction,r)
    p=(x,y,P/2+gamma*z); t=(-x,-y,P/2-gamma*z)
    ep=(1+norm(p)).sqrt();et=(1+norm(t)).sqrt()
    ep0=pole(p,a);et0=pole(t,a)
    ba=scale((*scale(t,-1),A(1)),1/et);bb=scale((*p,A(1)),1/ep)
    h=1+dot(ba,bb)
    jac=ep*et/(gamma*e*e)
    f=(w*dw*jac).sqrt()
    assert (h*ep*et-2*e*e).contains(0)
    group.append((p,ep0,et0,h,ba,bb,add(ba,bb),f,ep0/ep,et0/et))
   modes.append(group)
 return modes
def kernel(i,j,a,variant):
 p,E,F,h,A0,B0,u,f,rv,rw=i
 q,G,H,k,A1,B1,v,g,sv,sw=j
 Q=sub(p,q)
 K=Q if a==0 else tuple(2*(a*l/2).sin()/a for l in Q)
 d=norm(K)
 omega2=d if a==0 else (2*(a*d.sqrt()/2).asinh()/a)**2
 # Coulomb symbol d. Positive-time lattice photon residue Ω_0/sinh(a Ω_0) in physical units.
 Z=1 if a==0 else a*omega2.sqrt()/(a*omega2.sqrt()).sinh()
 n=scale(K,1/d.sqrt())+(A(0),)
 m=dot(A0,A1);w=dot(B0,B1);l=dot(A0,B1);o=dot(B0,A1)
 def T(x,y):return dot(x,y)-x[-1]*y[-1]-dot(n,x)*dot(n,y)
 wedge=m*w-l*o
 spin=m*T(B0,B1)-l*T(B0,A1)-o*T(A0,B1)+w*T(A0,A1)
 rho=(h*k+dot(u,v)+wedge)/4
 jj=-(h*k-dot(u,v)+T(u,v)+wedge-spin)/2
 assert omega2>((E-G)*(E-G)) and omega2>((F-H)*(F-H)),(omega2,E,G,F,H,d,Q)
 ret=Z*((1/(omega2-((E-G)*(E-G)))+1/(omega2-((F-H)*(F-H))))/2)
 if variant=="damp":ret/=((1+d)*(1+d))
 if variant=="lattice":
  def line(x):
   q=2*(x*a/2).sinh()/a
   assert d-q*q>0
   return 1/(d-q*q)
  ret=(line(E-G)+line(F-H))/2
 constant=f*g/((h*k).sqrt()*8)
 return -constant*rho/d, constant*jj*(rv+sv)*(rw+sw)/4*ret

def construct(n,N,P,a,R=A(2),variant="base"):
 states=modes(n,N,A(P),a,R)
 nn=len(states); H,C,T=(arb_mat(nn,nn) for _ in range(3))
 phi=arb_mat(nn,1)
 for i,si in enumerate(states):
  u=si[0]
  H[i,i]=u[1]+u[2];phi[i,0]=u[7]*(u[3]*len(si)).sqrt()
  for j in range(i+1):
   sj=states[j]
   v=(A(len(si))/len(sj)).sqrt()
   vals=[kernel(u,p,a,variant) for p in sj if p is not u]
   C[i,j]=C[j,i]=v*sum(x[0] for x in vals)
   T[i,j]=T[j,i]=v*sum(x[1] for x in vals)
 return H,C,T,phi
