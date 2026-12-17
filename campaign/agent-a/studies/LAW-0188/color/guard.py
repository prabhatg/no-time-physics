from z3 import *
def check(label,*bad,want=unsat):
    s=Solver();s.add(*bad);result=s.check()
    print(label,result);assert result==want
def qmul(p,q):
    w,x,y,z=p;u,i,j,k=q
    return (w*u-x*i-y*j-z*k,w*i+u*x+y*k-z*j,
            w*j+u*y+z*i-x*k,w*k+u*z+x*j-y*i)
def inv(p):
    w,x,y,z=p
    return (w,-x,-y,-z)
def norm(p):return sum(z*z for z in p)
def poly(label,*eq):
    check(label,Or(*[simplify(a-b,som=True)!=0 for a,b in eq]))
a=Reals('a b c d');b=Reals('f g h j');c=Reals('l m n p')
ab=qmul(a,b);ba=qmul(b,a)
poly('Hamilton norm',(norm(ab),norm(a)*norm(b)))
poly('associative',*zip(qmul(ab,c),qmul(a,qmul(b,c))))
poly('right inversion',*zip(qmul(ab,inv(b)),[v*norm(b) for v in a]))
poly('trace cyclic',(ab[0],ba[0]))
poly('trace under conjugation',(qmul(ab,inv(a))[0],b[0]*norm(a)))
m=qmul(ab,inv(ba))[0]
dot=sum(x*y for x,y in zip(a[1:],b[1:]))
poly('commutator deficit',(norm(a)*norm(b)-m,2*(norm(a[1:])*norm(b[1:])-dot*dot)))
check('irreducible witness',norm(a)==1,norm(b)==1,a[0]==0,b[0]==0,m==-1,want=sat)
check('commuting aligned',norm(a)==1,norm(b)==1,*[u==0 for u in a[2:]+b[2:]],m!=1)
u,v,w,h=BitVecs('u v w h',64)
link=u^v^w^h
check('selected response',(u^link^v^w)!=h)
# An arbitrary input bit mask supported outside the past cannot enter by induction.
z=BitVec('z',64)
check('remote mask',z&u==0,z&v==0,z&w==0,z&h==0,z&link!=0)
x,y,t,s=Reals('x y t s')
check('odd root',x==-x,x!=0)
check('retarded derivative',x>0,y>x*x,x*(y-x*x)<=0)
check('SU2 vs reducible',x>0,t>0,12*(x/t)**2<=0)
poly('same word moment',((1-3*t)*y+s*t*(y-4*x*x),(1-3*t+s*t)*y-4*s*t*x*x))
