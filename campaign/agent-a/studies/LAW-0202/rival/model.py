from flint import arb as A,ctx
from itertools import product
ctx.prec=240
a=A.pi()/4
h=A(1)/8
L=A(3)/25
q=A(1)/8
N=6
def target(p):
 return 1-(-h*((A(p*p)+1).sqrt()-1)).exp()
def ticks(x,s=10**12):
 return (int((x*s).lower().floor().unique_fmpz()),int((x*s).upper().ceil().unique_fmpz()))
s=A(2).sqrt()/2
# c1+2c2=t2, (1-s)c1+c2+2c4=t1, c1+4c2+16c4=h/a².
# eliminate c2,c4.
t,u=target(1),target(2)
c1=(h/a**2+2*u-8*t)/(8*s-5)
c2=(u-c1)/2
c4=(t-(1-s)*c1-c2)/2
b3=(h/a**2-4*t)/(9-4*(1+s))
b2=t-(1+s)*b3
jumps=[{1:c1,2:c2,4:c4},{2:b2,3:b3}]
for j in jumps:
 assert all(c>0 for c in j.values()) and sum(j.values())<A(14)/100
 assert (sum(k*k*c for k,c in j.items())*a*a-h).contains(0)
def kappa(i,p):
 if p==0:return A(0)
 v=sum((1-(a*p*k).cos())*c for k,c in jumps[i].items())
 if p==1 or p==2 and i==0:assert (v-target(p)).contains(0)
 assert 0<v<A('.28')
 return v
def matrix(i,p):
 return [1-kappa(i if j>=3 else 0,p)-(1 if j in [0,5] else 2)*L for j in range(N)]
def step(D,x):
 return [d*y+L*((x[j-1] if j else 0)+(x[j+1] if j+1<N else 0)) for j,(d,y) in enumerate(zip(D,x))]
# Number of eigenvalues strictly above c via the pivots of cI-T.
def above(D,c):
 b=c-D[0]
 assert abs(b)>0
 m=int(b<0)
 for d in D[1:]:
  b=c-d-L**2/b
  assert abs(b)>0
  m+=int(b<0)
 return m
def eigen(i,p):
 D=matrix(i,p)
 lo=A(0);hi=A('1.5')
 assert above(D,lo)==6 and above(D,hi)==0
 for _ in range(150):
  mid=(lo+hi)/2
  if above(D,mid)>0:lo=mid
  else:hi=mid
 assert above(D,lo)==1 and not above(D,hi)
 x=(lo+hi+A(0,hi-lo))/2
 u=[A(0),A(1)]
 for d in D[:-1]:
  u.append((x-d)*u[-1]/L-u[-2])
 assert all(a>0 for a in u[1:])
 w=1/sum(y*y for y in u)
 E=1-x.log()/h
 if not i or p in [0,1]:
  assert (x-(1-kappa(0,p))).contains(0) and (6*w-1).contains(0)
 return x,E,w
def green(j):
 modes=[(1-(a*i).cos()) if i else A(0) for i in range(8)]
 return sum((a*j*x).cos()/(2*(modes[x]+modes[y]+modes[z]))
            for x,y,z in product(range(8),repeat=3) if x+y+z)/512
if __name__=='__main__':
 for i,j in enumerate(jumps):
  for k,c in j.items():print('jump',i,k,*ticks(c))
 for j in [1,2,3,4]:
  W=q*(green(0)-green(j))/a
  assert W>0
  print('work',j,*ticks(W))
 self=q*green(0)/a
 assert self<.04
 print('Coulomb envelope',*ticks(self))
 energies={}
 for i in range(2):
  for p in range(5):
   x,E,w=eigen(i,p)
   energies[i,p]=E
   print('pole',i,p,*ticks(x),*ticks(E),*ticks(w))
   if p==2:
    assert w>A('.01')
    speed=(E**2-1).sqrt()/2
    print('speed',i,*ticks(speed))
    if i:assert speed<A('.99')
    else:assert speed.contains(1)
 def abs8(i):return abs((i+4)%8-4)
 for P in [0,2,4]:
  highs=[]
  for i in range(2):
   pairs={tuple(sorted([abs8(k),abs8(P-k)])) for k in range(8)}
   cuts={z:energies[i,z[0]]+energies[i,z[1]] for z in pairs}
   win=min(cuts,key=cuts.get)
   assert all(cuts[win]<e for j,e in cuts.items() if j!=win)
   print('pair',P,i,*win,*ticks(cuts[win]),ticks(cuts[win]-self)[0],ticks(cuts[win]+self)[1])
   highs.append(cuts[win])
  if P<4:assert (highs[0]-highs[1]).contains(0)
  else:assert highs[0]-highs[1]>2*self+2
