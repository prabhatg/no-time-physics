from flint import arb,ctx
import numpy as np
from fractions import Fraction as Q
ctx.prec=180
def show(*args):
 print(*[x.str(12,radius=False) if isinstance(x,arb) else x for x in args])
# analytic stability via Routh, cross-check roots via eigenvalues in scaled time
for k in [.1,1.,10.]:
 for b in [0.,.04]:
  for a in [-.01,0.,.01]:
   roots=np.linalg.eigvals(np.array([[0.,1.,0.],[-b*k*k,0.,-k*k],[a,0.,-1.]]))
   assert max(abs((r+1)*(r*r+b*k*k)+a*k*k) for r in roots)<1e-8
   growth=max(r.real for r in roots)
   assert (growth>1e-8)==(a>0 or a < -b)
   print('kcτ b a maxRe',k,b,a,'%.8f'%(0 if abs(growth)<1e-10 else growth))
# homogeneous instantaneous barotrope. rho0=1, V0=.7
def V1(a):
 return (7-3*a*( (8**(1+a)-1)/(1+a) ))/10
lo,hi=arb(0),arb(1)
for _ in range(100):
 mid=(lo+hi)/2
 if V1(mid)>0:lo=mid
 elif V1(mid)<0:hi=mid
 else:raise AssertionError
assert V1(lo)>0 and V1(hi)<0
show('barotropic slope and c_s/c',lo,lo.sqrt())
print('bracket',lo.str(30),hi.str(30))
# finite response near the thermal null
A=arb
rho=A(1000)
t0=A(277)*4200*rho
h=rho*299792458**2
q=A(1)/250
K0=rho*1420**2
g=q/(1-q)
t=t0*(1-q)
K=K0+t0*q/(1-q)
ec=-(1+g)*t*q/h
D=K/t-g**2
assert D-q*(1+D)>0
assert (K-(1+g)**2*t*q-K0).contains(0)
assert (g-(1+g)*q).contains(0)
show('h t0 t A',h,t0,t,1+g)
show('eta_h eta_c ratio',-q,ec,ec/(-q))
show('D relaxed determinant',D,D-q*(1+D))
show('K0 Pa, ΔK, speed gain m/s, Γf',K0,K-K0,(K/rho).sqrt()-1420,g)
for w in [Q(0),Q(1,10),Q(1),Q(2),Q(10)]:
 # imposed compression cos, solve z + tau dz/dt = cos for z=C cos + S sin
 C=1/(1+w*w)
 S=w*C
 assert C+w*S==1 and S-w*C==0
 # normalized excess modulus relative to relaxed, positive loss
 print('omega*tau storage loss normalized',w,1-C,S)
 show('Δpressure per unit compression (Pa) and loss', (K-K0)*A(str(1-C)),(K-K0)*A(str(S)))
 if w==2:
  assert (1-C,S)==(Q(4,5),Q(2,5))
# lag mixtures with equal mean τ and identical static response
for w in (1,2):
 xs=[Q(w,2),Q(3*w,2)]
 print('equal mixture, two rates, loss',w,sum(x/(1+x*x) for x in xs)/2)
# work sideband and net thrust
for sign in [-1,1]:
 x=1+Q(sign,10000)
 print('extension',x-1,'switch pJ',10**6*(1/x-x))
for shape in [[0,1,2,1,0],[0,1,0,2,0]]:
 forces=[a-b for a,b in zip(shape,shape[1:])]
 print('pressure',shape,'forces',forces,'sum',sum(forces),'dipole',sum(i*f for i,f in enumerate(forces)))
 assert sum(forces)==0
# systematic boxes
lo1,hi1=Q(37,10),Q(41,10)
lo2,hi2=Q(43,10),Q(47,10)
print('T zero boxes degC',lo1,hi1,lo2,hi2,'gap',lo2-hi1)
assert hi1<lo2
