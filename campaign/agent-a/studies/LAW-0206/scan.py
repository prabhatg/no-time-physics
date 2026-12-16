import sys
sys.path[:0]=['pair','vacuum']
from flint import fmpq as R
from score import paired,tower,B,pol
from line import show,G,spectrum,D as lineD
from cuts import loop
from pair import build,decomposition,solve,pole_energy,A,ctx,q
import z3 as z
ctx.prec=192
u,t,x,y=z.Reals('u t x y')
def no(*cs):
 s=z.SolverFor('QF_NRA')
 s.add(*cs)
 assert s.check()==z.unsat
no(u>0,z.Or(u<z.RealVal('.497'),u>z.RealVal('.503')),t*u*u==1,t+1/16>=z.RealVal('.99')*65/16,t+1/16<=z.RealVal('1.01')*65/16)
no(u>=0,u<=1,1-z.RealVal('1.99')**2*u**2/4-u*(1-u)<=0)
no(x>0,x<y,y<=1,t>1,t<=4,t>=y+1,(t*t-y*y-1)**2-4*y*y>=(t*t-x*x-1)**2-4*x*x)
print('D0 bracketing, positive denominator and phase order unsat')
def overlap_width(tag,lo,hi):
 m=A(tag)/100
 d=sum((8*(r*r+1).sqrt()*r*r*2*b/10/A.pi()**2)/(4*(1+r*r)-m*m)**2
       for i in range(10) for b in [A(2*i+1)/20] for r in [2*b*b])
 res=A(0)
 for j in range(2):
  a=hi;b=A(1) if j else hi
  if (a+b).contains(m):
   assert tag==150 and ((a==A(".75") and j==0) or (a==A(".5") and j==1))
   continue
  if a+b>m:continue
  assert a+b<m
  g=q*loop(m,lo,A(1) if j else lo)/(2*A.pi()**2*4**j)
  h=(m*m-(a+b)**2)*(m*m-(a-b)*(a-b))
  res+=(1+j)*g*g*h.sqrt()**3/(64*A.pi()*m**3)
 return res/d/(2-m)
bound=overlap_width(199,A('.497'),A('.503'))
assert bound>A('.01')
show('shallow width fraction floor',bound)
def p(k,mu):
 Q=k*k
 extra=sum(paired(Q,a*a,A(1)/2,1,True) for a in (mu,A(1)))
 assert extra.overlaps(Q/B*sum(pol(4*Q/(a*a))-pol(Q/(a*a)) for a in (mu,A(1))))
 return sum(paired(Q,x,s,d) for x,s,d in tower)+extra
def cross(mu):
 lo=A('.125');hi=A('.5');planck=(B/(2*A.pi())).sqrt()
 for i in range(65):
  k=(lo+hi)/2;val=p(k,mu)
  if val>A('.05'):hi=k
  else:assert val<A('.05');lo=k
 assert p(lo,mu)<A('.05')<p(hi,mu)
 return lo.union(hi)/planck
def move(M,n,N,Ps):
 rest=None;refs={}
 for P in [0]+Ps:
  D,V,W,f=build(n,N,M,P)
  rest,df,*_=decomposition(D,V,W,f,n,M,rest)
  H=D+V+W;src=f+df
  for tag in [150,199]:
   m=A(tag)/100
   if not P:
    refs[tag]=solve(H,src,m)
    continue
   cost,ref=refs[tag]
   E=pole_energy(H,src,cost,True)
   b,d=solve(H,src,E)
   assert b.contains(cost)
   T=(A(4)+P*P).sqrt()
   gap=(T-E)/(T-(m*m+P*P).sqrt())-1
   r=ref/d-1
   assert all(abs(x)<A('.01') or abs(x)>A('.01') for x in [gap,r])
   print('P,m,n',P,tag,n,gap.str(10),r.str(10),int(max(abs(gap),abs(r))<A('.01')),flush=True)
for M in (R(4),R(2),R(3,2),R(4,3),R(5,4),R(8,7)):
 mu=A(1/M)
 ms=[(mu*mu,A(1)),(A(1),A(1)/16)]
 print('μ',1/M,flush=True)
 show('D0 ratio, Γ ratio, p, paired k*/MP',lineD(ms,0)/lineD(spectrum(),0),G(ms,A('2.25'))/G(spectrum(),A('2.25')),p(A('.25'),mu),cross(mu))
 show('width fractions deep and shallow',*[overlap_width(tag,mu,mu) for tag in [150,199]])
 if M<2:move(M,10,26,[5,6,8])
 if M==R(5,4):
  for n,N in ((6,14),(14,26)):move(M,n,N,[6])
