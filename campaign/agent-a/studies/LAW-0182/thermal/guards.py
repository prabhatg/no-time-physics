"""Small polynomial guards with feasible model and countermodel controls."""
from z3 import *
j=0
def check(name,expected,*fs):
    global j
    s=SolverFor("QF_NRA")
    s.add(*fs)
    assert s.check()==expected
    print(name,expected)
    j+=1
d,k,r,x,y,u,v,a,b,z,t=Reals('d k r x y u v a b z t')
# scale out K, d>=0. W2 response r, scalar x. W3 y,u are first column
g=[d>=0,(d+2)*r==1,(d+2)*x==1,(d+2)*y-u==1,(d+2)*u==y]
check('feasible',sat,*g)
check('same fixed width',unsat,*g,r!=x)
check('width discriminant',unsat,*g,y<=r)
check('second layer',unsat,*g,u<=0)
check('two residues',unsat,*g,(d+1)*v==1,(d+3)*a==1,2*y!=v+a)
check('massless vs massive',unsat,d>=0,k==d,z==d+2,z<=k)
check('TEM with static gap',sat,*g,d==0,k==d,r>0)
check('added carrier reduces static response',unsat,*g,t>0,(d+2+t)*b==1,b>=r)
# monotonicity of (a^12)/(1+a^12), a and b positive transfer eigenvalues
check('divided difference sign',unsat,a>b,b>0,(a**12-b**12)*(a+b)<0)
check('occupation variance bound',unsat,a>0,4*a>(1+a)**2)
check('bulk formula fixed-film contradiction',unsat,t>0,a>0,b>0,a*t**3==b*t**4,8*a*t**3==16*b*t**4)
check('one-temperature mimic',sat,t>0,a>0,b>0,a*t**3==b*t**4)
print('checks',j)
