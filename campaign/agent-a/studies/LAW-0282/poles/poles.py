"""Enclose zeros by comparison with their linearizations on circles."""
from flint import arb as R, acb as C, ctx
from z3 import Solver, Reals, unsat, sat
ctx.prec = 256
r = R('1e-12')
k = 3/R(2).log()

def heat(z,repair):
    assert abs(z) < 40
    term = F = C(1)
    for n in range(1,181):
        term = -term*z/(4*n+2)
        F += term
    err = R(0,2*abs(term))
    F += C(err,err)
    dF = (1-(1+z/2)*F)/(2*z)
    return (12*((1+z/4)*F-1)+repair*z,
            12*(F/4+(1+z/4)*dF)+repair)

def bubble(s):
    a = 1+4/s
    if a.real < 0 and abs(a.imag) < R('1e-6'):
        b = (-a).sqrt()
        B = -(1/b).atan()/b
    else:
        b = a.sqrt()
        B = (1/b).atanh()/b
    return ((-C(1)/3-a+a*a*B)/3,(C(1)/6-2*(a*B-1)/s)/s)

def matched(z,c):
    D = c+1/z
    dD = -1/z**2
    for n in (1,2,4):
        J,dJ = bubble(z/n)
        D += k*J
        dD += k*dJ/n
    return z*z*D, 2*z*D+z*z*dD

def logonly(z,c):
    D = c+1/z+k*(z.log()/2-R(8).log()/6-R(4)/3)
    return z*z*D, 2*z*D-1+k*z/2

def show(v):
    return v.str(12)
def check(f,c,x,y='0',sign=0):
    z = C(x,y)
    box = z+C(R(0,r),R(0,r))
    K,d = f(z,c)
    db = f(box,c)[1]
    ratio = (abs(K)/r+abs(db-d))/abs(d)
    assert ratio < 1
    res = 1/db
    if y == '0':
        assert res.real*sign > 0
        res = res.real
    else:
        assert box.imag > 0
    print(f.__name__,c, 'center',x,y,'ratio <',float(ratio.upper())*1.001)
    print('scale',show(abs(box).sqrt()), 'residue',show(res))

print('acb 256 bits, radius 1e-12; positive imaginary centers imply conjugate too')
check(heat,0,'6.7681241708048784392050',sign=-1)
check(heat,0,'6.6771772451803399921942','32.9897527653216109023116')
check(heat,1,'2.6874803194998493147926','12.9598470614842729313409')
check(matched,0,'-0.20833491927936635233415','2.83105858925290957574885')
check(matched,1,'-1.1925727007212567512566',sign=-1)
check(matched,-1,'1.16046525394957816831986',sign=-1)
check(matched,-1,'10.1682214332641812540129',sign=1)
edge = C(3)/4+k*(-C(1)/9+bubble(C(-2))[0]+bubble(C(-1))[0])
assert edge.real > 0
print('D(-4+) c=1',show(edge))
print('threshold c_edge',show(1-edge))
def critical(z):
    return (-1/z-k*sum(bubble(z/n)[0] for n in (1,2,4)),
            -1+k*z*z*sum(bubble(z/n)[1]/n for n in (1,2,4)))
for l,u,sg in [('-3.99','-0.01',-1),('0.01','50',1)]:
    lo,hi=R(l),R(u)
    assert sg*critical(C(lo))[1].real < 0 < sg*critical(C(hi))[1].real
    for _ in range(120):
        m=(lo+hi)/2
        val=sg*critical(C(m))[1].real
        assert not val.contains(0)
        if val < 0:
            lo=m
        else:
            hi=m
    zb=lo.union(hi)
    cc=critical(C(zb))[0].real
    print('double pole',show(zb),'c',show(cc))
    if sg==1: assert -1 < cc < 0
    if sg==-1: assert 0 < cc < (1-edge).real

for l,u,sign in [('0.01','0.2',-1),('10','100',1)]:
    lo,hi=R(l),R(u)
    for _ in range(90):
        m=(lo+hi)/2
        val=sign*logonly(C(m),0)[0].real
        assert not val.contains(0)
        if val < 0:
            lo=m
        else:
            hi=m
    check(logonly,0,m.str(22,radius=False),sign=sign)

x,d,y,a,b,t = Reals('x d y a b t')
for name,test,result in [
    ('negative residue', [x!=0,d<0,y*x*x*d==1,y>=0],unsat),
    ('strict CS', [a>=0,a<=1,b<=1,a*b>1],unsat),
    ('positive axis ordering', [a>b,b>0,t>=4,a*(t+b)<=b*(t+a)],unsat),
    ('negative axis ordering', [a>b,b>0,t>=4,a<4,a*(t-b)<=b*(t-a)],unsat),
    ('Weyl anomaly cancellation', [a>=0,b>=0,t>=0,a+b+t>0,a+6*b+12*t==0],unsat),
    ('finite local freedom', [x>0,y>0,x+y*d==0,d<0],sat)]:
    S=Solver()
    S.add(*test)
    outcome=S.check()
    assert outcome==result
    print('Z3', name, outcome)
