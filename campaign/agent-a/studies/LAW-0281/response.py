from flint import arb as A,ctx
import z3 as z
from pathlib import Path
ctx.prec=240
def pretty(*v):print(*(x.str(11) if isinstance(x,A) else x for x in v))
def heat(x):
    # pointwise alternating Taylor enclosures integrated using beta moments
    assert 0<x<=128
    term=f=A(1)
    for k in range(1,301):
        term=-term*x/(4*k+2)
        if k==300:f=f.union(f+term)
        else:f+=term
    return (1+x/4)*f-1,x*f+2*(f-1),f
profiles={'unit':[(1,1)],'broad':[(1,A(1)/2),(1,2)],'signed':[(-1,1),(4,2)]}
for name,items in profiles.items():
    b=[sum(A(w)/t**j for w,t in items) for j in range(3)]
    pretty(name,'charge gravity volume moments',*b)
    neg=False
    for x in map(A,['.01',1,A.pi()**2/4,4,8,16,64]):
        h=sum(w*heat(t*x)[0]/t**2 for w,t in items)
        a=sum(w*heat(t*x)[1]/t for w,t in items)
        pretty('x H gauge',x,h,a)
        if x<1:assert h>0
        if h<0:neg=True
    assert neg
def repaired(x):return x/(x/12+heat(x)[0])
r16,r64=map(repaired,[A(16),A(64)])
pretty('xD(16) xD(64)',r16,r64)
assert r16>r64>12
def lattice(n):
    p=2*A.pi()/n
    U=(1-p.cos())/p**2
    a=-A(1)/2+p.sin()/p+U
    d=U*(6+18*p.cos()-4*p*p.sin())/12
    return [a,a,d,d]+[A(0)]*5
def spectral(n):
    p=2*A.pi()/n
    def coord(x):
        h,_,f=heat(x)
        return 12*h/x, (12*h+6*(f-1))/x
    a,b=coord(p*p);d,e=coord(2*p*p)
    return [a,a,d,d,A(0),A(0),b,b/2,e/12]
target=[A(1)]*4+[A(0)]*5
def dev(v):return max(abs(float(x-y)) for x,y in zip(v,target))
ns=[4,8,16,32,64,128,256]
prev={}
for n in ns:
    L=lattice(n)
    S=spectral(n)
    measured=next(l.split()[2:] for l in Path("lattice.log").read_text().splitlines() if l.startswith(str(n)+' raw'))
    assert all(abs(a-A(b))<A('1e-9') for a,b in zip(L,measured,strict=True))
    cases={'classical':L,'heat':S}
    for m in (A(0),A(1)/4,A(1)):
        w=(-m*m).exp()
        cases['mass%.2f'%float(m)]=[(a+w*b)/(1+w) for a,b in zip(L,S)]
    for name,v in cases.items():
        print(n,name,*['%.10f'%float(t) for t in v],'max %.10g'%dev(v))
        if n==256:
            assert all(abs(x-y)<A('.001') for x,y in zip(v,target))
            pretty(name,'certified deviations',*[x-y for x,y in zip(v,target)])
            pretty(name,'delta128',*[x-y for x,y in zip(v,prev[name])])
        prev[name]=v
# Reduced solver assertions. Symmetric tensor normalized by q²||h||²
def check(s,yes,*p):
    m=z.Solver();m.add(*p)
    val=m.check()
    print(s,val)
    assert val==(z.sat if yes else z.unsat)
d0,d1,d2,d3=z.Ints('d0 d1 d2 d3')
# A singly used center needs four distinct reciprocal centers. At most 4 occupied centers overall.
a,b,c,r=z.Reals('a b c r')
check('singleton parity',False,d0==1,d1>=4,d2>=d1,d0+d2<=4)
check('fifth star',True,d0==1,d1==4,d2==4,d0+d2==5)
check('paired double closing',False,d0>=0,d0<=1,d0==2*d1,d0!=0)
check('volume triple',False,d0>=3,d0*4<=8)
check('trace rigidity',False,r>0,b==0,a==r*b*b,a>0)
check('first negative diagonal',False,a>3/2,b>0,c==b*(6-4*a),c>=0)
check('zero-volume profile',True,a==-1,b==4,a+b/4==0,a+b/2>0)
check('slope contradiction',False,r>0,a>0,b<0,c==r*a+b,c>0,a*r<=c)
check('positive measure order',False,a>0,b>a,c>=0,a*(b+c)>b*(a+c))
check('thermal rescale',True,d0==2,a>0,b==2*a,c>0,r*2==c,a*c==b*r)
check('equal response conditional odds',False,a>0,b==a,c*b==a,c!=1)
