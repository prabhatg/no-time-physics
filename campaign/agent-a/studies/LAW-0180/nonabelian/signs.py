import z3 as z
x,y,r,s,t,a,b,c=z.Reals('x y r s t a b c')
def test(tag,result,*constraints):
    q=z.SolverFor("QF_NRA")
    q.add(*constraints)
    assert q.check()==result
    print(tag,result)
test('endpoint cancellation',z.unsat,x-y+r-s!=0,r==-x,s==-y)
test('traceless offset',z.unsat,x+y+r==0,s*x+s*y+s*r!=0)
test('transverse positivity',z.unsat,x>0,y>=0,r*r<=x*y,x*y-r*r<0)
test('inertia nonnegative',z.unsat,x>0,y>=0,4*r*x**3==y,r<0)
test('center degeneracy',z.sat,x==-1/2,4*y*y==3,y<0,x*x+y*y==1,9*(x*x+y*y)-1==8)
test('Pauli trace',z.unsat,x==-1,8*y==x*x-1,y!=0)
test('one and two taste total sign',z.unsat,t>=1,t<=2,2*t-33>=0)
test('screening above threshold',z.sat,t==17,2*t-33>0)
