from fractions import Fraction as F
from flint import arb as R,ctx
from itertools import combinations,product
import z3 as z
ctx.prec=160
pi=R.pi()
def c(v):return R(str(v)) if isinstance(v,float) else R(v.numerator)/v.denominator if isinstance(v,F) else R(v)
def s(x):return x.str(10)
def out(l):return ' '.join(s(x) for x in l)
def calc(a='127.930',w='.23122',g='.1180'):
    return [c(a)*(1-c(w))*3/5,c(a)*c(w),1/c(g)]
A=calc()
b=[F(41,10),F(-19,6),F(-7)]
M=c('1.220890e19')
Z=c('91.1880')
def scale(u,N):return M*(2/(u*N)).sqrt()
def t(u,N):return (scale(u,N)/Z).log()/(2*pi)
def dot(a,x):return sum(c(r)*c(q) for r,q in zip(a,x))
def solve(a,d,N):
    # u = a + d * t(u,N)
    def f(u):return u-a-d*t(u,N)
    l,r=R(1),R(12)
    assert (1+d/(4*pi))>0 or d>0
    if f(l)>0 or f(r)<0:return
    assert f(l)<0 and f(r)>0
    for _ in range(100):
        m=(l+r)/2
        if f(m)<0:l=m
        else:
            assert f(m)>0
            r=m
    return l.union(r)
def base(A):
    u=solve(A[0]/6,-c(b[0])/6,45)
    r=t(u,45)
    return [u,scale(u,45),*[A[j]-c(b[j])*r for j in range(3)],*[6*u+c(b[j])*r for j in [1,2]]]
print('A',out(A))
print('base u scale high1 high2 high3 low2 low3',out(base(A)))
for i,j in combinations(range(3),2):
    r=(A[i]-A[j])/c(b[i]-b[j])
    print(i+1,j+1,'cross',s(Z*(2*pi*r).exp()),'A',out([x-c(beta)*r for x,beta in zip(A,b)]))
cat={'Q':(12,[F(1,5),3,2]),'U':(6,[F(8,5),0,1]),'D':(6,[F(2,5),0,1]),'L':(4,[F(3,5),1,0]),'E':(2,[F(6,5),0,0]),'W':(3,[0,2,0]),'C':(8,[0,0,3])}
def cross(v,w):return [v[j]*w[k]-v[k]*w[j] for j,k in [(1,2),(2,0),(0,1)]]
def inv(x,y):
    v=[6]*3
    rows=[cross(x,y),cross(y,v),cross(v,x)]
    den=sum(rows[0])*6
    if not den:return
    return [[F(a)/den for a in row] for row in rows]
def candidate(pair,mults,A):
    N=45+sum(n*cat[k][0] for k,n in zip(pair,mults))
    C=inv(*(cat[k][1] for k in pair))
    a=dot(C[0],A)
    d=-dot(C[0],b)
    u=solve(a,d,N)
    if u is None:return
    la=scale(u,N)
    r=t(u,N)
    B=[ai-c(bi)*r for ai,bi in zip(A,b)]
    v=[dot(row,B)/n-u for row,n in zip(C[1:],mults)]
    masses=[la*(-3*pi*w).exp() for w in v]
    pred=[6*u+c(b[j])*r+sum(c(cat[k][1][j])*n*(u+w) for k,n,w in zip(pair,mults,v)) for j in range(3)]
    assert all(abs(p-q)<R('1e-21') for p,q in zip(pred,A))
    return [u,la,*masses]
def viable(q):
    if not q:return False
    for m in q[2:]:
        if m<1000 or m>q[1]/100:return False
        assert m>1000 and m<q[1]/100
    return True
def check(label,conds,goal=z.unsat):
    S=z.Solver()
    S.add(*conds)
    status=S.check()
    print(label,status)
    assert status==goal
    if status==z.sat: print('witness',[(str(x),str(S.model()[x])) for x in sorted(S.model(),key=str)])
zz=z.Real
def rz(x):return z.RealVal(str(x))
T,U,X,Y=z.Reals('t u X Y')
box=[(58.95,59.08),(29.54,29.62),(8.39,8.56)]
for a,w,g in product(['127.922','127.938'],['.23116','.23128'],['.1171','.1189']):
    for (l,h),v in zip(box,calc(a,w,g)):assert v>c(l) and v<c(h)
def poly(reps=(),err=1):
    terms=[(X if i==0 else Y,cat[k][1]) for i,k in enumerate(reps)]
    Z=[6*U+rz(bi)*T+sum(v*rz(row[i]) for v,row in terms) for i,bi in enumerate(b)]
    return [U>=0,T>=0,X>=0,Y>=0]+[cl for val,(l,h) in zip(Z,box) for cl in [val>=rz(l)-err,val<=rz(h)+err]]
check('arbitrary common boundary +/-1',poly())
check('arbitrary common boundary +/-2',poly(err=2),z.sat)
selected=[]
failed=[]
for pair in combinations(cat,2):
    if not inv(*(cat[k][1] for k in pair)):
        print('singular',pair)
        failed.append(z.And(*poly(pair,0)))
        continue
    for n in product(range(1,5),repeat=2):
        q=candidate(pair,n,A)
        if viable(q):
            total=sum(nj*cat[k][0] for k,nj in zip(pair,n))
            selected.append((total,pair,n,q))
for total,pair,n,q in sorted(selected):print('fit',total,''.join(pair),n,out(q))
print('total fits',len(selected))
if failed:check("singular unrestricted", [z.Or(*failed)],z.sat)
# 45+4*(12+8) is the largest dimension in this catalogue.
assert t(R(12),125)>R('5.5') and t(R(1),45)<7
print('T range',out([t(R(12),125),t(R(1),45)]))
check('singular gravity', [z.Or(*failed),2*T>=11,T<=7])
check('any single nominal', [z.Or(*[z.And(*poly((k,),0)) for k in cat]),2*T>=11,T<=7])
check('any single +/-1', [z.Or(*[z.And(*poly((k,),1)) for k in cat]),2*T>=11,T<=7])
total,pair,n,q=sorted(selected)[0]
corners=[calc(a,w,g) for a,w,g in product(['127.922','127.938'],['.23116','.23128'],['.1171','.1189'])]
def spread(cases,tag):
    valid=[p for p in cases if viable(p)]
    print(tag,len(valid),'/',len(cases))
    if valid:
        print('min',out([min(a) for a in zip(*valid)]))
        print('max',out([max(a) for a in zip(*valid)]))
spread([candidate(pair,n,a) for a in corners],'data corners')
spread([candidate(pair,n,[x+d for x,d in zip(A,delta)]) for delta in product([-1,1],repeat=3)],'matching corners')
u,la,*ms=q
print('predicted high A',out([u*(6+sum(cat[k][1][i] for k in pair)) if i else u*c(6+sum(cat[k][1][i] for k in pair)) for i in range(3)]))
print('heaviest spectral suppression',s(1-(-(ms[0]/la)**2).exp()))
print('SM color pole proxy',s(scale(base(A)[0],45)*(-2*pi*base(A)[2]/7).exp()))
