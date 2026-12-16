from flint import arb as A,ctx
ctx.prec=180
C=A.pi()**2/(12*A(2).log()**2)
print('C',C.str(12))
for x in [A.pi()/3,A('.3'),A('.1'),A('.03'),A('.01')]:
    t=x/2
    for n in [0,10**6,10**8,10**10]:
        err=(2*A(40).log()/n).sqrt()/A('.8') if n else 0
        d=x.sin()-2*err
        # d <= t (1+B/E) + t² C (B/E)²/2
        r=2*(d-t)/(t*(1+(1+2*C*(d-t)).sqrt())) if d>t else A(0)
        assert r<1
        print('chi,N,minimum B/E, exclusions',x.str(8),n,r.str(8),*[int(d>t*(1+A(b))+t*t*C*A(b)**2/2) for b in ['0','.25','.5','.9','1']])
