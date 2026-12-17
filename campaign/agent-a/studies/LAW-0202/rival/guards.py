import z3 as z
from fractions import Fraction as F
from itertools import product
x,y,w,r,n,b,u,v,d,a,s,p,q=z.Reals('x y w r n b u v d a s p q')
def test(label,*terms,expected=z.unsat):
    solver=z.SolverFor('QF_NRA')
    solver.add(*terms)
    result=solver.check()
    assert result==expected
    print(label,result)
# Positivity and support under arbitrary unitary transport.
test('transfer lower',n>0,v*n>=u*u,25*w<=7*u,25*r>=13*n-25*u+25*v-25*w,625*r<69*n)
test('transfer upper',u>=0,25*v<=21*u,w>=0,r<=n-u+v-w,r>n)
test('single jump coefficient',s>=0,100*s<14,1-4*s<=0)
test('no hop',s>=0,100*s<14,1-3*s+6*s*s-2*z.Q(3,25)<0)
test('axial pair minimum',x>=0,y>=0,w>=0,25*x<=7,25*y<=7,25*w<=7,
     1-x-y-w+2*(x*y+y*w+x*w)>1-x)
test('single exponential rigidity',x>=0,y>=0,x+y==1,x*p+y*q==r,x*p*p+y*q*q==r*r,
     z.Or(x*(p-r)!=0,y*(q-r)!=0))
test('mixture variance',x+y==1,x*p*p+y*q*q-(x*p+y*q)**2!=x*y*(p-q)**2)
test('many layers',d>=4,1000*x<=101,1000*y>=143,x+z.Q(3,25)/d>=y-z.Q(11,1000))
test('normalization',x>0,b>0,y>0,b*y/(b*x)!=y/x)
test('vanishing reference',b==0,x>0,y>0,x!=y,b*x==b*y,expected=z.sat)
test('second source visibility',a>=0,x>=0,a+x>0,a==0,x!=0,expected=z.sat)
for d0 in range(1,7):
    depth=2*d0+1
    # Exactly one nearest-neighbor excursion can use a modified diagonal.
    good=[s for s in product((-1,0,1),repeat=depth) if sum(s)==0 and s[d0]==0 and sum(s[:d0])>=d0]
    assert good==[(1,)*d0+(0,)+(-1,)*d0]
    print(d0,'first difference step',depth,'weight prefactor',F(3,25)**(2*d0))
test('dual probability',x>=0,x<=1,u>0,v>u,r<=u,r>=x*v-(1-x)*u,x*(u+v)>2*u)
