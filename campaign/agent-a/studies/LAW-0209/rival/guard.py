import z3 as z
x,y,t,q,a,b,c,d,e,k=z.Reals("x y t q a b c d e k")
def no(s,*args):
    m=z.SolverFor("QF_NRA")
    m.add(*args)
    assert m.check()==z.unsat,s
    print(s,'unsat')
no("Schur square",q>0,t>0,(q*y*y+t*(x-y)**2)*(q+t)!=((q+t)*y-t*x)**2+q*t*x*x)
no("positive derivative term",q+t!=0,t>0,t*t/(q+t)**2<=0)
no("normalization Jensen step",a>0,b>0,c>=0,d>=0,
   (c*a+d*b)*(c/a+d/b)<(c+d)**2)
no("tail weight",a>=1,b>0,b<=1,a/b<1)
no("tail kernel",x>=0,1/(1+x)<1-x)
no("low region",a>=0,q>0,x>=0,x<=a*q,x<=149,x*x>149*a*q)
no("high region",k>0,x>0,x*k>=z.RealVal('500000000'),(1/x-1)/k>z.RealVal('0.000000002'))
no("mass cutoff",x>0,t>0,t<=x,x/(x+t)<z.RealVal("0.5"))
no("relative gap",b>0,c>=0,c*101<1,(1-c)*a<=b,100*a>101*b)
no("static collapse",k>0,a>0,b>0,a*k>2*b,b*k*k-a*k**3>=-b*k*k)
