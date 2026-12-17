from bound import A,B,Z,old,tree,target
from guard import no
import z3 as z
a,b,r=z.Reals('a b r')
no('unit charge',a>=0,a<=1,a*a*a>a*a)
no('sqrt charge sum',a>=0,b>=0,a*a<=b,a*a*a>b*a)
no('relaxed surplus',a>=0,b>=0,3*a*a*b-b**3>2*a**3)
def low(v):return int((10**8*v).lower().floor().unique_fmpz())
for j in [16,32,48,52,56,64]:
    Q=A(16)
    g=A(j)
    u=old(Q,g)+g*B
    delta=Z/(101*Q*tree(Q,A('0.5')))
    y=(target*A('.99')-delta-u)*3*(g*Q).sqrt()/16
    assert y>0
    print('g,old,delta,cube,unitMag,anyMag',j,*map(low,[u,delta,y,75+y,75+(y*y).root(3)]))
