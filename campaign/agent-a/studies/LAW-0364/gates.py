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
n,k=z.Ints('n k')
for g in (15,16):
    for s in (0,4,-8):
        condition=g*n+s==48
        test('gen %d scalar %d'%(g,s),S if g==16 and s==0 else U,n>=0,condition)
test('only three',U,n!=3,16*n==48)
test('other spectrum',S,n==4,16*n==4*(12+k),k>0)
test('charged dark vector',U,k<4,48+k>=52)
test('volume and sign cancellation',U,n==4*k,n>=0,4+2*k==2*n)
test('formal extra gravitino at zero',S,x==1,48+x>48)
test('AdS bookkeeping',S,x==9,48+x-8>48)
test('axion minimal',S,r==0,48+1-6*r>48)
test('axion conformal',U,6*r==1,48+1-6*r>48)
test('SU5',U,48-4*24>=0)
test('Spin10',U,48-4*45>=0)
test('MSSM layer',U,61-4*12-2*98>=0)
box=[x>=z.Q(9513783,10**6),x<=z.Q(9515308,10**6),y>=z.Q(10787644,10**6),y<=z.Q(10789046,10**6)]
for name,s,v,lo in [('conf',0,12,7),('minimal',4,12,3),('layer',-8,12,15),('BL',0,13,11)]:
    diff=(48+s+n)*x-4*v*y
    test(name+' insufficient below '+str(lo),U,*box,n>=0,n<lo,diff>0)
    test(name+' sufficient at '+str(lo),U,*box,n==lo,diff<=0)
    test(name+' nonempty',S,*box,n==lo,diff>0)
test('common layer 8 extra beyond RH3',U,n<=8,48+n-8>48)
test('common layer 9 extra beyond RH3',S,n==9,48+n-8>48)
test('common minimum real scalar',U,n<9,n>=0,48-8+n>48)
test('common vector sign rescue',U,n>=0,48-8>48+4*n)
test('B-L with gauginos',U,*box,65*x<=52*y)
test('B-L without',U,*box,52*x>=52*y)
test('same argument mode loss',U,a>=0,a<=z.Q(117437,10**6),a==1)
test('normalized equal slope',U,x>0,y>0,(x-y)**2*(x*x+4*x*y+y*y)==0,x!=y)
test('nonconstant diagonal',U,-1-2*k==0)
test('smeared singular possible as real',S,r==-z.Q(1,2),-1-2*r==0)
test('conformal subtraction',U,6*r==1,3*(1-2*r)!=2)
test('flat invisible term',S,r==0,x!=y,r*x==r*y)
test('jet nonaffine',U,a>0,a**2*(a*q-2*p*p)==0,a*q!=2*p*p)
test('pair radar dwell',S,x==25,y==24,2*x==2*y+t,t>0)
test('constant clock breaks scale',U,m>0,t>0,t!=1,m*t==m)
test('co-scaled clock',S,t==2,m*t==1,m>0)
test('density rival',S,t==2,r*t**4==1,r>0,r!=1)
test('inaccessible loss',U,201*a==140,a==1)
test('visible and silent',S,201*a==140,a+b==1,b>0)
test('dual calibration cancels',U,a>0,a*x==a*y,x!=y)
test('color identity transport',U,x+y==1,(x+y)*a!=a)
print('total',len(results),'unsat',results.count(U),'sat',results.count(S))
