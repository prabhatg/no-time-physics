from z3 import SolverFor,Reals,unsat,sat
b,x,r,v,w,k,t,e,l,z=Reals('b x r v w k t e l z')
def check(label,*cs,target=unsat):
    s=SolverFor('QF_NRA')
    s.add(*cs)
    result=s.check()
    print(label,result)
    assert result==target
check('Dirac plus two scalars',0<=b,b<=1,
      2*b*(1+(1-b*b)/2)+b**3!=3*b)
check('no s-channel Z cancellation at full acceptance',
      x>=1,x<=1.5, # x=5 sin²
      v==2*x-5,w==2*x,
      26*((1+v*r)**2+(1+w*r)**2+(v*v+w*w)*b*b)<50)
check('zero acceptance and positive production',k>0,k==15,e==0,e*k==0,target=sat)
check('blind band',z>=0,z<=1,2*t<=15*(1-z),
      100000*(l+t)>327779,
      100000*l<=327779-750000*(1-z))
check('effective acceptance mismatch',k>0,e>0,l>0,e*k>l,e<=l/k)
check('two-error gate',t>0,e>=0,k>0,e*k>l+2*t,
      (e*k-l)**2<=4*t*t)
