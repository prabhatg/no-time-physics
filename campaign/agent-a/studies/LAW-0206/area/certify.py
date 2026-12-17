from fractions import Fraction as F
import z3 as z
n=[64,0,84,0,2]
m=[0,64,0,11,0]
xi=[F(23,96),0,F(131,504),0,F(1,6)]
d=[s+t-6*s*h for s,t,h in zip(n,m,xi)]
assert d==[-28,64,-47,11,0]
assert sum(n)+sum(m)==225 and sum(d)==0
assert sum(t*F(2)**(i-1) for i,t in enumerate(d))==0
assert sum((i-1)*t*F(2)**(i-1) for i,t in enumerate(d))==8
print('exact 450 real-scalar units, -450 contact, 8log2 net moment in complex units')
def no(label,*args):
    s=z.Solver()
    s.add(*args)
    assert s.check()==z.unsat
    print(label,'unsat')
a,b,h,l,p,q,r,t=z.Reals('a b h l p q r t')
no('unequal net at equal Newton calibration',a+p+r==t,b+q+h==t,a+p+r!=b+q+h)
no('rescaling changes total entropy',l>0,b==a*l*l,p==q*l*l,a*p!=b*q)
no('rescaling changes density per cutoff cell',l>0,b==a*l*l,p==q*l*l*l*l,a*a*p!=b*b*q)
