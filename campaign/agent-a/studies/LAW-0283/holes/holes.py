"""Check the deficit algebra, chiral-path contractions and dual-summed defect."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from fractions import Fraction as F
from math import prod
import z3 as z

a,m,b,k=z.Ints("a m b k")
def check(name,goal,*args):
    solver=z.Solver()
    solver.add(a>=0,m>=0,b>=0,k>=0,3*a+2*b+2*m==8*k,*args)
    status=solver.check()
    print(name,status)
    assert status==goal
check('one to three normalized leading marks',z.unsat,b>0,b<4,8*k==2*b)
check('pair contaminating old term',z.unsat,b==2,k==1,a>0)
check('one-mark old allowance',z.sat,b==1,k==1,a==2,m==0)
check('four slots',z.sat,b==4,k==1,a==0,m==0)

# A lift has two old deficits. Model its unique path explicitly if distinct,
# or leave a free old site if coincident. All cycles elsewhere factor out.
def weight(edges):
    graph=defaultdict(list)
    for i,j in edges:
        graph[i].append(j)
        graph[j].append(i)
    if any(len(v)>2 for v in graph.values()):return 0
    w=1
    unseen=set(graph)
    while unseen:
        start=unseen.pop()
        todo=[start]
        path=False
        while todo:
            start=todo.pop()
            path |= len(graph[start])==1
            for j in graph[start]:
                if j in unseen:
                    unseen.remove(j);todo.append(j)
        w*=2 if path else 3
    return w

def ext(holes,i,j,sameC,sameEdge):
    # Marked variable enters as a radius squared. For a repeated variable
    # allocations to two lifts are unordered. For distinct links they differ.
    ans=0
    for color1,color2 in product(range(2),repeat=2):
        if sameEdge and color1>color2:continue
        v=1
        for layer,(l,r) in enumerate(holes):
            edges=[] if l==r else [(l,'hub'),('hub',r)]
            if i not in (l,r) and layer==color1:v=0;break
            if j not in (l,r) and layer==color2:v=0;break
            before=weight(edges)
            if layer==color1:edges.append(('c',i))
            if layer==color2:edges.append(('c' if sameC else 'd',j))
            if sameEdge and color1==color2==layer:
                # A doubled power of one variable uses det U on each replica.
                # It contributes one iff both old slots were available.
                v*=int(l==r)
            else:v*=F(weight(edges),before)
        ans+=v
    return ans*(192 if sameEdge else 64)
cases=0
for H in product(list(combinations_with_replacement(range(4),2)),repeat=2):
    for i,j in product(range(4),repeat=2):
        x,y=(h.count(i) for h in H)
        u,v=(h.count(j) for h in H)
        hi,hj=x+y,u+v
        assert ext(H,i,j,False,False)==64*hi*(hj-(i==j))
        cases+=1
        if i!=j:
            want=64*hi*hj+32*(x*u+y*v)
        else:
            want=64*(hi*(hi-1)+(x==2)+(y==2))
            assert ext(H,i,j,True,True)==96*hi*(hi-1)
            cases+=1
        assert ext(H,i,j,True,False)==want
        cases+=1
print('chiral extensions verified',cases)

# Each encoded line reverses one axis at fixed other three coordinates.
U=[(0,(0,1,1)),(2,(2,0,1))]
V=[(0,(2,1,0)),(2,(1,2,0))]
W=[(1,(2,1,0)),(2,(2,1,0))]
def defect(N,flips):
    zero=(0,)*4
    def axis(c,i,j=1):return tuple((a+j*(l==i))%N for l,a in enumerate(c))
    def bits(c):return tuple(int((i,c[:i]+c[i+1:]) in flips) for i in range(4))
    # b represents half-center b+(.5,.5,.5,.5)
    def dual(c):return tuple((a-b)%N for a,b in zip(c,bits(c)))
    old=Counter()
    groups=defaultdict(list)
    for c in product(range(N), repeat=4):
        if sum(c)%2 or c==zero:continue
        groups[dual(c)].append(c)
        for i,flip in enumerate(bits(c)):
            old[axis(c,i,1-2*flip)]+=1
    assert len(old)==N**4//2
    holes=[axis(zero,j) for j in range(4)]
    assert all(old[x]==4-(x in holes) for x in old)
    # A tree with n edges has n+1 choices of its free apex. Classify
    # the two relevant layer sums for each choice, then convolve.
    neighbor=defaultdict(lambda:[0,0])
    for x in holes:
        for d,s in enumerate([1,-1]):
            for a in [1,-1]:
                neighbor[axis(x,d,a)][x[-1]]+=s
    dist=Counter({tuple(neighbor[zero]):1})
    for dualcenter,members in groups.items():
        if all(c not in neighbor for c in members):continue
        options=[(0,0)]+[tuple(neighbor[c]) for c in members]
        new=Counter()
        for (i,j),w in dist.items():
            for v,y in options:new[i+v,j+y]+=w
        dist=new
    amp=128*F(sum(i*j*w for (i,j),w in dist.items()),sum(dist.values()))
    print('period',N,'degree counts',sorted(Counter(map(len,groups.values())).items()),
          'local orientations',dist.total(),'cos amplitude',amp)
    return amp
for n in (6,8,10):
    assert defect(n,[])==0
    assert defect(n,U)==0
    assert defect(n,U+V)==-F(32,9)
    assert defect(n,U+W)==F(32,9)
