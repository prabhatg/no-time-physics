from z3 import *
from itertools import product
def test(name,*assumptions,expect=unsat):
    q=SolverFor('QF_NRA')
    q.add(*assumptions)
    ans=q.check()
    print(name,ans)
    assert ans==expect
x,y,z,t,a,b,c,p=Reals("x y z t a b c p")
for n in (4,6,12):
    v=[Real('x%d'%i) for i in range(n)]
    balance=[1+v[i-1]-v[i]==1 for i in range(n)]
    test('repair%d'%n,v[0]==1,*balance,Or(*[i!=1 for i in v]))
    test('globalOnly%d'%n,v[0]==1,Sum(*[1+v[i-1]-v[i] for i in range(n)])==n,
         *[w==0 for w in v[1:]],expect=sat)
test('defectCost',x*x==x,y*y==y,(x-y)**2!=x*(1-y)+y*(1-x))
test('curvatureLedger',x*x==x,y*y==y,(1+x-y)**2-1!=2*(x-y)+x*(1-y)+y*(1-x))
test('goldenWeight',p>1,p*p==p+1,Or(1+(p-1)!=p,2!=2*p*(p-1)))
test('weightedEdge',p*p==p+1,(p-1)*x*x+p*y*y-2*x*y!=(p-1)*(x-p*y)**2)
test('tilt1',t>=1,3*(t**4-t**2)>t**6-1)
test('tilt2',t>=1,3*(t**5-t)>2*(t**6-1))
test('joint',x>0,y*x<=1,y>1/x)
# an exhaustive combinatorial check for the local window
for u in product(range(2),repeat=3):
    q=sum(u)
    r=sum(u[i]!=u[i+1] for i in range(2))
    moves=[q+1-2*j for j in u if (q>=2)!=((q+1-2*j)>=2)]
    assert len(moves)==(2 if r else 0) and all(j in (1,2) for j in moves)
print('checked 8 majority windows')
# Exact 4*h in the inherited physical basis. Witness p = sqrt(6).
def H(sign,cut):
    h=[[RealVal(0) for j in range(6)] for i in range(6)]
    for i,j,w in [(0,1,0 if cut else p),(0,2,p),(3,5,p),(4,5,p),
                  (1,3 if sign==1 else 4,4),(2,4 if sign==1 else 3,4)]:
        h[i][j]=h[j][i]=w
    return h
def moments(h):
    state=[1,0,0,0,0,0]
    out=[]
    for i in range(4):
        state=[simplify(Sum(*[a*b for a,b in zip(row,state)])) for row in h]
        out.append(state[3])
    return out
for cut in (0,1):
    U,V=H(1,cut),H(-1,cut)
    perm=[0,1,2,4,3,5]
    test('isospectral%d'%cut,Or(*[U[perm[i]][perm[j]]!=V[i][j] for i in range(6) for j in range(6)]))
    for tag,h,order in [('plus',U,2+2*cut),('minus',V,2)]:
        m=moments(h)
        test('hops%s%d'%(tag,cut),p*p==6,p>0,Or(*[i!=0 for i in m[:order-1]],m[order-1]==0))
test('remoteChange',x==4,y==2,x==y)
test('conditionalTie',a>0,b>0,x==a*b,y==b*a,x/y!=1)
test('reservoir',x==1,y==0,z==x-y,z>0,expect=sat)
# x = E0, y = E1, z = E2. Scale J = 1.
test('strictPenalty',x>=0,y>0,z>0,y*y==x*x+1,z*z==x*x+2,2*y<=x+z)
test('holePreference',x>=0,y>0,z>0,y*y==x*x+1,z*z==x*x+2,y>=z)
test('fourthMoment',(x*x)**2-2*(x*x+1)**2+(x*x+2)**2!=2)
test('oneHolePayback',a>=1,a==1,(a-1)*(2*y-x-z)+(y-z)!=y-z)
test('pairCost',a>=0,2*y>x+z,(a+1)*(2*y-x-z)<=a*(2*y-x-z))
test('halfEnergy',a*x+(12-2*a)*y+a*z!=12*y-a*(2*y-x-z))
test('oneHoleSlope',a>=1,(12-a-1)*y+a*z != (12-a)*y+a*z-y)
test('masslessNumber',x*x==2,x>0,Or(2-x<=RealVal('.585786'),2-x>=RealVal('.585787')))
