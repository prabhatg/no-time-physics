"""QF_NRA scope. All rationals are exact."""
import z3 as z
U,S=z.unsat,z.sat
def test(label,expect,*args):
    sol=z.SolverFor('QF_NRA')
    sol.add(*args)
    ans=sol.check()
    print(label,ans)
    assert ans==expect
m,k,E,q,H,V,B,Y,x,y,c,d,r=z.Reals('m k E q H V B Y x y c d r')
test('massive cooling',U,m>0,k>=0,q*m==3*k,q<0)
test('zero diffusion',S,k==0,q==0,m==1)
test('drag cooling',S,k==1,m==1,E==2,d==3,q==3*k-d*(E*E-m*m),q<0)
test('scalar lowers',U,m>0,k>0,Y>0,q*m==3*k*Y,V==-q,V>=0)
test('one edge current',U,y-x==q,V-y==0,B-V==0,x-B==0,q>0)
test('charge unchanged',U,x+y==0,B+V==0,x+y!=B+V)
test('positive lag bound',U,E>=m,m>0,(E-m)*(E+m)>2*E*(E-m))
test('kick mean',U,c>1,E>=1,x*E==1,(1-x)*E+x*E*c!=E+c-1)
test('multiple strengths',S,x==1,y==2,x>=0,y>=0)
test('shared affine curvature',U,r>0,x+y-2*c>=r,B+V-2*d==0,
     4*(x-B)<r,4*(y-V)<r,4*(d-c)<r)
test('profile reversal',S,x==2,y==3,B==1,V==1,x>B,y>V,x-y<B-V)
test('quadratic feedback gate',U,B>0,100*B<670,q>=0,10*q<=1,q*B>=1)
test('finite budget',U,k>0,m>0,E>0,H>0,3*k*H>m*E,3*k*H<=m*E)
test('linear pressure cone',U,Y>=0,m>0,r*(m+Y)==Y*(2*m+Y),z.Or(r<Y,r>2*Y))
