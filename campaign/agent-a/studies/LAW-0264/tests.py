from z3 import *
def test(name,want,*a):
    s=Solver()
    s.set(timeout=15000)
    s.add(*a)
    ans=s.check()
    print(name,ans)
    assert ans==want
    if ans==sat:print("  ",*sorted((str(k),str(s.model()[k])) for k in s.model().decls()))
n,u,v,l=Reals("n u v loss")
for label,V,q,R in [('weak',342,'1.241e-13',340),('central',548,'1.241e-13',547),('high',7560,'9.01e-15',7559)]:
    test('joint_'+label,unsat,n>=1,u>=0,u<=R,v>=0,v<=R,l>=0,
         l*l<=RealVal('2.75')**2*RealVal(q)*n*u,n-l<=v/V)
test('nullmode_without_cold_floor',sat,n==0,u==0,v==0,l==0,n-l<=v/548)
x,y,z,a,b,c=Reals("x y z a b c")
test('affine',unsat,x-2*y+z==4,Abs(x+a-b)<1,Abs(y+a)<1,Abs(z+a+b)<1)
test('curved_subtraction',sat,x-2*y+z==4,x+a-b+c==0,y+a==0,z+a+b+c==0)
test('negative_response',sat,a==3,x==1,y==1,z==12,2*(1+a)**2<2*a*(1+a)+z)
ys=Reals('d u1 u2 q1 q2 q3 q4')
T=sum(ys)
test('smooth_crossing',unsat,*[k>0 for k in ys],*[x>=T-2*k for k in ys],x==-T)
test('aligned_floor',unsat,*[k>0 for k in ys],*[x>=T-2*k for k in ys],7*x<5*T)
test('pinned_branch',sat,*[k>0 for k in ys],x==-T)
L,R,N,h,s=Ints('L R N H S')
for i in range(3):
    base=[N==0,h==0,L+h+N==0,L+R==-i]
    test('charge_'+str(i),sat,*base)
    test('opposite_'+str(i),sat if not i else unsat,*base,R-h+N==0)
    test('common_'+str(i),sat if i==1 else unsat,3*s+i==1)
test('mediator',sat,L==0,R==-2,L+1+s==0,-s+1+R==0)
test('scalar_shell',unsat,x>0,y>0,z*z==x*y, x+y<2*Abs(z))
test('clock_alias',sat,x>0,y>0,x!=y,a>0,b>0,x*a==y*b,c==1)
test('ruler_alias_fixed_clock',sat,x>0,y>0,x!=y,a>0,b>0,x**4*a==y**4*b,c==1)
test('one_density_fixed_shape',unsat,x>0,y>0,x!=y,a>0,x**4*a==y**4*a)
# For Phi charge +1 the heavy pair in rows/columns must carry (+1,-1).
F,Fc=Ints("F Fc")
for q0 in (-1,1):
    test('rowF_'+str(q0),sat if q0==1 else unsat,L==0,R==-2,F==q0,Fc==-q0,L+1+Fc==0,F+1+R==0)
