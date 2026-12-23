from z3 import *
def run(name,expect,*cs):
    s=Solver(); s.set(timeout=5000)
    s.add(*cs)
    out=s.check()
    print(name,out)
    assert out==expect
a,b,c,d,u,v,w,x,y,r=Reals('a b c d u v w x y r')
run('delayed',sat,4*a==3, b==1, a>0, 2-a>2-b)
run('unequal_with_equal_mean',unsat,2-a==2-b,a!=b)
# symmetric kinetic [[a,b],[b,c]], gradient [[u,v],[v,w]]
A=a*u+b*v
B=a*v+b*w
C=b*u+c*v
D=b*v+c*w
run('shared_splitting',unsat,A==r,D==r,B==0,C==0,Or(A!=D,B!=0,C!=0))
run('off_diagonal_kinetic',sat,a==2,b==1,c==2,3*u==2,3*v==-1,3*w==2,A==1,B==0,C==0,D==1)
run('one_direction_only',sat,A+B==1,C+D==1,a==1,c==1,b==0,2*u==3,2*v==-1,2*w==3,A!=1)
run('radiative',unsat,r>0,x!=y,1-x*r==1-y*r)
run('common_tree_only',sat,r>0,8*10*r==1,x==1,y==0,1-x*r<1-y*r)
run('positive_loss',unsat,a>=b,b>0,a==0)
run('squares',unsat,(x-y)**2+u**2<0)
run('schur',unsat,a>0,b>0,1-a/(a+b)!=b/(a+b))
run('zero_weight',unsat,a>0,(1+a)*x==1,Or(x<=0,x>=1))
run('two_nodes_fourth',unsat,a>0,b>0,c>0,x!=y,y!=r,x!=r,
    a*(x**2-u*x+v)**2+b*(y**2-u*y+v)**2+c*(r**2-u*r+v)**2==0)
run('decision',unsat,100*(x-y)>=18,100*b>=-1,100*b<=1,
    Or(100*((x+y)/2-y-b)<8,100*(x+b-(x+y)/2)<8))
