from flint import arb as A, acb as C, ctx
ctx.prec=104
def ticks(x):
 n=int((x*10**7).floor().unique_fmpz())
 assert A(n)/10**7<=x<A(n+1)/10**7
 return n

# Two compact intervals, y in [0,1] and y=r^-2 in [1,infinity].
# Integrate R1(v)*q/(v+q) where v=1+L² y². None denotes weight one.
def moment(L,p4,q=None):
 p=A(p4)/4
 def low(y,analytic):
  v=1+L*L*y*y
  r=1 if q is None else q/(v+q)
  return 2*L**3*y*y*r/(v.sqrt(analytic=analytic)*(1+y*y).pow(p,analytic=analytic))
 def tail(t,analytic):
  s=t**4;w=L*L+s
  r=1 if q is None else q*s/(w+q*s)
  return 4*L**3*t**(p4-5)*r/(w.sqrt(analytic=analytic)*(1+s).pow(p,analytic=analytic))
 b=sum(C.integral(f,0,1,abs_tol=1e-18,rel_tol=1e-18) for f in (low,tail))
 assert b.imag.contains(0) and b.real>0
 return b.real

def test(L,p4):
 p=A(p4)/4
 J=moment(L,p4)
 J2=A(3)/2
 J2=J2.gamma()*(p-1).gamma()/(p+A(1)/2).gamma()*(1-A(1)/L**2).hypgeom_2f1(p,A(3)/2,p+A(1)/2)
 assert J.overlaps(J2)
 print('moment',L,p4,ticks(J),ticks(J/A.pi()))
 # Verify both signs of the improved combination and the minimally coupled trace
 for y in [A(1)/L**2,A(1)/4, A(8), A(128)]:
  u=1+L*L*y
  R1=(1-1/u).sqrt()*(1+y)**(-p)
  z=y/(1+y)
  R3=R1*(1-1/u)*z.hypgeom_2f1(1,p,A(5)/2)
  ratio=R3/R1
  trace=9*R1-5*R3
  print('cuts',L,p4,int(u.unique_fmpz()),ticks(R1),ticks(ratio),ticks(trace),ticks(R1-R3))
  if u==2:assert R1>R3 and trace>0
  if y==A(1)/4:assert R3>R1 and trace>0
  if y>=8:assert R3>R1 and trace<0
  # Independent positive moment, integrate the first Abel step directly.
  def f(t,analytic):
   return t*t/(1+y*t*t).pow(p,analytic=analytic)
  direct=C.integral(f,0,1)
  assert direct.imag.contains(0)
  assert (3*((u-1)/u)**A('1.5')*direct.real).overlaps(R3)
 # X(4r)=E_R1 integral(0,1) r t²/(v+r t²) dt. Enclose by monotone cells.
 N=16
 cache={}
 def average(r):
  if r not in cache:cache[r]=moment(L,p4,A(r)/(N*N))/J
  return cache[r]
 lo=hi=None
 for r in [1,4,16,64,256]:
  w=r*L*L
  left=sum(average(w*i*i) for i in range(1,N))/N
  right=left+average(w*N*N)/N
  assert 0<left<right<1
  print('X',L,p4,r,ticks(left),ticks(right)+1)
  if r==1:lo=right
  if r==256:hi=left
 assert hi>A(1)/3 and lo<A(1)/3
for L in [8,16,64]:
 for p4 in [5,6,8]:test(L,p4)
