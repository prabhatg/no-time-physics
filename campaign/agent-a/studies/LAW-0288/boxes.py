"""Arb interval tests. Zero-mode-subtracted periodic lattice."""
from flint import ctx,arb
from itertools import product
ctx.prec=160
def fmt(*v):return ' '.join(x.str(13) for x in v)
def assert_same(a,b):
    assert (a-b).contains(0) and abs(a-b)<arb("1e-30")
def pole(t):
    beta=arb(4)
    a=arb(1)/4
    C=1-a
    disc=((beta+t)**2-4*C*t*beta).sqrt()
    x=2*t*beta/(beta+t+disc)
    y=(beta+t+disc)/(2*C)
    assert 0<x<t<y
    R=1+(a*t/3)/(beta-a*t/3)
    v=(t-x)*(y-t)/(x*y)
    assert_same(v,3*(1-1/R))
    return x,y,R
for t in [1,2,4,8,12]:
    print('t',t,'low and high squared, static ratio',fmt(*pole(arb(t))))
p=arb.pi()
Z=arb(2)
cal=2*(p/8).sin()
gain=(cal**4/(2*Z*cal))/(cal**3)
assert_same(gain,arb(1)/4)
print('bare calibration W/k^3',fmt(gain))
for L in [8,12,16,24,32,48,64]:
    d=2*(p/L).sin()
    for count in range(1,4):
        t=d*d*count
        k=t.sqrt()
        speed=(p/L).cos()
        W=k**4/(2*Z*k)
        pred=gain/t
        assert_same(pred,W/k**5)
        x,y,R=pole(t)
        print('mode',L,count,'k W bare_gain/t speed x y R',fmt(k,W,pred,speed,x,y,R))
    # Pair +/−n_i in each coordinate. Odd sine factors then cancel.
    I=range(L//2+1)
    cos=[[ (2*p*(m*i)/L).cos() for i in I] for m in range(4)]
    mult=[1 if i==0 or i==L//2 else 2 for i in I]
    terms=[(2*(p*i/L).sin())**2 for i in I]
    diff=arb(0)
    green=[arb(0) for _ in range(4)]
    corr=[arb(0) for _ in range(4)]
    massive=[arb(0) for _ in range(4)]
    for i,j,l in product(I,repeat=3):
        t=terms[i]+terms[j]+terms[l]
        weight=mult[i]*mult[j]*mult[l]
        # static R/t−1/t = 1/(48−t), include zero in this massive check
        for r in range(4):
            factor=weight*cos[r][i]
            massive[r]+=factor/(36+t)
            corr[r]+=factor/(48-t)
        if i+j+l==0:continue
        q=weight/t
        diff+=q*(cos[3][i]-cos[2][i]*cos[2][j]*cos[1][l])
        for r in range(4):green[r]+=q*cos[r][i]
    assert_same(6*(green[0]-green[1]),arb(L**3-1))
    assert diff>0
    for r in range(4):
        assert massive[r]>0
        assert_same(corr[r],(-1)**r*massive[r])
    print('L',L,'G300-G221',fmt(diff/L**3),'correction with zero included, r=1,2,3',fmt(*[v/L**3 for v in corr[1:]]))
print('checkerboard axis length',fmt(1/arb(19).acosh()),'inherited strip',fmt(1/(arb(76)/55).log()))
