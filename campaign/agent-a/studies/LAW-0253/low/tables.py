from flow import *
from flint import arb as A,ctx
import z3 as z
ctx.prec=110
# exact Hermite interpretation, binary64 knot data
for mode in [0,-1,1]:
 tr,T,en,_=bath(mode)
 x=tr.x
 ys=tr(x); ds=tr(x,1)
 n=np.searchsorted(x,13**4/.98+1)
 assert x[0]>.0000000021 and abs(T(x[0])-.005)<1e-14
 for i in range(n):
  a,b,c,d,r,t=map(A,map(float,(x[i],x[i+1],ys[i],ys[i+1],ds[i],ds[i+1])))
  w=b-a; slope=(d-c)/w
  p=r+t-2*slope; q=3*slope-2*r-t
  assert w>0 and w/a<A('.002')
  assert abs(r)+3*abs(p)+2*abs(q)<A('.33')
  assert c>=0 and c/a<A('.29')
  assert (6*abs(p)+2*abs(q))*b/w < (1 if a>=1 else 112)
 print('Arb Hermite cells',mode,n)
u=A(169)/(A(3).sqrt()*A('2.435e18')*A('4e-12'))
assert u<A('.0000101') and (A(13)**4/A('.98')/A('2.1e-9')).log()/A('3.5')<9
assert 5*u*A('4.545').exp()<A('.005')
cut=(A(9)**4/A('1.03')).log()/A('4.01')
assert (-A('1.5')*cut).exp()<A('.04')
# Gronwall integral, relative to b0
growth=(4*u+20*u*u)/A('2.99')
drive=A('1.002')*(32+18*(1+112*A('.04')))*u/A('1.485')
high=(((A('1.00003')+drive/A('3.5'))*growth.exp())**2/A('.99998'))
low=((A('.99997')/growth.exp()-drive/A('3.5'))**2/A('1.00002'))
assert high<A('1.001') and low>A('.999')
print('Arb action ratio outer endpoints',low,high)
H,V,Y,B=z.Reals('H V Y B')
base=[H>=0,B>=0,B<=1/1000000000,Y>=-B,Y<=B,V<=.005+4.01*H*B,V>=-.005-4.01*H*B]
# B bounds both b and |Y|, V=v/sqrt(b)
for cond,expect in [(z.Or(H<=.99,H>=1.01),z.unsat),(H==1,z.sat)]:
 sl=z.SolverFor('QF_NRA')
 sl.add(*base,1<= (1+Y)*H**2+H*V,(1+Y)*H**2+H*V<=1.00001,cond)
 ans=sl.check();print('Z3 H',ans);assert ans==expect
def score(G=11,m=5,mode=0,L=1.,detail=False):
 tr,T,en,_=bath(mode)
 E=G**4/L
 s=lambda e:(4*e-tr(e))/(3*T(e))
 ratio=3*(G**2/(sqrt(3)*M*m*1e-12))**2*T(E)*(1-tr(E)/(4*E))/target
 if detail:
  print('G m mode L T trace/rho ratio',G,m,mode,L,*('%.11g'%v for v in [T(E),tr(E)/E,ratio]))
  e=np.geomspace(tr.x[0],E,4001)
  N=cumulative_simpson(1/(4-tr(e)/e),x=np.log(e),initial=0)
  print('max |entropy drift| %.4g'%max(abs(np.exp(3*(N[-1]-N))*s(e)/s(E)-1)))
  for temp in [.155,.005]:
   e=en(temp)
   print('T N cold/rad',temp,'%.10g'%(log(s(E)/s(e))/3),'%.10g'%(target*ratio*s(e)/e))
 return ratio
print('ideal ratio',3*(11**2/(sqrt(3)*M*5e-12))**2*11*(30/(106.75*pi*pi))**.25/target)
assert score(detail=True)>1.01
for m in [4,5,6]:
 for mode,L in [(0,1.),(-1,1.),(1,1.),(0,.98),(0,1.02)]:
  if m!=5 and (mode or L!=1):continue
  if m!=5 or mode or L!=1:score(11,m,mode,L,True)
  def R(g):return score(g,m,mode,L)
  a,c,b=[brentq(lambda G:R(G)-k,9,13) for k in [.99,1,1.01]]
  print('m mode L endpoints roots fraction slope',m,mode,L,*('%.9g'%x for x in (R(9),R(13),a,c,b,(b-a)/4,log(R(c*exp(.00001))/R(c*exp(-.00001)))/.00002)))
# Additional post-score stress. Saturate a Yukawa open channel with one Dirac pair.
x=z.Real('x')
for limit,expected in [(.186,z.unsat),(.185,z.sat)]:
 sl=z.SolverFor('QF_NRA')
 sl.add(x>=0,x<=1,x*x*(1-x)**3>z.RealVal(str(limit))**2)
 ans=sl.check();print('Z3 Yukawa',limit,ans);assert ans==expected
mI=A('.096')
R=A('.186')*mI**3/(32*A.pi()*7000**2*A('5e-12'))
hot=R*mI/(4*A(4))
print('Arb cold, T>=4 GeV upper rates/m',R,hot)
assert R<A('.0067') and hot<A('.000041')
# Last 20% removal (80 -> 99%) from near-rest quanta at T>=4
assert A(20).log()/hot>73000
