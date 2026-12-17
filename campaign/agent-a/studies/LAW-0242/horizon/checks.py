from z3 import Reals,Solver,sat,unsat,Or
def check(label,expected,*conditions):
    s=Solver()
    s.add(*conditions)
    s.set(timeout=10000)
    result=s.check()
    print(label,result)
    assert result==expected
d,y,r,m,A,B,n,k,C=Reals('d y r m A B n k C')
check('no extra pressure at fixed closure',unsat,y==m+r,d==3*m+4*r,2*y-d>0,m>=0,r>=0)
check('constant can accelerate',sat,y==m+r+C,d==3*m+4*r,2*y-d>0,m>0,r>0,C>0)
box=[2*A>=0,A>=2*B,A<=1,B>=0,4*B<=1]
check('coupled subset of envelope',unsat,*box,(2-3*B)*n==6*(1-A),
      (1+3*A-6*B)*k==r,r>0,Or(k<0,k>r,n<0,n>3))
check('Eq16 vacuum with dust and radiation',unsat,y==m+r+y,m>=0,r>0)
check('nonnegative dust coefficient denominator',unsat,*box,1+2*A-3*B<1)
check('nonnegative radiation coefficient denominator',unsat,*box,1+A-2*B<1)
check('conserved homogeneous slope',unsat,*box,(1-B)*n==2*(1-A),Or(n<0,n>=3))
