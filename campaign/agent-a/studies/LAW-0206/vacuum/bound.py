from score import A,B,paired,pol,tower,out
from algebra import no
import z3 as z
s,f=z.Ints("s f")
y,a=z.Reals("y a")
no("smaller neutral solution",s>=0,f>=0,3+s-4*f==0,-3+s-6*y+2*f==0,
   z.Or(f<1,s!=4*f-3,y!=f-1))
no("lost density monotonicity",a>0,a<1,1-a*a<=0)

Q=A(1)/16
tower_p=sum(paired(Q,x,s,d) for x,s,d in tower)
def add(m):
    if m==0:
        return Q*4*A(4).log()/(3*B)
    return Q*(pol(4*Q/(m*m))-pol(Q/(m*m)))/B
base=tower_p+add(A(1))
def minimal(m):return base+add(m)
def surplus(m):
    if m==0:
        return Q*4*A(4).log()/(6*B)
    return paired(Q,m*m,2,1)
s1=surplus(A(1))
for k in [2,4,8,16,0]:
    m=A(1)/k if k else A(0)
    a=minimal(m)
    b=a+surplus(m)+s1
    assert b>a
    out('p_k1_4_mu1_'+str(k) if k else 'p_k1_4_mu0',a,b)
target=A(1)/20
l,r=1250000000000,2500000000000
def test(i):return minimal(A(i)/10**13)-target
while r-l>1:
    m=(l+r)//2
    y=test(m)
    assert y>0 or y<0
    if y>0:l=m
    else:r=m
assert test(l)>0 and test(r)<0
print('critical_mu',l,r,sep=',')
