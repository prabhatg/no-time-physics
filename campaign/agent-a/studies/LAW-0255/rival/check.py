import z3 as z
from flint import arb as R,ctx
def test(label,expect,*args):
 s=z.SolverFor('QF_NRA')
 s.add(*args)
 result=s.check()
 print(label,result)
 assert result==expect
 if result==z.sat:print('witness',s.model())
B,M,p,y,c,s,g,q,v,u,L,w,r,D,W,H=z.Reals('B M p y c s g q v u L w r D W H')
test('heat_law',z.unsat,g>0,L>0,M*L==16*g*q*q,32*p*(y**3*((1-y**4)/4-g*q))-8*y**3*p*(1-y**4)+32*g*q*(y**3*p-q)+32*g*q*q!=0)
test('trace',z.unsat,B>=.99,M>=0,B+M-3*(-M)<.99)
test('passive_total_while_reversing',z.sat,B>0,M>0,g>0,L>0,M*L==16*g*q*q,q<0,u>0,32*g*q*u<0)
test('phase_pair',z.sat,v*v+w*w==1,r*r+s*s==1,v*v-w*w>0,r*r-s*s<0)
test('no_local_symbol',z.unsat,q>0,q<1,L>1,q*(L*L+1)==L*L+q*q)
test('spacelike',z.unsat,w>0,c>w,r>=0,w*w==r*r+c*c)
test('no_real_pole',z.unsat,g>0,L>0,w>0,L*(1-w*w)==0,w*(1+g*L-w*w)==0)
test('squared',z.unsat,y>=0,y<=1, u>=0,u*u==y*y*(1-y)**3,u>=.186)
test('possible',z.sat,y==.4,u>=0,u*u==y*y*(1-y)**3,u>.185)
for bits in (128,192):
 ctx.prec=bits
 pi=R.pi()
 m=R('10.7819495619'); v=R('1180484.28888')
 g=R('.3');L=R(100)
 gv=m*m/(64*pi*v*v)
 cutoff=(g*64*pi/m**2).sqrt()
 fermion=m*m*R('.186')/(32*pi*v*v)
 print('precision',bits,'vacuum width, multiplicity, inverse effective coupling GeV, Dirac bound',*(a.str(10) for a in [gv,g/gv,1/cutoff,fermion]))
 assert g/gv>R('7.2e11') and fermion<R('1.55e-13')
 assert m/m*R('.1')*2*R(619)>m
 # cubic at -x, monotone decreasing for x>99
 def P(x):return -x**3+L*x*x-(1+g*L)*x+L
 lo=R('99.6991');hi=R('99.6992')
 assert P(lo)>0 and P(hi)<0
 x=lo.union(hi)
 damp=(L-x)/2
 freq=(L/x-damp*damp).sqrt()
 print('damping frequency',damp.str(8),freq.str(8))
 assert freq<R('.992') and freq>R('.989')
 for vel in ['0','.6','.99']:
  boost=(1-R(vel)**2).sqrt()
  print('phase_gradient',vel,(boost*L**2/(L**2+boost**2)).str(8))
 for step in ['.01','.03','.05']:
  d=R(step)
  print('grid pressure echo scalar echo',step,(pi/d).str(8),(2*pi/d).str(8))
 # finite species memory contribution in the quadratic action
 weight=R(0)
 for j in range(6000):
  r=(j+R('.5'))/100
  weight+=2*g/pi/(1+(r/L)**2)/100
 print('6000 stiffness addition',weight.str(10))
 assert weight>10 and weight<11
