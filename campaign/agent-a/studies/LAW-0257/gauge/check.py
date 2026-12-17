import z3 as z
from flint import arb as A,ctx
from pathlib import Path
import numpy as np
def test(name,cond,r=z.unsat):
 s=z.SolverFor('QF_NRA');s.add(*cond);v=s.check()
 print(name,v)
 assert v==r
 if r==z.sat: print(s.model())
U,V=[(0,1,4,6),(0,1,3,7)]
def pairs(S):return sorted((i-j)%12 for i in S for j in S)
assert pairs(U)==pairs(V)
print('pair lags',pairs(U))
x,y,p,b,r,a,s,d=z.Reals('x y p b r a s d')
# On circle length 36 a common cone center can be put in [-5.9,41.9] after unwrapping.
def many(S,rad):
 return [x>=0,x<=36,sum(z.If(z.Or(*[z.Abs(x-3*i+off)<=z.RealVal(rad) for off in (-36,0,36)]),1,0) for i in S)>=3]
for tag,S in [('U',U),('V',V)]:test(tag+'Early',many(S,'3.9'))
test('U5',many(U,'5.9'))
test('V5',many(V,'5.9'),z.sat)
test('V4',many(V,'5.9')[:2]+[sum(z.If(z.Or(*[z.Abs(x-3*i+off)<=5.9 for off in (-36,0,36)]),1,0) for i in V)>=4])
test('rival_sign',[r==b*b,b!=0,y==-b,y*y==r,b!=y],z.sat)
test('cooperative',[x>=0,x<=.19,z.Or(3-7*x**4<=0,6-42*x**4<=0,6-210*x**4<=0)])
test('response_cap',[s>0,a>=s,b>=s,d>=s,12*a*b*d*(a+b+d)<36*s**4])
test('feedback',[x>=0,x<=12.5*(.028*x+1e-16),x>=2e-15])
def cert(bits):
 ctx.prec=bits
 # Endpoint Darboux bounds exploiting monotone compact profile.
 def bump(u):
  return (1-1/(1-(u/A('.9'))**2)).exp()
 N=2048
 step=A('.9')/N
 right=step*sum(bump(i*step) for i in range(1,N))
 assert right>A('.542') and right+step<A('.544')
 mass=A((right+step/2).mid(),(right.rad()+step/2).upper())
 assert mass>A('.542') and mass<A('.544')
 Y,P,H,J,T=map(A,['.19','.11','.004','.000031','5'])
 S=Y**3*P
 assert T*S*(1+2*J)<H and T*S*(2*H)<J
 heat=A('1e-12')*Y**3*(H*(1+J)+H*J)
 assert heat<A('1e-16')
 force=Y**3/4+heat
 assert 3*A('.1')*mass+T**2/2*force<Y and A('.1')+T*force<P
 assert (3*Y**2+7*Y**6)/4<A('.028')
 scalar=T**2/2*heat/(1-T**2/2*A('.028'))
 assert scalar<A('2e-15')
 s=(mass+A('.25')*bump(A('.25')))/20
 gap=36*s**4*A('.5')/36
 electric=gap/4-2*(Y**3*scalar+Y**4*J/4)
 assert electric>A('2.5e-7')
 print('bootstrap',bits,*[v.str(9) for v in (mass,heat,scalar,s,gap,electric)])
for bits in [128,192]:cert(bits)
rows=np.loadtxt('grid.log',skiprows=1)
assert np.all(rows[:,20:22]<1e-6)
diff=np.loadtxt('diff.log',skiprows=1).reshape(-1,3,11)
for i in [2,5]:
 assert abs(diff[i,0,4])<1e-9
 for t in [1,2]:
  assert np.all(abs(diff[i,t,5:7]/diff[i-1,t,5:7]-1)<.1)
  assert diff[i,t,6]<0
assert (diff[5,1:,5]>1e-7).all()
assert max(abs(diff[6:8,:,5]).flatten())<1e-20
assert np.allclose(diff[8:10,:,5:8],diff[4,:,5:8],rtol=1e-10,atol=1e-13)
assert np.allclose(diff[13,:,6],-diff[4,:,6],rtol=1e-10,atol=1e-13)
print('maximum drift and pump error',rows[:,20].max(),rows[:,21].max())
for bits in [128,192]:
 ctx.prec=bits
 s=A('.027')
 N=(3**8-3*2**8+3)*s**8/72
 window=N/32
 Y=A('.19');d=A('2e-15');B=A('1e-12')*A('.004')*(1+2*A('.000031'))
 errQ=4*Y*d
 errN=16*Y**7*d
 trace=-4*window+16*errQ+A('12.5')*(4*errN+64*Y**4*B)
 print('trace bound',bits,*[v.str(12) for v in (N,window,trace,-trace/3)])
 assert trace<A('-1e-12')
