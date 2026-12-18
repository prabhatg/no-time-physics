import z3 as z
from flint import arb as R,ctx
ctx.prec=160
def solve(name,*conds,want=z.unsat):
    q=z.SolverFor("QF_NRA")
    q.add(*conds)
    s=q.check()
    assert s==want
    print(name,s)
x,w,c,y=z.Reals('x w c y')
solve('positive-energy',x>0,x<4,1+y*y+x*y-2*y<=0)
solve('homogeneous-ward',x>0,x<4,x+x*x==x)
solve('single-renormalization',x>0,x<y,y<4,4*c==4-x,4*c==4-y)
solve('equal-harmonic',x>0,x==y,y<4,4*c==4-x,4*c==4-y,want=z.sat)
solve('unstable-corner',w>0,x==z.Q(49,4),w*w==x*(1-x/4))
solve('stable-corner',w>0,x==z.Q(49,16),w*w==x*(1-x/4),want=z.sat)
b=R(1)/2
def show(key,*numbers):
    for n in numbers:assert n.rad()<R('1e-36')
    print(key,*[str(n.str(10)) for n in numbers])
def mode(m,p):
    s=m*m+p
    v=b*s.sqrt()/2
    e=2*v.asin()/b
    w=(s*(1-v*v)).sqrt()
    assert 0<w<e<s/w
    assert (w-(b*e).sin()/b).contains(0)
    return e,w,s/w,w*(1+b*b*p/6)
rest=mode(R(1)/2,R(0))
show('rest E w minimal improved',*rest)
assert rest[2]/rest[0]>1 and rest[1]/rest[0]<1
# p is the sum of squared lattice spatial momenta
for m in [R(1)/2,R(0)]:
    for d in [1,3]:
        k=1/R(d).sqrt()
        p=4*d*(k/2).sin()**2
        e,w,lapse,imp=mode(m,p)
        out=[s*rest[0]/(e*r)-1 for s,r in zip([lapse,w,imp],[rest[2],rest[1],rest[3]])]
        show(f'm={float(m)} axes={d} E w min Psum Pkin',e,w,lapse,p/w,d*k*k.sin()/w)
        show('dlog(clock ratio)/dN calibrated min conserved improved',*out)
        assert out[0]>R('.001') and out[1]<R('-.001')
        assert out[2]-out[1]>R('.001')
        assert p/w>d*k*k.sin()/w
show('homogeneous 2b^2 jump', (b/2)**4)
