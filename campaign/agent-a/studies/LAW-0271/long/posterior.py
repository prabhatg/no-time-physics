"""Finite prior on floor and exponent. Integrate the positive amplitude in Arb."""
from flint import ctx,arb as A
from pathlib import Path
from math import sqrt,exp,log
ctx.prec=160
def rows(tag):
    return [list(map(A,l.split())) for l in Path(tag+'.data').read_text().splitlines()[1:]]
def blocks(r,t0):
    valid=[]
    for row in r:
        if row[0]<t0:continue
        if row[2]>=A('.05'):break
        valid.append(row)
    return [valid[j:j+5] for j in range(0,len(valid)-4,5)]
def run(r,t0,kind,scale,hold=False):
    sets=blocks(r,t0)
    n=len(sets)
    if n<5:return None
    train=sets[:(3*n)//4] if hold else sets
    ys=[sum(z[3] for z in b)/5 for b in train]
    bins=[A(0) for i in range(121)]
    var=A(scale)**2
    # equally weighted exponent grid, common A uniform [0,.5].
    # p scales the power or the exponential per unit t0.
    for j in range(1,17):
        p=A(j)/8
        def basis(t):
            return (t0/t)**p if kind=='pow' else (-p*(t/t0-1)).exp()
        xs=[sum(basis(z[0]) for z in b)/5 for b in train]
        U=sum(x*x for x in xs)
        V=sum(x*y for x,y in zip(xs,ys))
        L=sum(xs);Y=sum(ys);Q=sum(y*y for y in ys)
        h=(U/(2*var)).sqrt()
        for i in range(121):
            b=A(i)/500
            best=(V-b*L)/U
            m=Q-2*b*Y+len(train)*b*b-U*best**2
            weights=((-m/(2*var)).exp()/h)*((h*best).erf()+(h*(A('.5')-best)).erf())
            bins[i]+=weights
    S=sum(bins)
    assert S>0
    P=sum(bins[:88])/S
    mean=sum(i*v for i,v in enumerate(bins))/(500*S)
    quantiles=[]
    for a in (5,50,95):
        y=A(0)
        for i,v in enumerate(bins):
            y+=v
            if 100*y>a*S:
                assert 100*(y-v)<a*S
                quantiles.append(i/500)
                break
    assert len(quantiles)==3
    print(kind,scale,t0,'train' if hold else 'all',len(train),P.str(8),mean.str(8),*quantiles)
    return P
def forecast(r,t0):
    # Profile a second, independent diagnostic on the first three quarters.
    import numpy as np
    sets=blocks(r,t0)
    n=len(sets);i=3*n//4
    if n<5:return
    y=np.array([sum(float(z[3]) for z in b)/5 for b in sets])
    tt=np.array([[float(z[0])/t0 for z in b] for b in sets])
    for kind in ('pow','exp'):
        best=(1e10,)
        for j in range(1,17):
            p=j/8
            x=(tt**(-p) if kind=='pow' else np.exp(-p*(tt-1))).mean(axis=1)
            for k in range(121):
                f=k/500
                amp=np.clip(x[:i]@(y[:i]-f)/(x[:i]@x[:i]),0,.5)
                z=f+amp*x
                loss=sum((z[:i]-y[:i])**2)
                if loss<best[0]:best=(loss,f,p,z)
        res=best[-1][i:]-y[i:]
        print('holdout',kind,t0,n-i,best[1],best[2],round(float(np.mean(res**2)**.5),6),round(float(max(abs(res))),6))
print('blocks of 5 samples. shape sigma start selection blocks Pbelow mean q05 q50 q95')
for tag in ['fast','small','finer','second','wide']:
    r=rows(tag);e0=r[0][1]
    v=[z for z in r if z[0]>=4800 and z[2]<A('.05')]
    drift=max(abs(z[1]/e0-1) for z in r)
    print(tag,'last valid t UV J last5mean last actual J UV max drift',*(z.str(8) for z in [v[-1][0],v[-1][2],v[-1][3],sum(y[3] for y in v[-5:])/5,r[-1][3],r[-1][2],drift]))
    for t0 in ([2400,4800,9600] if tag in ['finer','second','wide'] else [4800]):
        forecast(r,t0)
        for kind in ['pow','exp']:
            run(r,t0,kind,'.004')
            if t0==4800:
                run(r,t0,kind,'.010')
                run(r,t0,kind,'.004',True)
