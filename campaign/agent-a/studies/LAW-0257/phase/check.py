from flint import arb as A,ctx
import z3 as z
import numpy as np
def check(label,rules,answer=z.unsat):
 s=z.SolverFor("QF_NRA");s.add(*rules);a=s.check();print(label,a)
 assert a==answer
 if a==z.sat:print(s.model())
a,b,h,x,y,v,t=z.Reals('a b h x y v t')
check('rotated_power',[a*a+b*b==1,(a*x-b*y)**2+(a*y+b*x)**2!=x*x+y*y])
check('translation_conflict',[x==-1,y==-1,h==x*y,h==-1])
check('same_power',[x==-1,y==-1,h==-1,x*x==1,y*y==1,h*h==1,x*y*h!=1],z.sat)
check('potential_residual',[x*x==y*y,x!=y,x==1,(1-(x+.1)**4)**2!=(1-(y+.1)**4)**2],z.sat)
check('pressure_difference',[h>0,h==a-b,a==b-3*v,v>=0])
check('one_guess',[a<-.788,b>-.285,z.Abs(t-a)<=.25,z.Abs(t-b)<=.25])
for prec in [128,192]:
 ctx.prec=prec
 print('precision',prec)
 table=np.loadtxt('table.log',skiprows=1)
 paths=np.loadtxt('path.log',skiprows=1)
 for seed in (274,275):
  for n in (144,216):
   r,s=table[(table[:,0]==seed)&(table[:,1]==n)][:2]
   assert A(abs(r[8]-s[8]),'1e-27')<A('8e-20')
   assert max(r[12],s[12])<.002
   pairs=[paths[(paths[:,0]==seed)&(paths[:,1]==n)&(paths[:,2]==mode)] for mode in (0,1)]
   W=[A(str(r0[5]),'1e-9') for r0 in pairs[0]]
   V=[A(str(r0[5]),'1e-9') for r0 in pairs[1]]
   j=26 if seed==274 else 23
   assert V[j]-W[j]>A('.2') and W[26]<-A(1)/3 and V[26]>-A(1)/3
   print(seed,n,'crossings',int(r[13]),int(s[13]),'z',int(pairs[0][j,4]),'w gap',(V[j]-W[j]).str(9))
 assert table[0,13]==table[-1,13]
