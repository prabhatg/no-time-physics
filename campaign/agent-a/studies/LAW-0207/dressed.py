from pole import *
import sys
sys.path.insert(0,'pair')
from elastic import raw,static,q
import z3 as z
x,h,y=z.Reals('x h y')
s=z.SolverFor('QF_NRA')
s.add(x>=0,x<1,y>0,y*(1-x)==1,h==y*y-1,h*(1-x)**2!=x*(2-x))
assert s.check()==z.unsat
s=z.SolverFor('QF_NRA');s.add(1+2*x>0,1+2*x+x*x+y*y<=0)
assert s.check()==z.unsat
print('Taylor derivative remainder majorant and positivity unsat')
ctx.prec=160
join(e2,q)
def moments(M):
 I=q/(16*pi*pi)*(static(M)[0]+static(1)[0]/16)
 def avg(b):
  return tuple(q/(16*pi*pi)*(x+y/16) for x,y in zip(raw(b,M),raw(b,1)))
 v=A(0);old=avg(v)
 totals={(t,i):[A(0)]*5 for t in (150,199) for i in (1,2)}
 for U in (12,20,36):
  Y=(1-4/A(U)).sqrt();size=3072 if U==12 else 768
  for step in range(size):
   w=v+(Y-v)/(size-step)
   a,b,c=avg(w)
   j,k,l=[z.union(u) for z,u in zip((a,b,c),old)]
   r=(v*v).union(w*w)
   Re=2*(1+r)*(j+k-l)+4*I
   def im(n):
    if step==0 and U==12:return A(0).union(4*n*n*w/(1-w*w))
    return ((1+4*n*n*r/(1-r)).log())/v.union(w)
   Im=q/(16*pi)*(1+r)*(im(M)+im(1)/16)
   assert 1+2*Re>0
   for tag in (150,199):
    n=(A(tag)/100)**2
    D=4-n*(1-r)
    W=4*r/(pi*pi*(1-r)*D*D)*(w-v)
    for i,H in enumerate((2*Re,2*Re+Re*Re+Im*Im),1):
     L=totals[tag,i]
     a0=W*H
     L[-1]+=abs(a0)
     for m in range(4):
      L[m]+=a0
      a0*=(1-r)/D
   old=(a,b,c);v=w
  yield U,totals
def case(m,mom,Z):
 n=m.n
 mid=mom[0].mid()+Z
 center=m.solve(Z=mid)[0].mid()
 def F(s):
  ds=series(s)-n
  y=sum(m.components(s))-m.rest+ds*Z
  for k in range(4):y+=mom[k]*(ds**(k+1))
  x=abs(s-n)/(4-n)
  assert x<A('.02')
  f=mom[4]*x**4
  e=f*abs(s-n)/(1-x)
  g=f*(5-4*x)/((1-x)**2)
  return [y[i]+C(A(0,r),A(0,r)) for i,r in enumerate((e,g))]
 for _ in range(3):
  value,deriv=F(center)
  center=(center-value.mid()/deriv.mid()).mid()
 v,d=F(center);d=d.mid()
 radius=(abs(v/d)*A('1.15')).upper()
 disk=center+C(A(0,radius),A(0,radius))
 assert disk.imag<0
 v1,d1=F(disk)
 lip=abs(1-d1/d)
 assert abs(v/d)+radius*lip<radius,(lip,radius)
 assert v1.contains(0) and d1.real>0
 E,g=width(disk);f=g/(2-m.m)
 print('elastic-root',m.tag,m.j,m.U,int(Z>0),*[a.str(10) for a in (mom[0],f,d1.real,d1.imag,lip)],'pass' if f<A('.01') else 'fail' if f>A('.01') else 'unresolved')
 if m.U==20:
  for P in [5,6,8]:
   T,G=width(disk,P)
   assert (T*G).overlaps(E*g)
   assert abs(G*(n+P*P).sqrt()/(g*m.m)-1)<A('.01')
 return disk,d1
if __name__=='__main__':
 for j in [2,4]:
  for U,D in moments(j):
   for (tag,i),a in D.items():
    print('prescription',i,flush=True)
    model=Model(tag,j,U)
    for Z in (A(0),A('.04')):case(model,a,Z)
