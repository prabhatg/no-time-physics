from flint import arb,ctx
ctx.prec=160
planck=arb('1.616255e-35')
k0=arb('1e-19')
def fmt(x):
    assert x.rel_accuracy_bits()>115
    return x.str(10,radius=False)
for n,coeff in [(1,3),(1,'3.40'),(1,'4.29'),(100,'3.40'),(100,'4.29'),(120,'3.40'),(120,'4.29')]:
    ell=planck*arb(n).sqrt()/arb(coeff)
    relic=arb(n)**(-arb(4)/11)
    print('species',n,coeff,'ell',fmt(ell),'legacy factor',fmt(relic),'conditional GeV',*[fmt(relic*arb(s)) for s in ['17.67144','29.16','8.208032','9.727712']])
    for exp in [-18,-15,-12,-6,0]:
        L=arb(10)**exp
        z=ell**2*L**3
        req=(arb('.07')*z/arb('.05')).root(5)
        print('logL',exp,'necessary_k_05',fmt(req),'necessary_k_1e-12',fmt((arb('.07')*z*10**12).root(5)))
        for k,name in [(k0,'fixed'),((ell*L**3).root(4),'running'),(ell,'bare')]:
            assert k<L/2
            lo=arb('.07')*z/k**5;hi=16000*z/k**5
            assert lo<hi
            if exp==0:assert lo>arb('.05') or k>k0
            print(name,fmt(k),fmt(lo),fmt(hi),'above-ceiling' if k>k0 else 'within-ceiling',*['excluded' if lo>arb(t) else 'below' if hi<arb(t) else 'unresolved' for t in ['.05','1e-12']])
I=-arb(-1).ei()*arb(1).exp()
assert arb('.5963')<I<arb('.5964')
print('exp(1) E1(1)',I)
p=arb.pi()
C=4/arb(6).sqrt()
lower=C*arb('.65')*29/32*(p/512).sqrt()
def A(x):return p*arb(6).sqrt()/4/arb(x).sqrt()
upper=C*(64*A('.5').sqrt()+96*((4/arb(1).exp()+2304)*A('.25')).sqrt())
assert lower>arb('.07') and upper<16000
print('SD constants',lower,upper)
