import z3 as z
import sympy as s
import csv
def excludes(name,*args):
    c=z.Solver()
    c.add(*args)
    assert c.check()==z.unsat,name
    print(name,"unsat")
r,t,k,x,q,b=z.Reals("r t k x q b")
def poly(v):return 64-128*v+84*v*v-22*v*v*v+2*v*v*v*v
excludes('other ascending spacing',r>1,r!=2,poly(r)==0,poly(r*r)==0)
excludes('other common curvature coupling',k!=z.Q(1,4),150*(1-6*k)+75==0)
excludes('negative free current',x>0,q>=4*x,b>=0,q*b*b==q-4*x,
         z.Or(b*b*b<0,b*(q+2*x)<0))
excludes('loss of positive interior weight',x>0,q>4*x,b>=0,q*b*b==q-4*x,
         z.Or(b*b*b<=0,b*(q+2*x)<=0))
v=s.Symbol('v')
assert s.expand(poly(v)-2*(v-1)*(v-2)*(v-4)**2)==0
print("polynomial factorization checked")
if __name__=='__main__':
    with open('spectrum.csv') as f:
        next(f);next(f)
        rows=list(csv.DictReader(f))
    assert len(rows)==10
    a,b,d=z.Reals("a b d")
    bad=[]
    for row in rows:
        def band(v,key):
            return z.And(v>=int(row[key+'Lo']),v<=int(row[key+'Hi']))
        bad.append(z.And(band(a,'total'),band(b,'tracefree'),band(d,'plus'),
                  z.Or(a<=0,d>=0,100*b<=101*a)))
    excludes('stress sign or one percent exception',z.Or(*bad))
S,D,Y,Al,Bl=z.Reals("S D Y Al Bl")
excludes("fixed wave Einstein limit",S>=0,D>=0,S+D>0,Y>=0,
         Al==-3*S-9*D,Bl==S+3*D-10*Y,z.Or(Al>=0,3*Bl> -Al,Al+Bl==0))
