from fractions import Fraction as F
from z3 import Reals,Or,SolverFor,unsat
f,g,a,b,c,d,x,y=Reals('f g a b c d x y')
s=SolverFor('QF_NRA')
s.add(a*d-b*c!=0,f==a*x+b*y,g==c*x+d*y,Or((d*f-b*g)!=(a*d-b*c)*x,(a*g-c*f)!=(a*d-b*c)*y))
assert s.check()==unsat
print('known mixing inverse',s.check())
for j,row in enumerate(open('predict.log')):
    u,v,w,z,t=map(F,row.split()[1:6])
    M=[[F(1),F(1,5+j)],[F(1,7+j),F(4,5)]]
    gain=[F(2+j,3),F(3+j,4)]
    def receiver(x,y):
        return [r*x+s*y+F(i+1,2000) for i,(r,s) in enumerate(M)]
    b=receiver(0,0)
    def read(x,y):return [a-c for a,c in zip(receiver(x,y),b)]
    l,o=read(1,0);p,r=read(0,1)
    def undo(X):
        f,g=X
        return (f*r-g*p)/(l*r-o*p),(l*g-f*o)/(l*r-o*p)
    A,B=undo(read(gain[0]*u,gain[0]*v))
    C,D=undo(read(gain[1]*w,gain[1]*z))
    lo=[24891,25063][j]
    assert F(lo,10000)*B*C/A<D<F(lo+1,10000)*B*C/A
    assert A*D/(B*C)==u*z/(v*w)
    assert F(24892,10000)*F(1001,999)**2 >= F(25063,10000)*F(999,1001)**2
    assert F(24892,10000)*F(1251,1249)**2 < F(25063,10000)*F(1249,1251)**2
    print(j,'held channel from first three, rounded injection exercise passed')
