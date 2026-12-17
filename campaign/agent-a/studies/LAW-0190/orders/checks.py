import z3 as z
def test(label,expr,expected=z.unsat):
    solver=z.Solver()
    solver.add(expr)
    ans=solver.check()
    assert ans==expected
    print(label,ans)
a,b,c,e,t,y=z.Reals('a b c e t y')
f1=1-10*e
f2=1-20*e+35*e*e
test('one',1-e-9*e!=f1)
test('two',(1-e)**2-18*e*(1-e)+16*e**2!=f2)
Y0=a;Y1=a*f1+b*e;Y2=a*f2+2*b*e
test('three motifs',Y2-2*Y1+(1-35*e*e)*Y0!=0)
test('positive retention',z.And(e>0,Y0==1,Y1==1,Y2==1))
terms=z.And(64*c-128*b+29*a==0,a<=1+t,b>=1-t,c<=1+t)
test('sharp 512',z.And(terms,221*t<35))
test('saturated 512',z.And(terms,221*t==35,a==1+t,b==1-t,c==1+t),z.sat)
test('additional reachability',z.And(e>0,a==0,b==0,y==1,Y0+y==1,Y1+y==1,Y2+y==1),z.sat)
test('slope',z.And(3*a*a==8*b*e,4*(2*b*e)!=3*a*a))
test('shift',z.Or(2*(1-t)+t!=2-t,3*(1-t)+2*t!=3-t))
test('negative determinant',z.And(a*a+b*b>0,-a*a-b*b>=0))
# Noncommutative consistency check on a general three-point unit triangular matrix.
def dot(A,B):return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
A=[[1,a,b],[0,1,c],[0,0,1]]
G=[[1,-a,a*c-b],[0,1,-c],[0,0,1]]
R=[[0,e,t],[0,0,y],[0,0,0]]
D=dot(G,dot(dot(A,dot(R,A)),G))
test('inverse derivative',z.Or([D[i][j]!=R[i][j] for i in range(3) for j in range(3)]))
