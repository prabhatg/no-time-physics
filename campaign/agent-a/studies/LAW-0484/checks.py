from z3 import *
totals=[0,0]
def check(name,conditions,expected=unsat):
    s=Solver()
    s.set(timeout=20000)
    s.add(*conditions)
    a=s.check()
    print(name,a)
    assert a==expected
    totals[a==unsat]+=1
    if a==sat:
        m=s.model()
        assert all(is_true(m.eval(x,model_completion=True)) for x in s.assertions())

# Enumerate complete short word balls by projected SMT models.
zero=(0,)*6
moves=[tuple(int(j==i)*s for j in range(3)) for i in range(3) for s in (-1,1)]
def step(state,u):
    x,y,z,a,b,c=state
    i,j,k=u
    return (x+i,y+j,z+k,a+x*j,b+x*k,c+y*k)
def ball(n,nil):
    choices=[Ints("a%d b%d c%d"%(t,t,t)) for t in range(n)]
    s=Solver()
    s.set(timeout=20000)
    p=tuple(IntVal(0) for i in zero)
    for u in choices:
        s.add(Or(*[And(*[a==b for a,b in zip(u,v)]) for v in moves+[(0,0,0)]]))
        p=step(p,u)
    if not nil: p=p[:3]
    result=set()
    while True:
        ans=s.check()
        if ans==unsat: break
        assert ans==sat
        m=s.model()
        v=tuple(m.eval(a).as_long() for a in p)
        assert v not in result
        result.add(v)
        s.add(Or(*[a!=b for a,b in zip(p,v)]))
    print("ball",n,"central",nil,"sat",len(result),"unsat 1")
    return result
B={zero}
for n in range(1,9):
    B=B|{step(v,u) for v in B for u in moves}
    flat={v[:3] for v in B}
    print("walk",n,len(flat),len(B))
    if n<=3:
        assert ball(n,True)==B and ball(n,False)==flat
assert (len(flat),len(B))==(833,128841)
x,y,z=Ints("x y z")
t=step(step(step(step(zero,(x,0,0)),(0,y,0)),(-x,0,0)),(0,-y,0))
check("rectangle mismatch",[t[3]!=x*y])
b,d=Reals("b d")
e=[2*b+d/3,b/2+d/3,b/2-d/3]
rank=If(b==0,0,5)+If(b+d==0,0,1)
pt=sum(If(a==0,0,n) for a,n in zip(e,[1,5,3]))
check("nonzero split below six",[d!=0,rank<6,pt<6])
check("rank screen for six",[b==2,d==3,rank==6,pt==6],sat)
check("absolute near-equal contacts below nine",[b>0,d>0,2*d<3*b,pt<9])
check("positive contact leakage",[d>0,2*d<=3*b,(6*b+d)**2/3-((b+d)**2+5*b*b)<10*d*d/3])
W,X=Reals("W X")
check("frozen trace budget",[W>=0,W<=3,X>=0,X<=4-W+W,X>4])
# Ternary internal record. Duplicating this real Gram in a label space
# reproduces all three overlaps and their squares, independent of species.
R=RealVal(1)/2
G=[[R**((i-j)**2) for j in range(3)] for i in range(3)]
def gram(n):
    L=[[Real("l%d_%d"%(i,k)) if k<=i else 0 for k in range(n)] for i in range(3)]
    return [sum(L[i][k]*L[j][k] for k in range(n))==G[i][j]
            for i in range(3) for j in range(i+1)]
check("three area inputs two real labels",gram(2))
check("three area inputs three real labels",gram(3),sat)
h,f=Reals("h f")
t=h+3*f
check("memory D=3 cannot fit h>=.96 f<=.04",[h>=.96,h<=1,f>=0,f<=.04,9*(h-f)**2<=2*t*(4-t)])
check("D=2 sharp Fourier point",[h==1,3*f==1,9*(h-f)**2==t*(4-t)],sat)
print("additional sat unsat",*totals)
