from z3 import *
n=[0,0]
def test(label,constraints,want=unsat):
    solver=Solver()
    solver.set(timeout=8000)
    solver.add(*constraints)
    s=solver.check()
    assert s==want, (label,s)
    if s==sat:
        m=solver.model()
        assert all(is_true(m.eval(x,model_completion=True)) for x in constraints)
    n[int(s==sat)]+=1
    print(label,s)
a,b,c,d,p,q,r,s,h,k,w,v,x,y=Reals('a b c d p q r s h k w v x y')
test('heat and charge ambiguity',[h==8,k==Q(25,2),v==1,w==Q(4,5),h*v*v==k*w*w,h!=k],sat)
test('count ambiguity',[a==1,b==2,v>0,w>0,v!=w,v<=1,w<=1,a*w*w==b*v*v],sat)
test('thermal ratio invariant',[a>0,b>0,c>0,d>0,(a/c)*(b/d)!=(a/d)*(b/c)])
test('positive average increases',[a>0,b>0,x>y,a*x+b*y>=(a+b)*x])
test('zero-frequency same-plane geometric mean',[a>0,b>a,x>0,x*x*a*b==1,Or(a*x>=1,b*x<=1)])
test('nondegenerate stack edge',[a>0,b>0,c>0,a*a==b*b+c*c,a<=b])
test('exchange sign normalized',[x>0,x<1,r>-1,r<1,y>=0,y*y==(1+r*x)**2-x*(1+r)**2,1+r*x+y>=2])
test('perfect reflector bound',[x>0,x<1,r>-1,r<1,y>=0,y*y==(1+r*x)**2-x*(1+r)**2,1+r*x+y<=2*(1-x)])
test('contrast reconstructs spacing',[h>0,k>0,h!=k,p>0,r>0,r<1,p*h*h*(1-r)==r,p*k*k*(1-r)==r])
test('unknown pickup gain',[a>0,b>0,r>0,r<1,s>0,s<1,a*r==b*s,r!=s],sat)
test('ratio separates nominal pair',[x>0,x<1,r>0,s>0,r*(1+x)==x,s*(1024+2500*x)==2500*x,r>=s])
test('homogeneous screening degeneration',[a>0,b>0,h>0,k>0,a*k==b*h,a/h!=b/k])
test('exact dc degeneracy broken',[a>0,b>0,h>0,k>0,a*k==b*h,a*h==b*k,h!=k])
test('time rescale',[a>0,b>0,c>0,a/b!=(a*c)/(b*c)])
print('UNSAT SAT',*n)
