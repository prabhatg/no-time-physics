from flint import arb as R,ctx
import z3 as z
from pathlib import Path
def check(name,conditions,outcome=z.unsat):
 s=z.SolverFor('QF_NRA')
 s.add(*conditions);r=s.check()
 print(name,r);assert r==outcome
 if r==z.sat:print(s.model())
b,s,d,p,e,err=z.Reals('b s d p e err')
check('twisted_row',[b==.84,e<12,z.Or(e>=60*(1-b**4)**2,e>=16*(b-b**5/5))])
check('moving_twist',[d>0,b!=0,d*b**7==0])
check('monotone',[d>=0,-1+2*s-3*(1+7*d/16)*s**2>=0])
check('gap_ratio',[d==.15,s>0,1-s+s**2-(1+7*d/16)*s**3==0,e==(1-s**4)**2+d*(1+8*s**7+7*s**8)/16,e>=.9*d])
check('unit_orbit',[d>0,err>=-.08*d,err<=.08*d,p==-d+err,p>=0])
check('sign_ambiguity',[s==.15,b==.105,d==8*s*s*b*b,e==1-3*s**4/4+35*s**8/128,p==-d/3-e,p<-.99*(d+e)],z.sat)
check('incoming_reversal',[d>0,p==-d+err,p>0,err<=2*d],z.sat)
check('stress_counterexample',[s>=0,e==3*s-2,e==0,s<1],z.sat)
def gap(d):
 def poly(t):return 1-t+t*t-(1+7*d/16)*t**3
 a=R(0);b=R(1)
 for i in range(106):
  x=(a+b)/2
  if poly(x)>0:a=x
  elif poly(x)<0:b=x
  else:raise ArithmeticError(x)
 assert poly(a)>0 and poly(b)<0
 s=(a+b)/2+R(0,(b-a)/2)
 return s,(1-s**4)**2+d*(1+8*s**7+7*s**8)/16
def get(file,name,n,t,d):
 rows=[r.split() for r in Path(file+'.log').read_text().splitlines()[1:]]
 row,=[r for r in rows if r[0]==name and int(r[1])==n and int(r[4])==t and r[2]==d]
 return [R(v,'1e-8') for v in row[1:]]
for prec in [128,192]:
 ctx.prec=prec
 print('bits',prec)
 for d in ['.15','.015','1e-21']:
  s,g=gap(R(d));print(d,'min and gap',s.str(13),g.str(13),'ratio', (g/R(d)).str(12))
  if d=='1e-21':
   assert g/R(d)>R('.999999999')
   # Relativistic planar displacement, no plasma or expansion. Stable near d=0.
   D=R(50);a=g/R('12.8')
   x=D*D*a/((1+(D*a)**2).sqrt()+1)
   assert x<R('1e-18');print('ideal displacement',x.str(10))
 g=gap(R('.15'))[1]
 for name,fil in [('slab','data'),('ripple','extra')]:
  fractions=[]
  for n in [48,72]:
   j=get(fil,name,n,20,'0.15')[8]
   err=abs(1+j/(20*g));assert err<R('.003')
   occ=get(fil,name,n,40,'0.15')[10]
   assert occ<R('.35')
   fractions.append(occ)
   print(name,n,'impulse error',err.str(8),'negative fraction',occ.str(9))
  assert abs(1-fractions[0]/fractions[1])<R('.10')
 for n in [48,72]:
  for file in ['data','extra']:
   a=get(file,'sphere',n,20,'0');r=get(file,'sphere',n,0,'0')
   assert a[10]<r[10]/4
   if file=='extra':assert a[20]<R('.001')
   else:assert a[20]>R('.001')
  a=get('data','twist',n,20,'0')
  assert a[23]>13 and a[21]>R('.9999') and a[22]>R('.9999')
