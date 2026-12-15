from z3 import Reals, SolverFor, sat, unsat
def test(name,*xs,out=unsat):
    z=SolverFor('QF_NRA')
    z.set(timeout=5000)
    z.add(*xs)
    a=z.check()
    print(name,a)
    assert a==out
r,h,k,a,b,t,s,p,q,w=Reals('r h k a b t s p q w')
D=3*r*r*r+9*r*r+11*r+1
Z=(1+r)**2*(1+r*r)
test('attraction',r>0,r!=1,(r-1)*(1-r)*D>=0)
test('upper',r*5>=4,r*5<=6,r*D>4*Z)
test('lower',r*5>=4,r*5<=6,r*D<2*Z)
test('strength loss',r>0,(r*r+1)<2*r)
test('half-alpha bound',s>=0,5*16*s>=1,100*s<=1)
test('ordinary extraordinary',a>0,b>0,s>0,(a*s-b*q)*(a*s-a*p)==a*b*p*q,a*s!=a*p+b*q)
test('equal photon, split charge',a>0,b>0,a*b==1,4*b==a,w==1,a*w*w!=b,out=sat)
test('permutation symmetry',a>0,b==a,w==1,a*w*w!=b)
test('positive rest pole',t>1,s>0,2*t*s==1+t*t,s<=1)
test('small h suppressed',h>=0,h<=1,t>1,2*t*h*h+h*(t*t-1)>2*t+t*t-1)
# Decimals are deliberately enlarged intervals relative to the quadrature results.
def split(label,H,L,U):
    test(label,k>=4,k<=11,s>=L,s<=U,100*H*(k+s)>=99*k,100*H*(k+s)<=101*k)
split('slow at one loop',0.8,.025,.035)
split('fast at one loop',1.2,-.035,-.022)
