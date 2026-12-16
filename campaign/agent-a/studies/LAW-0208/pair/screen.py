from pair import *
from cuts import rows,top,exact
import contextlib,io
from flint import acb as C
ctx.prec=265
q=4*A.pi()/A('137.036')
Z=16*A.pi()**2/q
delta=A(16)/17
k=A(65)/68
a=4*A('1.52540012842e-24','5e-36')**2
groups=[(3,9),(9,4),(9,1)]
def check(g):
    budget=sum(exact(i,top(i,g))[0] for i in range(5))
    for n,j in groups:
        t=a+12*A(j)/(9*g)
        b=(1-a/t).sqrt()
        budget+=n*(t*b**3-3*a*(b.atanh()-b))/6
    return budget-8*A(2).log()/3
lo=A('11.67');hi=A('11.68')
for _ in range(90):
    x=(lo+hi)/2
    if check(x)>0:lo=x
    else:assert check(x)<0;hi=x
g=lo.union(hi)
def data(g):
    light=[(2*n*A(j)/9,a+12*A(j)/(9*g)) for n,j in groups]
    heavy=[]
    for i,(t,s,d) in enumerate(rows):
        r=(1-t/top(i,g)).sqrt()
        heavy.append((t,r,2*A(s-2*d)/3,4*d,r.atanh()))
    return light,heavy
items=data(g)
def tree(Q):return 1/(Q+A(1)/4)+1/(16*(Q+1))
def screen(Q):
    T=A(0)
    for w,u in items[0]:
        # J=2nr sqrt(1-a/t), upper bound replace by its massless value
        T+=w*(1+u/Q).log()
    T+=A(0,1)*16*a*(1+(2/a).log())/Q
    for t,b,p,l,z in items[1]:
        h=(1+t/Q).sqrt()
        y=h*(b/h).atanh()
        T+=p*(z-h*h*y+t*b/Q)+l*(z-y)
    return 1/(1/tree(Q)-delta*Q+delta*Q*T/Z)
def contact():
    total=sum(w*u for w,u in items[0])+A(0,1)*16*a*(1+(2/a).log())
    for t,b,p,l,z in items[1]:
        r1=(b/(1-b*b)-z)/2
        r2=r1-z+b
        total+=t*(p*r2+l*r1)
    return 1/(delta*(A(5)/4-k+total/Z))
if __name__=='__main__':
    print(g,contact())
    for Q,old in zip([A(1)/4,A(1),A(4),A(16)],['1.9030256063956','4.452089925099','14.0555790076','51.216162865']):
        D=screen(Q);print(Q,D,D/tree(Q));assert abs(D/tree(Q)-A(old))<A('1e-8')
