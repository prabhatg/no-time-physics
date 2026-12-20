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
        if 'hidden displacement' in name:
            val=model.eval(X[4]).as_long()
            alt=pts.copy();alt[4]=(6,val/10)
            assert val!=0 and np.array_equal(order(alt),P)
    print(got,name)
    results.append(got)
Q=z.RealVal
test('exp algebra rational bound',U,r>0,x>0,r*r-1>=2*x*r,2*(r-1)*(2*(r+1)+x*(r-1))<2*x*(r+1)**2)
test('tangent',U,x>0,x*(1+w)>=1,2*a>1+w+a*a*x)
test('aggregate two lines',U,v>0,w>0,a>0,b>0,c>=0,d>=0,a*(1+c)>=1,b*(1+d)>=1,(v+w)**2>(v*a+w*b)*(v*(1+c)+w*(1+d)))
test('coarse energy floor',U,v>=Q('.2207381'),x>0,x<Q('.01040784'),w>=0,v*v<=x*(v+w/4),w<=Q('17.84'))
test('commuting detector obstruction',U,x==v,v>Q('.2207'),b<Q('.011'),x<b)
test('feasible spectral budget',S,v==Q('.2207381'),x==Q('.00919742'),w==Q('21.19085'),v*v<=x*(v+w/4))
test('pair identity',U,x==a+b,y==2*a+4*b,x!=a/2+y/4)
test('joint bound',U,x==a+b,y==2*a+4*b,y>=0,x<a/2)
test('XX saturation',S,a>0,x==a+b,2*a+4*b==0,x==a/2)
test('XXX evasion',S,a==3*x,x>0,x<a/2)
test('equal passive records',S,v==Q('.5'),p==v,q==v,x==0,y>0)
test('rank one qubit',U,q>0,q<Q('.5'),r>=0,r<=1,x==q+(1-2*q)*r,z.Or(x<q,x>1-q))
test('small gap infeasible',U,q>Q('.0179'),q<Q('.5'),r>=0,4==513*(q+(1-2*q)*r))
test('positive plateau',S,x==1,r==1,q==0)
test('thermal pole separation',U,p==(1-t)/2+t*x,p*(1-p)-x*(1-x)!=(1-t*t)*(x-Q('.5'))**2)
test('phase kick',U,c*c+b*b==1,((c-1)**2+b*b)*w!=2*(1-c)*w)
test('energy restoration',U,a+b!=(a-w)+(b+w))
test('linear reflection',U,x*x==(x+a)**2,a!=0,a!=-2*x)
test('reflected flux',U,b>0,a==-2*x,x!=0,-b*x==-b*(x+a))
test('host spoof',S,x!=y,x+a==y+b)
test('pairwise host cancels',U,x!=y,x+a+b==y+a+b)
test('hidden triple spoofs',S,x!=y,x+a==y)
test('rest mass occupancy',S,r>0,m>0,t==m*r)
test('source response',U,x!=y,a!=b,x*a+(1-x)*b==y*a+(1-y)*b)
test('common slope fails',U,x==y,y<0,x<=Q('1.8')*y,x>=Q('2.2')*y)
test('static mimic',S,x<0,y==x/2,r==0)
test('tilted discriminator',U,x>=Q('-.561'),x<=Q('-.56'),y>=Q('-.336'),y<=Q('-.335'),x==y)
test('scalar ratio',U,x>=Q('7.179e-5'),x<=Q('7.294e-5'),y>=Q('3.408e-5'),y<=Q('3.464e-5'),z.Or(x<Q('1.8')*y,x>Q('2.2')*y))
test('massive rejected',U,x>=Q('4.665e-6'),y<=Q('1.197e-7'),x<=Q('2.2')*y)
test('positive square',U,(a*b-c*d)**2<0)
test('spin projection',U,c*c+b*b==1,(1+b)**2+c*c!=2*(1+b))
test('gauge',U,(x+r-y-r)**2!=(x-y)**2)
test('triangle signed edge',S,a>0,b>0,c<0,a*b+a*c+b*c>0,a+b+2*c<a+b)
test('ring distance uniqueness up to reflection',U,0<=x,x<y,2*y<=8,x*(8-x)==y*(8-y))
test('time scale rival',S,a>0,b>0,x==2*a,2*y==b,a*b==x*y)
test('clutter deficiency',U,x>=0,x<=y,b>=y,x+y-b>x)
# Exact finite orders on a small stream pair. Independent colorings must agree up to swap.
from bulk import raw_rule
import numpy as np
def order(pts):
    return np.array([[t1-t0>abs(x1-x0) for t1,x1 in pts] for t0,x0 in pts])
def deficit(P):
    from itertools import combinations
    keep=[]
    for v in range(len(P)):
        A=[i for i in range(len(P)) if i!=v and not P[v,i] and not P[i,v]]
        chain=lambda b:all(P[i,j] or P[j,i] for i,j in combinations(b,2))
        keep.append(len(A)-max(n for n in range(len(A)+1) if any(chain(b) for b in combinations(A,n))))
    return keep
for label,extra in [('clean',[]),('mid',[(6,2)]),('near',[(6,0.1)])]:
    pts=[(t,x) for t in (0,3,6,9,12) for x in (0,4)]+extra
    P=order(pts)
    D=deficit(P)
    ids=np.where(np.array(D)<=1)[0]
    status,v,_,_=raw_rule(P,1)
    assert sorted(ids)==sorted(v)
    print(label,D,status)
    A,B=[[z.Bool(s+str(i)) for i in ids] for s in 'AB']
    edges=[(i,j) for i,x in enumerate(ids) for j,y in enumerate(ids) if x<y and not P[x,y] and not P[y,x]]
    both=[g[i]!=g[j] for g in [A,B] for i,j in edges]
    test(label+' two chains after cut',S if label=='clean' else U,*both)
    test(label+' second inequivalent coloring',U,*both,A[0]==B[0],z.Or(*[a!=b for a,b in zip(A,B)]))
    X=[z.Int('pos'+str(i)) for i in range(len(pts))]
    # Ambient shortest time margin. Preserve all strict comparisons, displace one interior event.
    tests=[X[i]==int(10*x) for i,(t,x) in enumerate(pts) if i!=4]
    for i,(ti,xi) in enumerate(pts):
        for j,(tj,xj) in enumerate(pts):
            tests.append((10*(tj-ti)>z.Abs(X[i]-X[j]))==bool(P[i,j]))
    test(label+' hidden displacement',S,*tests,X[4]!=0)
print('total',len(results),'unsat',results.count(U),'sat',results.count(S))
