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
n,p,k,l,j,i,g,h=z.Ints('n p k l j i g h')
base=[n>=0,p>=0,(45+n-p)%16==0]
check('minimal',base+[n+p<3])
check('unique_minimal',base+[n+p==3,z.Or(n!=3,p!=0)])
check('three',base+[n+p==3],True)
check('unbalanced',base+[n==3,p==0,k+l+j==n,k==3,l==0,j==0],True)
check('opposite_only',base+[n==0,p<13])
check('alternate',base+[n==0,p==13],True)
check('four_dirac',base+[n>=4,3+p>=4,n+p<5])
check('heavy_pair',base+[n+p==5,n>=4,3+p>=4],True)
check('majorana',[n%2==1,(2*n)%4==0])
check('opposite_mass',[n==5,p==-5,(n+p)%4==0],True)
check('scalar_escape',[n==5,h==2,(2*n+h)%4==0],True)
check('weinberg',[l==-3,h==-2,(2*(h+l))%4==0])
check('hypercharge',[k==1,l==-4,j==2,i==-3,h==6,
   z.Or(2*k+l+j!=0,3*k+i!=0,6*k+3*l+3*j+2*i+h!=0,
        6*k*k*k+3*l*l*l+3*j*j*j+2*i*i*i+h*h*h!=0)])
check('allX',[z.Or(*[(5*b-2*y)%12!=3 for b,y in
     [(z.IntVal(1),1),(z.IntVal(-1),-4),(z.IntVal(-1),2),(z.IntVal(-3),-3),(z.IntVal(3),6),(z.IntVal(3),0)]])])
check('no_inflow',[n==0,p==0,g==0,(45+n-p+g)%16==0])
check('inflow',[n==0,p==0,g>=0,g<16,(45+n-p+g)%16==0],True)
check('chern',[k==-k,k!=0])
a,b,c,d,x,y,t,w=z.Reals('a b c d x y t w')
check('neutral',[x<0,y>0,x*y>=0])
check('cut',[b*b+d+2*(1-x*x)*y*y<=0,d>2*(x*x-1)*y*y])
check('negative_gram',[x!=0, -x*x>=0])
check('tilts',[a>=0,a<=4,2*(4-a)<0])
check('flux',[c>=0,d>=0,a>0,4*c*c*d*d<a*a,2*c*d>=a])
check('root_sample',[x==z.Q(7,6),b==2*(1-x)*(5+x)-z.Q(3,10),b*b>=2*(x*x-1)*(x+2)**2])
check('threshold',[240*x*x-160*x+15==0,x>=0,x<=z.Q(1,4),
                   z.Or(x<=z.Q(112,1000),x>=z.Q(113,1000))])
check('spatial_clock',[t>0,t<1,(1-t)**4>=(1-t)**3*(1+t)])
check('independent',[a>0,a<1,a**3==a**4])
check('metric_copy',[x==1,y==1,t==1,x+t==2,y+t==2,x+y+t==3],True)
check('scale',[x==1,y==2,x**4==(y**4)/16],True)
check('rates',[x==1,y==2,2*x*(y/2)==x*y],True)
