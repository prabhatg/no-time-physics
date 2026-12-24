"""Exact rational/algebraic checks. Numerical enclosures are hypotheses."""
from z3 import *
x,c,w,b,q,z,h,e,u,t,m,v,r,a,d=Reals('x c w b q z h e u t m v r a d')
counts=[0,0]
def check(name,*args,possible=False):
    s=SolverFor('QF_NRA')
    s.add(*args)
    s.set(timeout=15000)
    result=s.check()
    print(name,result)
    assert result==(sat if possible else unsat)
    counts[int(possible)]+=1
W=lambda x:(3-4*x+3*x*x)/2
B=lambda x:4*x-6*x*x
check("negative frequency",W(x)<Q(5,6))
check("zero restoring",4*W(x)<=B(x))
check("unstable outside band",q>=0,z>0,w>0,4*w>b,(q+z)*(q+z-b)+4*w*z==0,Or(q==0,q>=b))
check("faster root",w>0,(q+z)*(q+z-b)+4*w*z==0,16*w*z>b*b)
check("phase rival",c*c-3*c+1==0,3*c<2,x!=c,B(x)*W(c)>=B(c)*W(x))
check("history rival",b>0,q>=0,q<=b,4*q!=b,256*q*(b-q)**3>=27*b**4)
check("free instability",2*m*m==3,m>0,e<=Q(112,100),e>=m)
check("one cube",q>=568,q<=569,h<=Q(1098,1000),e>=Q(1119,1000),r>=0,q*h==q*e+r)
check("less than 1.71 volumes",q>=568,q<=569,u>=974,t*q>=u,100*t<=171)
check("two at worst point",q<=1464,u>=3784,2*q>=u)
check("two at phase optimum",q==568,h==Q(10979,10000),e==Q(1093,1000),r>=0,2*q*h==2*q*e+r,possible=True)
check("history positive balance",q>=1277,e<=Q(1089,1000),h>=Q(10979,10000),q*(h-e)<=11)
check("yield degeneracy",m==1,a==1,d==2,m*a!=m*d,possible=True)
check("no charge from zero",a>0,d*a**3==0,d!=0)
check("scale degeneracy",m==1,v==2,q>0,q!=q*v*v/m**2,possible=True)
check("wall rival invisible to band",3*x<=2,4*(3*x-2)*(3-3*x)>0)
print("unsat sat",*counts)
