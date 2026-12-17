from boxes import *
import sympy as S
def verify(name,cond,*hyp,expect=z.unsat):
 s=z.SolverFor('QF_NRA');s.add(*hyp,cond)
 assert s.check()==expect
 print(name,expect)
def F(a):return z.RealVal(str(a))
def emit(name,x,n=12):print(name,box(x).show(n))
# t=-(1+e)u, r=-137*pi*e/[3(3-e)]
p,r,e=z.Reals('p r eps')
hyp=[p>=F(pi.lo),p<=F(pi.hi),3*(3-e)*r==-137*p*e]
def eps(x):return -9*x/(137*pi-3*x)
for name,l,h in [('design',Q('-.08'),Q('.08')),('first band',Q('-.011986924'),Q('.014885680')),('second',Q('.66568328'),Q('.69255589'))]:
 a,b=eps(h),eps(l)
 emit(name+' low',a);emit(name+' high',b);emit(name+' width',b-a)
 verify(name+' necessary',z.Or(e<F(a.lo),e>F(b.hi)),*hyp,r>=F(l),r<=F(h))
 verify(name+' sufficient',z.Or(r<F(l),r>F(h)),*hyp,e>=F(a.hi),e<=F(b.lo))
verify('universal fails',r<F('.08'),*hyp,e==-1)
verify('triplet fails',r<F('.08'),*hyp[:2],3*r==137*p)
verify('cancellation control',r==0,*hyp,e==0,expect=z.sat)
# same value at origin, residual finite derivatives restore any r
u,t,l=z.Reals('u t l')
verify('unconstrained finite step',r==1,u==1,t==-1,3*(4*u+t)*r==137*p*(u+t+l),*hyp[:2],expect=z.sat)
# general elimination use reference test j, g=u_j, a,b offsets of two sources
G,A,B,W,T=S.symbols('g a b K t')
P=G+W/(G+A);R=G+W/(G+B)
D=P-R-A+B;N=R*B-P*A
assert S.cancel(N-G*D)==0 and S.cancel((P*D-N)*(N+D*A)-W*D**2)==0
assert S.cancel(D-(B-A)*(1+W/((G+A)*(G+B))))==0
print('general two-source formula and denominator verified')
for g,a,b,k,t in [(1,1,2,Q(1,2),Q(1,5)),(0,1,-1,1,Q(1,4))]:
 def obs(h):return 1+Q((g+h)*t,k+(g+h)*g) if k+(g+h)*g!=0 else None
 print('source ratios',obs(a),obs(b))
# adversaries common orthogonal static coupling, moving y=0 with other static component
# test i=(1,1),j=(0,1), v=(1,0), K=1
ri,rj=Q(3,2),Q(1); k=t=1
assert k*(ri-2+1/rj)**2!=t*t*(ri/rj-1)
print('two-field mismatch',k*(ri-2+1/rj)**2,t*t*(ri/rj-1))
# Single massive triplet pair with common soft scalar mass, Qren chosen L=1
rho=Q('2.5e-11');d=Q('1.6e-5'); x=10**48;s2=10**24
# dV/dchi =12/64pi² * 4 x dlnM (x+s²)log(1+s²/x)
for S2 in (0,s2):
 a=Q(S2,x)
 L=Box(a-a*a/2,a)
 V=-3*137*d*x*(x+S2)*L/(4*pi)
 emit('soft colored threshold slope / rho, units 1e80',V/rho/10**80,16)
 assert (V.hi==0 if S2==0 else V.hi<-10**78*rho)
# history integral, fixed reference expansion. rigorous alternating/positive remainders
def atanh(q):
 def f(x):
  a=Q(0)
  for j in range(119,-1,-1):a=Q(1,2*j+1)+a*x*x
  return a*x
 return Box(f(q.lo),f(q.hi)+q.hi**241/(241*(1-q.hi**2)))
m=Q('.3');L=Q('.7');bary=Q('.05');cp=Q(9,13400);H=Q('7e-11')
J=2*atanh(root(L,2))/(3*root(L,2))
J3=(1-3*m*J/2)/(3*L)
for b in (42,18):
 N=4*pi*137/b
 v=-3*d*(N*L*J3+cp*bary*J)/2
 emit('same sign b='+str(b)+' v',v)
 emit('A in 1e-18/y',d*v*H*10**18)
 emit('1+w',2*v*v/(3*L),16)
 assert v.hi<0
# retained homogeneous term a_R^3 H_R sqrt3/H0, radiation normalization
R=Q('1e-4');aR=Q('1e-15')
emit('inflationary memory upper bound on |v|',root(3*R,2)*aR,23)
# extra trace/free energy source q_r rho_rad in a radiation dominated interval
aend=Q('1e-4')
emit('plasma transfer v0 per q_rad, radiation era only',-3*root(R,2)*(aend-aR)/2,19)
# calibration-independent rank test for three test bodies j,i,l and one source
g,h,t,b,k=S.symbols("g h t b k")
R1=(k+b*(g+t))/(k+b*g)
R2=(k+b*(g+h))/(k+b*g)
assert S.cancel((R1-1)*h-(R2-1)*t)==0
print('common source three tests cross-product 0')
