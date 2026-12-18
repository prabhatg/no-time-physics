"""SMT-LIB replay. SAT witnesses rechecked against input predicates."""
import sys
from pathlib import Path
import z3 as z

def check(label,assumptions,sat=False):
    S=z.Solver()
    S.add(*assumptions)
    path=Path('smt',label+'.smt2')
    if '--write' in sys.argv:path.write_text(S.to_smt2())
    else:assert path.read_text()==S.to_smt2()
    ans=S.check()
    assert ans==(z.sat if sat else z.unsat)
    if sat:
        m=S.model()
        assert all(z.is_true(m.eval(c,model_completion=True)) for c in assumptions)
        print(label,'witness',*(str(k)+'='+str(m[k]) for k in sorted(m,key=str)))
    print(label,ans)
n,j,s,a,b,r,h=z.Ints('n j s a b r h')
for m in [2,4,8,16]:
    ok=[((2*m*m-2)*n)%(48*m)==0,((m+1)*n)%(2*m)==0]
    check('minimal'+str(2*m),ok+[n>0,n<8*m])
    check('attain'+str(2*m),ok+[n==8*m],True)
check('old16',[n==16,n*510%768==0])
check('old48',[n==48,n*510%768==0])
check('subgroup',[j>=0,j<32,4*j%32==0,j%8!=0])
check('lift',[n==16,n*1122%192==0])
check('signed',[n==16,s==-16,(n+s)*510%768==0,(n+s)*17%32==0],True)
check('instantons',[j==4,j%32==0])
check('opposite',[a+b==0,a-b==4,z.Or(a!=2,b!=-2)])
check('inversion',[a+b==0,a-b==4,r>=250,r<=252-a,r!=250])
check('twist',[a==b,a+b==0,r==252,r<=252-a],True)
check('odd_rank',[j>0,a==32*j,b==32*(j-1),r<=b,a-r<32])
check('same_handed',[a==1+3,b==3+1,a!=b])
x,y,t,u,c,p=z.Reals('x y t u c p')
check('singular',[t>=2,c<=1,1+t*t-2*t*c<1])
check('reset',[x>=0,(1000000-111)*x*x<=28*x,x*x>=z.RealVal('1/1000000000')])
check('finite',[x>=0,x*999889<=28,y<=6*(x+z.RealVal('314/1000000')),
                p>=0,p<=100*y+z.RealVal('6/1000000'),1-p*p<=z.RealVal('95/100')])
check('tail_is_not_zero',[p>0,p<z.RealVal('1/100'),p*p<z.RealVal('1/250000')],True)
check('residue',[t==2,x*(1+t*t+t**4+t**6)==1,x==z.RealVal('1/4')])
check('equal_period',[x==1,y==2,x!=y,t==1,u==1,t==u],True)
check('clock',[x>0,y==2*x,u>0,t==u/2,y*t!=x*u])
check('ruler',[x>0,y==2*x,u>0,t==u,u*x!=t*y],True)
check('majorana',[n%2==1,(2*n)%4==0])
check('breaking',[n==5,j==2,(2*n+j)%4==0],True)
check('allowed_mixing',[n==5,(n-3-2)%4==0],True)
check('different_scales',[x>0,t>0,y==4*x,u==2*t,y*t*t==x*u*u,x!=y],True)
