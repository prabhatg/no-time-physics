from cuts import *
from math import comb
T,g=alloc()
u=common(T)
z=totals(u)[1]
def form(q,r):
 c=z0-z+calc(u,lambda t,T,J:t*J/((t+q)*(t+r)))
 h=calc(u,lambda t,T,J:q*r*J/((t+q)*(t+r)))
 assert (q*c+h).overlaps(q*Z(u,q)) and (r*c+h).overlaps(r*Z(u,r))
 if q*r>0:assert h>0
 else:assert h.contains(0)
 return c,h
print('lower ticks 1e-10, k X z/z0 pair shear-minimax-error')
for k in [A(1)/v for v in (16,8,4,2,1)]+[A('.2853004142675')]:
 q=k*k
 show('wave',k,X(u,q),Z(u,q)/z0,diff(u,k),diff(u,k)/5)
print('Q R C H H/K(Q), projected V, fractional projected shift relative to Maxwell')
for i,j in [(0,4),(1,1),(1,4),(4,16),(16,64),(64,256)]:
 q=A(i)/16;r=A(j)/16
 c,h=form(q,r)
 # Orthogonal momenta. n along the transverse sum of directions
 # contract nn minus untouched spatial normal to k,p and photon polarization
 f=2*q*r/(q+r)
 show('vertex',q,r,c,h,h/(q*Z(u,q)) if q>0 else A(0),c*f,c/z0-1)
print('criterion, k, k/MP')
for name,func,v in [('X',lambda k:1-X(u,k*k),A('.01')),('z',lambda k:1-Z(u,k*k)/z0,A('.01')),('pair',lambda k:diff(u,k),A('.05'))]:
 k=solve(lambda x:func(x)-v,0,4,55)
 show(name,k,k/MP)
print('Z=12,24,36,48,60 for L=.5')
L=A(1)/2
p=sum((-1)**i*comb(4,i)*(12*(i+1))**2*X(u,12*(i+1)/(L*L)) for i in range(5))
assert p>0
show('five-wave',p)
def exponential(kind):
 v=A(0)
 for a,s,d in rows:
  def integrand(y,ana):
   t=a+y*y
   b=y/t.sqrt(analytic=ana)
   T=((s-2*d)*b**5+5*d*b**3)/30
   J=((s-2*d)*b**3+6*d*b)/3
   return 2*y*(-t/16).exp()*[T,t*T,J/t][kind]
  w=C.integral(integrand,0,32,rel_tol=1e-25,abs_tol=1e-25)
  assert w.imag.contains(0)
  r=A(a+1024)
  bound=16*(r+16)*(-r/16).exp()*(s+4*d)
  v+=w.real+A(0,bound)
 return v
v,n,j=[exponential(i) for i in range(3)]
show('exponential cost, cost/B, rate, current, spacing',v,v/B,n,j,1/n.sqrt().sqrt())
