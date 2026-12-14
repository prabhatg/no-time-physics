import z3 as z
p,q,a,b,r=z.Reals('p q a b r')
s=z.SolverFor('QF_NRA')
s.add(p>=0,q>=0,a>=0,b>=0,p*p+a*a==1,q*q+b*b==1,r>=0,r<=1)
def check(label,result,*constraints):
    s.push()
    s.add(*constraints)
    actual=s.check()
    print('Z3',label,actual)
    assert actual==result
    s.pop()
check('remove zero texture',z.sat,p==1,q==1,r==0)
s.add(p*q==r*a*b)
check('exceed product bound',z.unsat,p*q>r)
check('exact light pair with both sectors',z.unsat,p*q>0,r==0)
check('both normalized overlaps above sharp limit',z.unsat,
      (1+r)*p*p>r,(1+r)*q*q>r)
check('saturate small-sector limit',z.sat,4*r==1,5*p*p==1,5*q*q==1)
