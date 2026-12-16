from solve import *
import z3 as z

def side(w):
    w=A(w)
    l=A(10); u=A(22)
    def h(g): return values(profile(w,g))[0]-A('1e-6')
    for i in range(72):
        m=(l+u)/2
        if h(m)>0:l=m
        elif h(m)<0:u=m
        else:break
    assert h(l)>0>h(u)
    L,H=values(profile(w,u)),values(profile(w,l))
    b= L[0].union(H[0])
    s= L[1].union(H[1])
    pr('w g shear excess charge excess',w,l.union(u),b,s)
    return B-P+b,Z+s
u,x=side(4); v,y=side(10)
emax=sum(j+abs(h) for a,c,d,j,h in rows0)
zmax=sum((abs(c)+abs(d))*(1+abs(a.log())) for a,c,d,j,h in rows0)
print('tail e^-t integrated caps')
pr('shear and moment, charge',emax,zmax)
eps=A('1e-14')
rad=A('1e-12')
m=B-P + A(-1).union(1)*rad - eps*A(0).union(emax)
s=Z + A(-1).union(1)*rad - eps*A(0).union(zmax)
d=u*y-v*x
p=(m*y-v*s)/d
q=(u*s-m*x)/d
pr('determinant, p, q, 1-p-q-eps',d,p,q,1-p-q-eps)
pr('slack min and max',(1-p-q-eps).lower(),(1-p-q-eps).upper())
assert d>0 and p>0 and q>0 and p+q+eps<1
l=A('5.85179884'); h=A('5.851798842')
g1,sl=solve_g(l)
g2,sh=solve_g(h)
assert sl<0<sh and g1<g2
low=dual(l,g1.mid())
high=values(profile(h,g1.lower()))[2]
pr('IVT charge residuals',sl,sh)
pr('minimum lower and upper',low,high)
# Coarse final w interval is just too wide. Refine by bisection.
for _ in range(6):
    mid=(l+h)/2
    g,zmid=solve_g(mid)
    if zmid>0:h=mid
    elif zmid<0:l=mid
    else:break
g1,sl=solve_g(l)
g2,sh=solve_g(h)
assert sl<0<sh and g1<g2
low=dual(l,g1.mid())
high=values(profile(h,g1.lower()))[2]
pr('refined w endpoints and charge residuals',l,h,sl,sh)
pr('refined minimum lower and upper',low,high)
assert A('1.47798388327')<low<high<A('1.47798388331')
p,q,x,y,t,b,e=z.Reals('p q x y t b e')
def guard(label,*conds):
    s=z.SolverFor('QF_NRA');s.add(*conds)
    r=s.check()
    print(label,r)
    assert r==z.unsat
guard('strict box',p>0,q>0,e>0,p+q+e<1,x>=0,x<=1,y>=0,y<=1,t>0,t<=1,
      z.Or(p*x+q*y+e*t<=0,p*x+q*y+e*t>=1))
guard('duplicate ray cannot cover budget rectangle',x>0,y>0,
      p*x==q*x,p*y==q*y+1)
