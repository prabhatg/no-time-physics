from z3 import *
def check(name,*bad,expect=unsat):
    z=Solver();z.add(*bad);r=z.check()
    print(name,r);assert r==expect
k,n,L,i,j=Ints('k n L i j')
check('odd split',n==1,k*k+(n-k)*(n-k)<1)
check('half split',n==1,(2*k+1)**2+(2*n-2*k-1)**2<2)
check('even split',k*k+(2*n-k)**2<2*n*n)
check('wrapping lengths',L>0,i>=0,j>=0,n%2==1,i+j>=L*If(n>=0,n,-n),i+j<L)
a,b,c,d,f,g,x,y=Reals('a b c d f g x y')
check('equal gradient',2*b+8*c+8*d+2*(2*c+8*d+8*f)!=2*(b+6*c+12*d+8*f))
check('tetrahedral dot',3*x==-1,x*x*(1+2*x)/3!=RealVal(1)/81)
check('same elementary traces different triple',3*x==1,3*y==-1,x*x==y*y,x*x*(1+2*x)!=y*y*(1+2*y),expect=sat)
check('nonnegative pole',a>0,b>0,c>0,d>0,a>b+2*c,(a-b)/c-1<=1)
check('norm domination induction',a>=0,b>=a,c>=0,d>=c,a*c>b*d)
check('propagator contraction',x>0,x<1,y>=0,y<=1,y*x>=1)
check('kinematic coincidence',(2*x)**2-(2*y)**2!=4*(x*x-y*y))
check('different rest subtraction',x>y,a>0,(x+a)**2-(y+a)**2==x*x-y*y)
check('separation',x>1,x<1.001,y>0.758,y<0.759,0.99*x<=1.01*y)
