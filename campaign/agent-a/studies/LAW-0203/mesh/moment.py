from flint import arb as A,ctx
ctx.prec=135
def rule(w,m,ts):
 assert sum(w)==sum(a*b for a,b in zip(w,m))==0
 rows=[]
 for t in ts:
  for c,x in zip(w,m):
   M=6*t*t+A(x)
   r=6*t*t/M
   a=c*t**7/(M*M*M.sqrt())
   N=int(80*float(M)/float(x))+10
   d=(N+3)*r/(N+1)
   assert d<1
   err=abs(a)*2*(N+2)*(N+1)*r**N/(1-d)
   assert err<A('1e-6')
   rows.append([N,a,r,A(0,err.upper()),A(0,err.upper())])
 return rows
def step(q,n):
 a,b,c,d=q
 return b,(a+2*c)*n/(3*(n+1)),(2*b+d)*n/(3*(n+2)),c*n/(n+3)
def solve(rows):
 q=[A(1),A(0),A(0),A(0)]
 q=step(q,1)
 rows.sort(key=lambda r:r[0],reverse=True)
 for rr in rows:rr[1]*=rr[2]*5/2
 todo=rows.copy()
 for n in range(1,rows[0][0],2):
  u=step(q,n+1);v=step(u,n+2)
  h=2*(q[1]-q[3]-3*u[2]/(n+1))
  j=3*(u[2]-u[0]+6*v[1]/(n+2))/(n+1)
  while todo[-1][0]<=n:
   todo.pop()
   if not todo:return
  for rr in todo:
   N,a,r,b,c=rr
   rr[3]=b+a*h;rr[4]=c+a*j
   rr[1]=a*r*r*((2*n+5)*(2*n+7))/(4*(n+1)*(n+2))
  q=v
def tick(x):
 return [int((x*10**9).lower().floor().unique_fmpz()),int((x*10**9).upper().ceil().unique_fmpz())]
ts=[2,4,8,16,32,64]
w=[5,-8,3];x=[1,4,9]
L=sum(c*b*A(b).log() for c,b in zip(w,x))/(24*A.pi()**2)
r=rule(w,x,ts)
solve(r.copy())
for t in ts:
 z=r[:3];r=r[3:]
 a,b=(sum(rr[i] for rr in z) for i in [3,4])
 assert a>b>0
 assert abs(b/a-1)<A('.01') or abs(b/a-1)>A('.01')
 print(t,*[j for v in (a,-b,-b/a,A(32).sqrt()*a) for j in tick(v)],int(abs(b/a-1)<A('.01')))
print('limit',*tick(L),*tick(L*A(32).sqrt()))
