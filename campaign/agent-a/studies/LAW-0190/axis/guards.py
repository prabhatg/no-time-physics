from z3 import *
a,b,c,d,z,r,k,h,s,p,l,m,n,t,x,y=Reals("a b c d z r k h s p l m n t x y")
def check(name,f,answer=unsat):
    q=Solver()
    q.add(f)
    outcome=q.check()
    print(name,outcome)
    assert outcome==answer
check("axis",And(a==b,c==d,b==d,a!=c))
check("noLift",And(a==c,b==d,a!=b),sat)
check("zeroSite",And(a>=b,b>=c,4*a+2*b<a+4*b+c))
check("neighbor",And(a>=b,b>=c,c>=d,a+4*b+c<b+4*c+d))
check("thermal",And(s>0,c>0,r>0,r<1,t>0,(1+r)*(1-r)*c+2*t*r*s<=(1-r)*(1-r)*c))
check("density",And(x>0,p>0,x*(1+2*l*p)==p,x*(1+2*n*p)==p,l!=n))
check("single",And(h>0,x==a+2*l*h,x==b+2*n*h,l>0,n>0,l!=n,a!=b),sat)
check("twoT",And(x==a+2*l*h,x==b+2*n*h,y==a+2*l*k,y==b+2*n*k,h!=k,l!=n))
check("naive",And(a>b,b>0,x>0,z>0,r>0,1*a*z-x*z== -x*a,1*b*r-x*r==-x*b,z<=r))
check("image",And(a>0,b>0,(a+b)*(a+b)<=a*a+b*b))
check("stabilizer",And(a>=0,b>=0,d*d<=a*b,(a+b)*(a+b)<4*d*d))
