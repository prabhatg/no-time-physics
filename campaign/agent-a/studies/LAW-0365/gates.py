"""Quantifier-free exact checks on stated reductions."""
import z3 as z
a,b,c,d,r,t,x,y,v,w,e,h,m,p,q=z.Reals('a b c d r t x y v w e h m p q')
S,U=z.sat,z.unsat
results=[]
def test(name,expected,*conditions):
    solver=z.Solver()
    solver.set(timeout=12000)
    solver.add(*conditions)
    got=solver.check()
    assert got==expected,(name,got)
    if got==S:
        model=solver.model()
        assert all(z.is_true(model.eval(h,model_completion=True)) for h in conditions)
    print(got,name)
    results.append(got)
# Naturally labelled strict orders. {0,1}, {2,3} are the chain tags in the witness.
for n in range(3,9):
    rel={(i,j):z.Bool('r%d%d'%(i,j)) for i in range(n) for j in range(i+1,n)}
    R=lambda i,j:rel.get((i,j),z.BoolVal(False))
    rules=[z.Implies(z.And(R(i,j),R(j,k)),R(i,k)) for i in range(n) for j in range(i+1,n) for k in range(j+1,n)]
    cover=lambda i,j:z.And(R(i,j),*[z.Not(z.And(R(i,k),R(k,j))) for k in range(i+1,j)])
    reach=[z.BoolVal(True)]
    for j in range(1,n):
        reach.append(z.Or(*[z.And(reach[i],cover(i,j)) for i in range(j)]))
    test('cover closure n=%d'%n,U,*rules,z.Or(*[reach[j]!=R(0,j) for j in range(1,n)]))
    test('earliest opposite obstructs later direct n=%d'%n,U,*rules,R(0,n-2),R(n-2,n-1),cover(0,n-1))
    test('relay required n=%d'%n,S,*rules,*[R(i,i+1) for i in range(n-1)],reach[-1],z.Not(cover(0,n-1)))
    if n>3:
        test('late obstruction outside prefix n=%d'%n,U,*rules,cover(0,2),R(0,3),R(3,2))
test('obstruction on emitter',S,a==0,b==1,c==7,d==5,c-d>b,c-d>=a)
test('direct without obstruction',S,a==0,b==3,c==7,d==5,c-d<b,c-d>=a)
test('strict cap',U,x>=0,y>=0,y*y==x,2*x>y*(1+x))
test('same rate symmetry',U,x>0,r*2*x==x,r*2!=1)
test('count response',U,q>0,v>=0,t>0,c==q*(r-1),c*c<=v*t,t*v<q*q*(1-r)**2)
test('cap bound',U,q>0,v>=0,t>0,q*q<=t*v,v<=q-q*q,q*(1+t)>t)
test('two-lag variance',U,x+y== -1,x+2*y==0,x*x+y*y<5)
test('flat gate response',S,v==0,r==1,q==1,c==q*(r-1))
test('private pilots',S,x==0,r==0,t>0,x*t<(1-r)**2)
test('insertion gap',U,w>0,p>=0,p<=1,q>=0,q<=1,m>0,q==z.If(m<w,m/w,1),p!=q,w*(p*p-q*q)<=2*m*(p-q))
test('local action pressure link',U,w==a*(r-1),t*v>=(r-1)**2,w*w>a*a*t*v)
test('NEC yet active negative',S,a==1,w==-1,r==0,w==a*(r-1),1+w>=0,1+3*w<0)
test('NEC strict counterexample',S,a==1,r==z.Q(86,1000),w==a*(r-1),1+w>0,1+3*w<0)
test('stable cap',U,m>=1,t>=0,m*t<=1,x>=0,x<=1,d>=0,d<=m+x,1+t*x<t*d)
test('stable causal',U,t>=0,t<=1,x>=0,x<=1,d>=0,1+t*x>=t*d,c*(1+t*x)==t*x*(1+t*x-t*d),z.Or(c<0,c>1))
test('saturated comoving energy',U,r<z.Q(1,4),3*w==4*(1-r),w<=1)
test('wall cancellation',U,d>0,2*q== -p*d,2*q*d*d+p*d**3!=0)
test('positive attraction',U,a>0,b>0,r>0,c*r*r==-a*b,c>=0)
test('dilaton null obstruction',U,a>=0,b>0,a*t*t+b==0)
test('zero-mode scale',S,t==2,r*t**4==1,r!=1)
test('half return same two ranges',S,x==1,y==z.Q(99,100),2*x==2*y+d,d>0)
test('prefix witness',S,a==z.Q(1,2),b==z.Q(1,4),b<x,x<=a)
test('phase same mean distinct survival',S,a>0,201*a*a==140,x==a*a,y==1,x!=y)
test('count alone different clocks',S,r==2,x==1,y==r, x**4==y**4*v,v>0,x!=y)
test('conserved charge split',U,q*p+q*(1-p)!=q)
print('total',len(results),'unsat',results.count(U),'sat',results.count(S))
