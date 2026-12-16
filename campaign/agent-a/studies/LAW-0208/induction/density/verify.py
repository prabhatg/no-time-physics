import z3 as z
def no(label,*args):
 s=z.Solver();s.add(*args)
 assert s.check()==z.unsat
 print(label,'unsat')
a,b,n,r,c,p,q=z.Reals("a b n r c p q")
no('uniform low-wave bound',c>=0,p>0,n>0,n*p>c,r>=0,n*r<=c,p<=r)
no('unbounded rate',n>0,n>c+r,n*a>=n*n-c*n,a<=r)
no('finite compensation',b>=0,p>0,n>0,p*n>b,a>=-b,p*n+a<=0)
no('finite detector envelope',a>=0,b>=0,c>0,a<=b,c*a>c*b)
