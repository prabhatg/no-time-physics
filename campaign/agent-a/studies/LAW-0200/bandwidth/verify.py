from z3 import *
x,n,m,y,f,c,g,h=Reals('x n m y f c g h')
def check(name,args,expected=unsat):
 s=SolverFor("QF_NRA");s.add(*args)
 assert s.check()==expected
 print(name,expected)
check('concave support',[x>=0,n>0,m>=n,x*x*(m*m+n*n)**2>(x*x+n*n)*(m*m*(m*m+n*n)+2*m*n*n*(x-m))])
check('convex support',[x>=0,y>0,m>0,x*x*(m+y)**2<(x+y)*(m*m*(m+y)+(m*m+2*m*y)*(x-m))])
check('cap',[m>0,n>0,m*m==99*n*n,100*m*m!=99*(m*m+n*n)])
check('moment',[f>=0,g>0,f<=g*x,c>=h*x,h>0,c<0])
check('unconstrained control',[x>0,n==2,x*x*100<99*(x*x+n*n)],sat)
slopes={int(w):int(v) for label,w,v,*etc in (z.split() for z in open('../pair/check.log') if z.startswith('slopes '))}
for w,a,b,c in (map(int,row.split()) for row in open('bound.log')):
 if w in slopes:assert slopes[w]//1000==a
 for strength in (1,2):
  for freq,value in [(2,b),(4,c)]:
   check(str((w,strength,freq)),[10**7*g>=strength*value,1-g>=0],unsat if value*strength>10**7 else sat)
