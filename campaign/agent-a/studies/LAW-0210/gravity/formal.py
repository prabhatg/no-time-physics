import z3 as z
x,y,d,e,f,t,v,u,q,s,a,k,l=z.Reals("x y d e f t v u q s a k l")
def no(txt,*args):
    g=z.SolverFor('QF_NRA')
    g.add(*args)
    assert g.check()==z.unsat
    print(txt,'unsat')
# one coefficient, exact eta and positive denominator
no('exact inverse',2+d*(x+y)>0,e*(2+d*(x+y))==2*d*(x-y),
    e!=d*(x-y-e*(x+y)/2))
no('conservative Eotvos upper',y-x>=a,a>0,x+y<=s,x+y>=0,
    l>=0,l*s<2*a,e<=l,e>=-l,e==d*(x-y-e*(x+y)/2),
    z.Or(d*(a-l*s/2)>l,-d*(a-l*s/2)>l))
no('transverse improvement',q!=0,q*q*v-q**2*v!=0)
no('exact acceleration degeneracy',19*d+33*f==0,
   (19*d+826*f)!=(38*d+859*f))
no('bounded detector',t>=0,t*4>(t+2)**2/2)
no('double response bound',x>=0,v>=0,v<=x, z.Or(2*v-x>x,2*v-x< -x))
no('asymptotic support',q>0,t>=0,t<=u, (q+u)*q*t < q*t*(t+q))
no('finite bandwidth blindness',q>=0,v>0,q*v>0, u>=v, q/(u+q)>q/(v+q))
no('mass shift',s>0,k>0,l>=0,k*l<=s,t>0,s*t< k*l*t)
