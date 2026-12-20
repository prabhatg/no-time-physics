"""Independent exact tests, zero frequency and nonzero wave vector along z."""
from fractions import Fraction as F
from itertools import product

zero = F(0)
points = [(F(x,5), F(y,5)) for x,y in product(range(-5,6), repeat=2)
          if x*x + y*y == 25]
# stress components tt, tx, ty, xx, yy, xy
dust = (F(1), zero, zero, zero, zero, zero)
sources = [dust] + [(F(1), x, y, x*x, y*y, x*y) for x,y in points]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def target(a,b):
    def trace(t):
        return -t[0] + t[3] + t[4]
    return dot(a, (b[0], -2*b[1], -2*b[2], b[3], b[4], 2*b[5])) - trace(a)*trace(b)/2

def channels(t):
    e,x,y,u,v,w = t
    return (e+u+v, u-v, 2*w), (u+v, 2*x, 2*y)

def response(a,b,negative=-1):
    pa,na = channels(a)
    pb,nb = channels(b)
    return (dot(pa,pb) + negative*dot(na,nb))/2

def scalar(a,b):
    return channels(a)[0][0]*channels(b)[0][0]/2

def family(t,sign):
    p,n = channels(t)
    return p + tuple(sign*x for x in n)

def error(fn):
    return max(abs(fn(a,b)-target(a,b)) for a,b in product(sources,repeat=2))

for i,a in enumerate(sources):
    assert scalar(dust,a)==target(dust,a)==response(dust,a)
    if i:
        for j,b in enumerate(sources[1:]):
            assert target(a,b)==(1-dot(points[i-1],points[j]))**2
assert error(scalar)==2 and error(response)==0
print('sources',len(sources),'ordered pairs',len(sources)**2,
      'dust row exact; errors scalar, constrained',error(scalar),error(response))
a,b=sources[1],sources[-1]
def difference(fn):
    return fn(a,a)+fn(b,b)-2*fn(a,b)
assert difference(target)==-8 and difference(scalar)==0
print('opposite beam quadratic: target, scalar', difference(target),difference(scalar))
cross=lambda a,b:dot(family(a,+1),family(b,-1))/2
within=lambda a,b:dot(family(a,+1),family(b,+1))/2
assert error(cross)==0 and within(a,a)==5
print('two-family cross error',error(cross),'within-family beam diagonal',within(a,a))

B=625
nodes={F(1,k*k):v for k,v in [(7,24),(15,20),(20,15),(24,7),(25,0)]}
def vertex(z):
    y=zero
    for x,f in nodes.items():
        for w in nodes:
            if w!=x:
                f=f*(z-w)/(x-w)
        y+=f
    return y

print('inverse q, vertex, negative-channel coefficient, max error')
for k in [7,15,20,24,25,50]:
    z=F(1,k*k)
    coefficient=z*(vertex(z)**2-B)
    mismatch=error(lambda a,b: response(a,b,coefficient))
    print(k,vertex(z),coefficient,mismatch)
    if z in nodes:
        assert vertex(z)==nodes[z] and mismatch==0
    else:
        assert coefficient>=F(-1,4)
        assert response(a,a,coefficient)-target(a,a)>=F(3,2)
print('polynomial vertex at zero',vertex(zero))
assert error(lambda a,b:response(a,b,0))==F(5,2)
print('limiting residue max error',F(5,2))
