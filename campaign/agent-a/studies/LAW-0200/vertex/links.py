"""Independent rational link test. Real waves on a repeated 4x4 tile."""
from fractions import Fraction as F
from itertools import product

cells=list(product(range(4),repeat=2))
cos=(1,0,-1,0)
def curl(ax,ay):
    return {(i,j):ax[i,j]+ay[(i+1)%4,j]-ax[i,(j+1)%4]-ay[i,j] for i,j in cells}
def shifted(x,i,j):
    return x[i%4,j%4]
def action(x,d,r):
    score=0
    for i,j in cells:
        t=(1-2*d+r)*x[i,j]
        for a,b in product((-1,1),repeat=2):
            t+=r*shifted(x,i+a,j+b)/4
            t+=(d-r)*(shifted(x,i+a,j)+shifted(x,i,j+b))/4
        score+=t*t
    return score
f={(i,j):i*j*j+3*j-4*i for i,j in cells}
gradx={(i,j):shifted(f,i+1,j)-v for (i,j),v in f.items()}
grady={(i,j):shifted(f,i,j+1)-v for (i,j),v in f.items()}
assert not any(curl(gradx,grady).values())
print('d r 40 80 44 88 48')
pairs=[(0,0),(F(1,2),F(1,4)),(1,1),(0,-1),(F(1,2),0),
       (F(1,2),F(1,2)),(F(3,4),0),(F(3,4),1)]
for d,r in pairs:
    d,r=F(d),F(r)
    row=[d,r]
    for a,b in ((1,0),(2,0),(1,1),(2,2),(1,2)):
        wave={(i,j):cos[(a*i+b*j)%4] for i,j in cells}
        phi=curl(gradx,{k:grady[k]+wave[k] for k in wave})
        norm=sum(p*p for p in phi.values())
        value=action(phi,d,r)/norm
        assert value==(1-d*(2-cos[a]-cos[b])+r*(1-cos[a])*(1-cos[b]))**2
        row.append(value)
    X,Y,A,B,C=row[2:]
    assert Y-4*X+3==4*d
    assert 16*A+B-8*C+5+2*Y-16*X==8*r
    print(*row)
# uniform flux backgrounds in units of pi/2
for winding in (1,2):
    phi=curl(gradx,{(i,j):grady[i,j]+winding*i for i,j in cells})
    assert all(p%4==winding for p in phi.values())
    first=2*(1-cos[winding])
    second=F(1-cos[2*winding%4],2)
    third=first+(1-cos[winding]**2)**2
    print('flux',winding,first,second,third)
    assert (first,second,third)=={1:(2,1,3),2:(4,0,4)}[winding]
