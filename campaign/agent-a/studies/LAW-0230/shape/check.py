"""Arb checks for #494 response shapes. No random sampling."""
from flint import arb as A,ctx
import z3 as z
ctx.prec=256
def fmt(*v):return ' '.join('%.10g'%float(x) for x in v)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def minus(a,b):return [x-y for x,y in zip(a,b)]
def scale(t,a):return [t*x for x in a]
def project(a,nuisance):
    v=a[:]; basis=[]
    for b in nuisance:
        u=b[:]
        for r in basis:u=minus(u,scale(dot(r,u)/dot(r,r),r))
        assert dot(u,u)>0
        basis.append(u)
        v=minus(v,scale(dot(v,u)/dot(u,u),u))
    return v
Q=[A(0),A('.1'),A(1),A(10)]
def coeff(q):
    data=[(2,64,1),(4,64,0),(8,84,1),(16,11,0),(32,2,1)]
    mom=[sum(w/(q+s)*(A(a)/s)**j for s,w,a in data) for j in [0,1,2]]
    return mom[0],mom[1]/mom[0],mom[2]/mom[0]
R0=coeff(A(0))[0]
def panel(x,h,b=False):
    mu=[];der=[]
    for q in Q:
        R,u,v=coeff(q)
        L=(q+2)/(q+50) if b else 2*R0/((q+50)*R)
        D=1+2*x*q*u+x*x*q*q*v+h*L
        a=1+x*q*u
        mu.append(D.log()-2*a.log())
        if x>0:grad=((q*u+x*q*q*v)/D-q*u/a)/x
        else:grad=q*q*(v-u*u) if h==0 else None
        der.append([L/D,grad,A(1)])
    return mu,[list(t) for t in zip(*der)]
def deficits(x,h,b):
    return [1-(-v).exp() for v in panel(x,h,b)[0]]
X=A(1)/6
H=A('.01')
for x,h in [(X,0),(A(1),0),(A(0),H),(X,H)]:
    for b in [True,False]:
        res=deficits(x,h,b)
        print('xi h, model, deficits',fmt(x,h),('B' if b else 'pole'),fmt(*res))
        assert all(v.rad()<A('1e-63') for v in res)
print('B relative excess over fixed at 10',fmt(deficits(A(0),H,True)[-1]/deficits(A(0),H,False)[-1]-1))
print('signed B residues, ordered 2 4 8 16 32 50',fmt(*(A(w)*(2-s)/(50-s) for s,w in zip([2,4,8,16,32],[64,64,84,11,2])), -48*coeff(A(-50))[0]))
for gain in [A('.999'),A('1.001')]:
    print('gain, apparent soft deficit at h=.01',fmt(gain,1-gain/(1+H/25)))
def normal(x):return (1+(x/A(2).sqrt()).erf())/2
low=A(1);high=A(2)
for _ in range(150):
    t=(low+high)/2
    if normal(t)>A('.90'):high=t
    else:low=t
assert normal(low)<A('.9') and normal(high)>A('.9')
def n90(effect):
    x=((3+low)/effect)**2
    y=((3+high)/effect)**2
    n=int(float(x))+1
    assert n-1<x and n>y
    return n
for cal in [False,True]:
    def design(x,h):
        mu,cols=panel(x,h)
        if cal:
            mu.append(A(0))
            for col,z0 in zip(cols,[0,0,1]):col.append(A(z0))
        return mu,cols
    print('calibrated?',cal)
    for x,h in [(A(0),0),(X,H)]:
        mu,cols=design(x,h)
        print('xi h',fmt(x,h),'Fisher rows h V beta')
        for c in cols:print(fmt(*(dot(c,t) for t in cols)))
        prof=[]
        for j in range(3):
            w=project(cols[j],cols[:j]+cols[j+1:])
            prof.append(dot(w,w))
        assert min(prof)>0
        print('profiled information',fmt(*prof))
    zero,cols=design(A(0),0)
    r=project(cols[0],cols[1:])
    for d in [A('.01'),A('.001')]:
        soft=-(1-d).log()
        mu,_=design(A(0),25*d/(1-d))
        effect=dot(r,mu)/dot(r,r).sqrt()
        assert effect>0
        print('target, one Q known gain, one Q matched ref, local shape n90, actual shape effect',fmt(d),n90(soft),n90(soft/A(2).sqrt()),n90(effect),fmt(effect))
    models=[zero,design(X,0)[0],design(X,H)[0]]
    for n in [10**6,10**8]:
        print('n',n,'rows S I IH data. log10 BF I/S IH/S IH/I')
        for y in models:
            def score(t):
                u=minus(y,t)
                return -n*(dot(u,u)-sum(u)*sum(u)/(len(u)+A(10000)/n))/(2*A(10).log())
            a,b,c=[score(m) for m in models]
            assert all(t.rad()<A("1e-58") for t in [a,b,c])
            print(fmt(b-a,c-a,c-b))
# determinant, mirrored gain confounder
a,b,c,h,g=z.Reals('a b c h g')
def check(label,conditions,ans=z.unsat):
    solver=z.Solver();solver.add(*conditions)
    result=solver.check()
    assert result==ans
    print(label,result)
check('negative partial weight',[a>2,a<50,b>0,c>=0,(50-a)*c==(2-a)*b])
check('soft constant gain hides positive h',[h>0,h==z.RealVal('.01'),g>1,g<=z.RealVal('1.001'),g==1+h/25],z.sat)
check('fixed gain soft separation',[h>0,g==1,g==1+h/25])
