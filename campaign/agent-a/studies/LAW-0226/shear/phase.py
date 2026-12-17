from flint import arb as A,ctx
ctx.prec=144
B=8*A(2).log()/3
C=A(283)/60
# Rounded outwards from the rational fits in screen.log, checked here
for line in open('screen.log'):
    if line.startswith('bracket,'):
        fields=line.split('p3 ',1)[1].replace('] [',']|[').split('|')
        assert A(fields[0])<A('.112') and A(fields[1])>A('1.35')
scale=(2*A.pi()/B).sqrt()
c=A.pi()**2*C*A('.112').sqrt()/(2*A(1).exp()*A('1.35'))
print('Planck length in cutoff lengths, coefficient',scale.str(10),c.str(10))
for loga in (6,9,12,15,18):
    for d in (A('.01'),A('.05')):
        eps=c/(scale*d*10**loga)
        vals=[4*A.pi()*eps/(3*A(r).log()) for r in [2,4,8,16,64]]
        assert all(x<A('.01') for x in vals)
        print('log10 a, d/a, log potential bound, relative signal bounds',loga,float(d),*(x.str(5) for x in [eps]+vals))
