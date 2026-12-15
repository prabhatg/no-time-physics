from z3 import *
a,b,c,d,x,y,p,q,t,r,u=Reals('a b c d x y p q t r u')
def ask(name,f,expected=unsat):
    s=SolverFor('QF_NRA')
    s.add(f)
    z=s.check()
    assert z==expected
    print(name,z)
ask('TV projection', And(x>=0,p>=0,p<=1,q>=0,q<=1,p-q>x,p-q<=x*4*p*(1-p)))
ask('averaged heat bath', And(c>=0,c<1,b>=0,d>=0,d<=b+c*d,d*(1-c)>b))
ask('tail', And(r>=Q(1,4),r<=1,
              r**4/2+r**6/3-Q(1,500)*r-Q(1,2*128*127)<Q(14,10000)))
ask('rare slab', And(x>=0,t>=0,t*2600<=x, Q(304,100)*t-Q(14,10000)*x> -Q(7,31000)*x))
ask('reference factor',And(c>=0,c<=Q(49*10**6,8*80**4),49*(1+c)>67*(1-c)))
ask('tail factor',And(c>=0,c<=Q(49*10**6,8*80**4),8*9*4*128*1000001*(10**6+6400)>3*10**12*(1-c)*3*6400))
ask('example',And(c==Q(49*10**6,8*80**4),q==Q(1,4),d==Q(8*9*4*128*1000001,3)*(1+Q(10**6,6400)),d<3*10**12*(1-c)),sat)
ask('contraction can fail',And(c==Q(49*10**7,8*80**4),c>1),sat)
ask('no exclusion from small weight',And(x>0,x<Q(1,10**40)),sat)
