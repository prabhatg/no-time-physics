"""Complete the bundle-only Atiyah test on a16 and a23 using all geometry columns."""
from limit import Model, invariant, lift, variation, add, mul, H, sign, closed, cech, Q

def anti(a,b):
    w=mul(a,b);add(w,mul(b,a))
    return w

f=(0,1,1,1)
M=Model(f)
A,_,T,_=invariant(M)
X=[lift(M,v) for v in A]

def prim(w):
    closed(M,w)
    v=w;z={}
    for n in range(7):
        h=H(v)
        add(z,h,sign(n))
        if not h:break
        v=M.delta(h)
    left,g=T.reduce(M.retract(w),{})
    assert not left
    add(z,lift(M,g),-1)
    d=M.delta(z);add(d,cech(z))
    assert d==w
    return z

for i,j,extra,partner in [(16,23,(0,5),1),(23,16,(1,4),7)]:
    a,b=X[i],X[j]
    for m in [(0,4),(1,5),(2,6),(3,7),(0,5),(1,4),(0,2,3),(1,2,3),(4,6,7),(5,6,7)]:
        w=variation(f,m).delta(a)
        # v=v_minus/t + v_zero - t p
        v_minus={};v_zero={}
        if m==(0,4):
            add(v_minus,b,-1)
            v_zero=prim(anti(a,b))
        if m==extra:
            add(v_zero,X[partner],2)
        closed(M,v_minus)
        d=M.delta(v_zero);add(d,cech(v_zero));add(d,anti(a,v_minus))
        assert not d
        r=w.copy();add(r,anti(a,v_zero))
        p=prim(r)
        assert not anti(a,p)
        t=Q(2,7)
        v=v_zero.copy();add(v,v_minus,1/t);add(v,p,-t)
        d=M.delta(v);add(d,cech(v));add(d,anti(a,v),t);add(d,w,t)
        assert not d
        print('a',i,'geometry',m,'terms in v[-1], v[0], v[1]',len(v_minus),len(v_zero),len(p))
    print('bundle Atiyah rank 0 on all nine moduli at nonzero amplitude, direction',i)
