from z3 import *
def check(label,*p,expected=unsat):
    s=Solver();s.set(timeout=3000);s.add(*p);r=s.check()
    print(label,r)
    assert r==expected
a,b,c,d,e,x,y,h=Ints('a b c d e x y h')
check('four-link phase',a+h+b+h-(c+h)-(d+h)!=a+b-c-d)
check('two versus three',a+h+b+h-(c+h)-(d+h)-(e+h)!=a+b-c-d-e-h)
check('divisibility under path rank',b==a+1,c==b+1,d==a+1,e==d+1,c==e+1)
check('mod-three zero not equal-length',a>0,b>0,a!=b,(a-b)%3==0,expected=sat)
check('chain-edge occupancy',a>=0,b>=0,b<=2,b<=a,(a-b)+(4-b)!=a+4-2*b)
u,v,k,z,m=Reals('u v k z m')
check('one',u==-v,v==u-v,Or(u!=0,v!=0))
check('two',u==v-u,v==-u,Or(u!=0,v!=0))
check('perimeter insufficiency',0<u,u<1,v==u*u*u,v==u*u*u*u)
check('center fit',0<u,u<1,k*(1-u)==1+2*u,Or(k<=1,k-1!=u*(k+2)))
check('center product',0<u,u<1,k*(1-u)==1+2*u,m*(k+2)==k-1,m**4!=u**4)
check('adjoint mismatch',0<v,v<1,z==1,z==v)
check('source breaks mask',z>0,m*z==1,m==0)
