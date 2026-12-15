import z3 as z
x,y,b,c,k,w,u,v=z.Reals('x y b c k w u v')
def check(name,goal,*given):
    s=z.SolverFor('QF_NRA')
    s.add(*given,z.Not(goal))
    result=s.check()
    print(name,result)
    assert result==z.unsat
check('positive-denominator',1+x*x-2*x*u>0,0<x,x<1,u<=1)
check('period-two', (1+x*x-2*x*u)*(1+x*x+2*x*u)==1+x**4-2*x*x*(2*u*u-1))
check('residual-real', (x+y*u)*(b+c*u)+y*c*v*v==x*b+y*c+(x*c+y*b)*u,u*u+v*v==1)
check('rest-determines-moving',(x+2)*b==(y+2)*c,(x+2)*b==k,(y+2)*c==k)
check('flat-mixture-mimics-drift',w*x*x+(1-w)*y*y>(w*x+(1-w)*y)**2,0<w,w<1,x!=y)
check('flat-factorization',w*x*x+(1-w)*y*y-(w*x+(1-w)*y)**2==w*(1-w)*(x-y)**2)
