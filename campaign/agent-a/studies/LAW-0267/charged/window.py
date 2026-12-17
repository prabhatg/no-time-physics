from flint import arb as A,ctx
ctx.prec=180
B=16*A.pi()**2
M=A('2.435e18')
f=(M*A('.938272')).sqrt()
E=A('2992.8911105')
ms=A('9059.32')
rows=[(100000,9),(30000,12),(1100,2)]
original=[(45000,15),(300000,6),(1100,2)]
def show(s,*x):print(s,*[A(i).str(9) for i in x])
show('C here, B multiplicities',*(sum(A(m)**4*d/B for m,d in z) for z in [rows,[(100000,6),(30000,6)]]))
def cold(d,m):
    t=d/A(m)**2
    return t-t*t*(1+1/t).log()
def delta(d,m):
    return A('1e9')*d/((m*m+d).sqrt()+m)
for m in [100000,30000]:
    d=B*2993/(2*6*m*m)
    show('B mass Δ sqrtΔ split eV',m,d,d.sqrt(),delta(d,m))
for rate in map(A,['1','.005']):
    print('budget',rate.str(3))
    for tag,group in [('D or U',[(100000,3)]),('Q',[(30000,6)]),('L',[(1100,2)]),('common',rows),('old',original)]:
        s=sum(m*m*d for m,d in group)
        for name in ['moment','cold']:
            def cost(x):
                return sum(A(m)**4*d/B*(cold(x,m) if name=='cold' else 2*x/(A(m)**2)) for m,d in group)
            d=B*rate*E/s
            if name=='moment':d=d/2
            else:
                up=d*A('1.00001')
                assert cost(d)<rate*E<cost(up)
                for j in range(65):
                    mid=(d+up)/2
                    if cost(mid)<rate*E:d=mid
                    else:
                        assert cost(mid)>rate*E
                        up=mid
                d=d.union(up)
            show(name+' '+tag+' Δ sqrtΔ splits_eV',d,d.sqrt(),*[delta(d,m) for m,_ in group])
    # One real unpaired scalar +C/4 z² ln z at cold Taylor subtraction, residual −C/8.
    mass=(8*B*rate*E).root(4)
    show('unpaired maximum mass g, q(A=f)',mass,mass/f,mass**2/(4*ms**2))
    assert mass<ms*2
for e in map(A,['.5','.99']):
    L=(1-e.sqrt()).root(4)
    U=(1+e.sqrt()).root(4)
    amp=(U-L)/2
    show('e rmin rmax amplitude g_min',e,L,U,amp,2*ms/(f*amp))
    for m,d in rows:
        show('m g q q_outer q_inner',m,m/f,(m*amp/(2*ms))**2,(m*(U-1)/(2*ms))**2,(m*(1-L)/(2*ms))**2)
m=A(1100)
w0=ms**3/(32*A.pi()*f**2)
g=(1-4*m*m/ms**2).sqrt()
wb=8*m**4/(8*A.pi()*f**2*ms)*g
wf=2*m**2*ms/(8*A.pi()*f**2)*g**3
H=A('1555848.307')**2/(3*M*M).sqrt()
show('Γ0 boson fermion Γb/Γ0 Γf/Γ0 Γb/H Γsum/H',w0,wb,wf,wb/w0,wf/w0,wb/H,(wb+wf+w0)/H)
for rate in map(A,['1','.005']):
    for tag,rr in [('light',rows),('old',original)]:
        d=B*E*rate/sum(m*m*a for m,a in rr)
        def cur(d):
            return sum(4*m*m*a*d*(1+A(m)**2/d).log()/(B*f*f*H**2) for m,a in rr)
        show('leading Δ curvature/H² rate '+tag,rate,cur(d))
        lo,hi=A('1e-16'),d*100
        for i in range(80):
            mid=(lo+hi)/2
            if cur(mid)<A('.052662'):lo=mid
            else:hi=mid
        assert cur(lo)<A('.052662')<cur(hi)
        show('curvature only Δ soft '+tag,lo.union(hi),lo.union(hi).sqrt())
