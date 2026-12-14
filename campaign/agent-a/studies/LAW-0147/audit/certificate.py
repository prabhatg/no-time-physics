"""Exact real closed field controls on the two-amplitude slice."""
from z3 import Reals, SolverFor, sat, unsat, Or
x,t,d3,d5,d19,l,q,r=Reals('x t d3 d5 d19 l q r')
def test(name,expected,*constraints):
    S=SolverFor('QF_NRA')
    S.add(*constraints)
    result=S.check()
    print(name,result)
    assert result==expected
eq=[18+4*x*t==0,t*t-3*x==0]
base=[2*d19==28,d5-d3==-8,-d3-d5==-28]
test('old symmetry',unsat,*base,5*(d3-d5)==76)
test('single projection can vanish alone',sat,eq[0],2*x==-9,t==1, t*t!=3*x)
test('joint zero with fourth correction',sat,*eq,*base,5*(d3-d5)==40)
test('distinct real root',unsat,*eq,Or(2*t*t*t!=-27,x<=0,t>=0))
test('rational fourth alternative on selected columns',unsat,*base,Or(d3!=18,d5!=10,d19!=14))
test('balanced slopes imply equal pair counts',unsat,3*(l+q)==3*(l+r),q!=r)
test('balanced and ten extra pairs',sat,l==4,q==3,r==3,l+q+r==10)
test('shape-only cancellation with free independent block',sat,x+2==0)
test('same cancellation with vanishing independent block',unsat,x+2==0,x==0)
