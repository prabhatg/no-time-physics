"""Static identities in fractions, translating retarded pairs in 65-place Decimal."""
from decimal import Decimal as d, getcontext
from fractions import Fraction as f

getcontext().prec = 65
one = f(1)


def pole(w, E=0, V=0, Y=0, r=0, m=0):
    w,E,V,Y,r,m = map(f, (w,E,V,Y,r,m))
    assert 0 < w <= 1 and min(E,V,Y,m,Y*m-r*r) >= 0
    return w, Y+w*w*E/2-w*V, r+w*E/2, m-E/2, V-2*w*E, E


def view(ps, gamma, m, ratio):
    # ratio = f/H
    A,B,C,D,E = map(sum, list(zip(*ps))[1:])
    assert A == one/2 and 2*B == gamma and C+E/2 == m
    assert E == gamma**2-2*m and D == -2*E*ratio
    return 8*(E*ratio-1)-4*(gamma-1), 2*sum(p[1]/p[0] for p in ps)-1


def dec(q):
    return d(q.numerator)/d(q.denominator)


def retarded(ps, u, along):
    # R=1, along=(n.v)^2/u. Both orderings use the retarded point cone.
    ans = d(0)
    for p in ps:
        w,A,B,C,D,E = map(dec,p)
        assert w > u
        c = w.sqrt()
        weight = (A+(2*B+D)*u+(C+E)*u*u)/(1-u)
        for sign in [-1,1]:
            nv = sign*(u*along).sqrt()
            dt = (nv+(nv*nv+w-u).sqrt())/(w-u)
            R = (1+2*nv*dt+u*dt*dt).sqrt()
            assert abs(R-c*dt) < d('1e-58')
            ans += weight/(R-(nv+u*dt)/c)
    return ans


gr = [pole(1,E=1)]
m = f(1,64)
types = [[(1,one)],[(f(1,2),one)],[(1,one/2),(f(1,3),one/2)]]
tests = [('GR',gr,view(gr,one,0,one))]
for name,atoms,a2 in zip(['fast','single','mix'],types,[0,one/32,one/32]):
    ps = [pole(1,E=1-2*m)]
    for w,frac in atoms:
        ps.append(pole(w,Y=m*frac,r=m*frac,m=m*frac))
    a = view(ps,one,m,one)
    assert a == (-one/4,a2)
    tests.append((name,ps,a))

g,b,t = f(11,10),f(1,20),one/2
E = g*g-2*b
V = 2*E*(1-t)
r = (g-E)/2
slack = V-E*(g-1)**2/(4*b)
wv = 1-slack/V
ps = [pole(1,E=E,Y=r*r/b,r=r,m=b),pole(wv,V=V)]
a = view(ps,g,b,t)
assert a[1] == -2*slack and wv == one/20
tests.append(('bound',ps,a))
u = d('1e-16')
print('case   alpha1   alpha2   retarded pair extraction')
for name,ps,(a1,a2) in tests:
    diffs = [(retarded(ps,u,l)-retarded(gr,u,l))*2/u for l in (0,1)]
    assert abs(diffs[1]+dec(a1)) < d('1e-12')
    assert abs(diffs[0]-diffs[1]-dec(a2)) < d('1e-12')
    print(name,a1,a2,'pass')

print('u parallel_fraction excess_in_GR_ratio')
for u in (d(1)/100,d(1)/25,d(1)/9,d('1e-10')):
    for l in (d(1),d('.5'),d(0)):
        z = u*(1-l)/(1-u*(1-l))
        ratios = []
        ref = retarded(gr,u,l)
        for atoms,(_,ps,_) in zip(types,tests[1:]):
            val = retarded(ps,u,l)/ref
            moments = sum(dec(frac)/(1-z*dec(one/w-1)).sqrt() for w,frac in atoms)
            alt = 1+2*dec(m)*(((1+u)/(1-u))**2*moments-1)
            assert abs(val-alt) < d('1e-40')
            ratios.append(val)
        gap = ratios[2]-ratios[1]
        if l == 1:
            assert abs(gap) < d('1e-40')
            gap = d(0)
        else:
            assert gap > 0
            if l == 0:
                if u >= d('.01'):
                    assert gap > d('1e-7')
                else:
                    assert abs(gap/u**2/(3*dec(m)/4)-1) < d('1e-8')
        print('%.8g %.1f %.12g'%(u,l,gap))
print('retarded-time, PPN, PSD and fourth-order checks passed')
