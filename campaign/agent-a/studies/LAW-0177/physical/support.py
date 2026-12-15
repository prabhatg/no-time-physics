from z3 import *
print('Z3', get_version_string())
# 0,1,2, four relays 3..6, b=7
vertices=range(8)
def past(x,y):
    return x<y and (x<=2 or y==7)
def w(x,y):
    if not past(y,x): return 0
    n=sum(past(y,i) and past(i,x) for i in vertices)
    return (1,-9,16,-8)[n] if n<4 else 0
triangles={(x,y,z):w(x,y)*w(y,z) for x in vertices for y in vertices
           for z in vertices if w(x,y)*w(y,z)}
print("active coefficients", triangles)
assert len(triangles)==25
def active(a,b,c):
    return Or(*[And(a==x,b==y,c==z) for x,y,z in triangles])
def test(label,formula,result=unsat):
    s=Solver()
    s.set(timeout=5000)
    s.add(formula)
    r=s.check()
    print(label,r)
    assert r==result
    if r==sat:
        m=s.model()
        i=m[k].as_long()
        assert (7,i,2) in triangles and (i,2,1) in triangles
        print("relay witness checked against coefficient dictionary")
i,j,k=Ints("i j k")
test("receiver reads source",And(active(7,i,j),i<=2))
test("one relay reads another",And(active(i,j,k),i<7,j>=3))
test("two-hop control",And(active(7,k,2),active(k,2,1)),sat)
# Solve Fourier support equations with arbitrary integer windings.
x,y,z,p,q,h=Ints("x y z p q h")
test("relay has additional solutions",And(x+y==p,z-x==q,-y-z==h,
     Or(y!=p-x,z!=q+x,p+q+h!=0)))
u,v,t=Ints("u v t")
test("receiver has additional solutions",And(x+y+z==1,u+v+t==-1,
     -x-u==0,-y-v==0,-z-t==0,Or(u!=-x,v!=-y,t!=-z,z!=1-x-y)))
