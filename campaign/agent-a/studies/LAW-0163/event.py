"""Two independent channels. Exact second moments, private cap, erased packets."""
from collections import defaultdict
from contextlib import redirect_stdout
import io
with redirect_stdout(io.StringIO()):
 from cosmic import F,I,pi,atanh,cp,sqrt
import z3 as z

Y=F('-6.8')
def report(s,x,n=10):
 if not isinstance(x,I):x=I(x)
 print(s,x.outer(n))
for k in [F('-6.95'),F('-6.98')]:
 a=Y/k
 c=(F('-8.78')+cp)*a
 assert (F('-5.95')-k-F('2.83')+cp)*a==c-Y
 print('K, A, C, E2/Cs, C/Y',k,a,c,c-Y,c/Y)
 report('C in 1e-18/y',c)
 report('E2/Cs',c-Y)
 report('C/Y',c/Y)
 if k==F('-6.95'): target=c/10**18
# Verify polynomial identities by searching for violations over the reals.
x,h,u,v,m,r,s,t,g,j,a,b=z.Reals('x h u v m r s t g j a b')
def prove(name,formula,*given):
 test=z.SolverFor("QF_NRA")
 test.add(*given,z.Not(formula))
 assert test.check()==z.unsat
 print(name,'unsat')
prove('free WKB zero phase',(-r)*r+s*s==0,r*r==s*s)
prove('A mean', (x+1)**2+(x-1)**2-2*x*x==3-1)
prove('B mean',4*((x+1)**2+(x-1)**2-2*x*x)==(4-4*h)+(4+4*h))
prove('B local variance',(8*x+4*h)**2==64*x*x+64*x*h+16,h*h==1)
prove('T619 scaled by 3',(2*(2*m)**4+10*(2*m)**2)+(32*m**4+208*m**2-192*m)==4*(2*m)**4+62*(2*m)**2-96*(2*m))
prove('two-copy',(r*r+s*s-2*a*b)-(r*r-a*a+s*s-b*b)==(a-b)**2)
prove('local subtraction',((g*r-r)**2+(g*s-s)**2)*2-((g*r-r)+(g*s-s))**2==(g-1)**2*(r-s)**2)
prove('moving gain',j*v-g*u==g*(v-u)+(j-g)*v)
prove('common detuning cancels',((a+t)-(b+t))==a-b)
# path integer counts include headings, motor and exit. Sum reward, square of sum, sum of squares.
def walk(B,L=8,D=64):
 m=L//2 if B else L
 states={(0,h):[1,0,0,0] for h in (-1,1)}
 denom=2
 inverse=F(0)
 steps=F(0)
 done=[F(0)]*4
 for i in range(D):
  steps+=F(sum(w[0] for w in states.values()),denom)
  nxt=defaultdict(lambda:[0]*4)
  denom*=2 if B else 4
  for (x,h),(n,e,f,k) in states.items():
   for u in (-1,1):
    for r in ([4-4*h*u] if B else [3,-1]):
     w=nxt[x+u,u]
     for d,o in enumerate([n,e+n*r,f+2*r*e+n*r*r,k+n*r*r]): w[d]+=o
  for u in (-1,1):
   inverse+=F(nxt[u*m,u][0],denom*(i+1))
   for d,o in enumerate(nxt.pop((u*m,u),[0]*4)):done[d]+=F(o,denom)
  states=nxt
 partial=[F(sum(w[d] for w in states.values()),denom) for d in range(4)]
 p,E,M,H=[a+b for a,b in zip(done,partial)]
 assert p==1 and E==steps*(4 if B else 1) and H==steps*(32 if B else 5)
 assert E==done[0]*L**2+sum(F(w[0]*x*x,denom) for (x,h),w in states.items())*(4 if B else 1)
 keep=F(15,16)
 print('A' if not B else 'B','exact done,partial [p,r,r^2,sum squares]',done,partial)
 for name,value in [('attempts',steps),('complete kept',done[0]*keep),('partial kept',partial[0]*keep),
  ('complete erased',done[0]/16),('partial erased',partial[0]/16),('mean kept complete conditional',done[1]/done[0]),
  ('complete per start retained',keep*done[1]),('all per start retained',keep*E),
  ('raw var normalized',M/(keep*E*E)-1),('subtracted var/q normalized',H/(keep*E*E))]:
  report(name,value)
 return steps,E,H/(keep*E*E),done[0]*keep,(inverse+partial[0]/D)/keep
A,B=walk(False),walk(True)
assert A[1]!=B[1]
report('complete kept pair',A[3]*B[3])
report('all kept packets naive difference per start',F(15,16)*(A[1]-B[1]))
ln2=2*atanh(I(F(1,3)))
work=F(1380649,10**29)*300*ln2
report('J/bit',work,31)
report('J capped pair, Ramsey blanks',(A[0]+B[0])*work,29)
report('J uncapped pair, Ramsey blanks',80*work,29)
def noise(nu):
 gain=2*pi*nu/1000
 return I(1)/(gain*gain)
qA,qB=map(noise,[642*10**12,9192631770])
report('q3',qA,36)
report('qCs',qB,27)
ideal=(5*qA+8*qB)/64
finite=A[2]*qA+B[2]*qB
report('ideal variance after subtraction',ideal,26)
report('finite variance after subtraction',finite,26)
report('ideal sd',sqrt(ideal),20)
report('finite sd',sqrt(finite),20)
report('ideal independent pairs at SNR 1, reference exact',ideal/(target*target),0)
# A common private-reference error copied to both rails is an inadmissible control.
pairs=[(a,b) for a in (-1,1) for b in (-1,1)]
assert sum((a-b)**2 for a,b in pairs)==8 and sum((a-a)**2 for a,b in pairs)==0
print('unit-bit MSE independent 2, illegally copied 0')
# order-one estimate with specified tP. Certify bound on 2(tP/T)^(4/3)
def jitter(T):
 w=F(8)*(F(539,10**46)/T)**4
 lo,hi=0,10**30
 while hi-lo>1:
  mid=(lo+hi)//2
  if F(mid,10**70)**3<=w:lo=mid
  else:hi=mid
 assert F(lo,10**70)**3<=w<F(hi,10**70)**3
 print('two-reference variance at T seconds',T,lo,hi,'x 10^-70')
jitter(1)
jitter(F(64,1000))
keep=F(15,16)
for name,W in [('E3',A),('Cs',B)]:
 optimum=1/(W[0]*keep)
 report(name+' E[1/T]/p',W[4])
 report(name+' optimum at quadrature',optimum)
 report(name+' motor/optimum',W[2]/optimum)
 print('average beats motor?',W[4]<W[2])
 assert optimum<=min(W[4],W[2])
assert B[2]*B[0]*keep>=2
report('optimum finite variance',(qA/A[0]+qB/B[0])/keep,26)
