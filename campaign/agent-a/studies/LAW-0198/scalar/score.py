from flint import arb as A, ctx
ctx.prec=128
def show(a):
    def floor(x):return int((10000*x.lower()).floor().unique_fmpz())
    return f'{floor(a)}..{-floor(-a)}'
scores={}
print('Sea 2h Refit V M C1 E0 E1 gapV1 B0 B2 C1res E1res BoostRatio S SG Scontact S/Scontact')
for line in open('verified.log').readlines()[1:]:
    sea,h,t,d,*y=map(int,line.split())
    fit=int(t!=6250000)
    assert not fit or h==2
    key=(sea,h,fit)
    assert key not in scores
    v,c,e,w,g,f=[A(x,5)/10000000 for x in y[:-1]]
    m,a,u,b=c-v,e-v,g-v,f-v
    gap=w-v
    assert abs(m-1)<A('0.00001') and m>0 and a>0
    assert u>m and b>a
    assert gap>u-m and gap>b-a
    r=u-A(5).sqrt()
    if fit: assert abs(r)<A('0.00001')
    q=b-(a*a+4).sqrt()
    x=2*m-a
    z=m+u-b
    data=[v,m,u,a,b,gap,x,z,r,q]
    if h:
        assert z>x>0
        K=(4*m*m+4).sqrt()-(a*a+4).sqrt()
        s=z/K
        assert s>x/K>A('1.41421')
        d=u-m
        G=(1/x+2/(x+2*d)+1/(x+4*d))/4
        contact=2*d/((1+4*d*d*G*G).sqrt()+2*d*G-1)
        assert contact>x and abs((1/contact+1/(contact+2*d))/2-G)<A('.01')
        data.extend((z/x,s,x/K,contact/K,z/contact))
        scores[key]=s
    else:
        assert abs(x)<A('0.00001') and abs(z)<A('0.00001')
        scores[key]=None
    print(*key,*map(show,data))
assert len(scores)==8
for fit in (0,1):assert scores[1,2,fit]>scores[0,2,fit]
assert scores[1,1,0]>scores[0,1,0]
