from flint import arb as A,ctx
ctx.prec=182
for n in (1000,10000,100000):
    m=13*n+5
    phi=12*(1/A(m)).atan()
    k=phi.sin();w=1-phi.cos()
    pop=(w/k)**2
    print('n',n,'k W min weight, occupation bound',*[z.str(13) for z in (k,w,1-5*pop,pop)])
    assert k>0 and 3*k/2<A('.01') and 100*w<k and 1-5*pop>A('.9995')
    # orientation of mod13 is fixed, i->5. fwd hop has power +6.
    assert (m-5)%13==0 and (m+5)%13==10
    bound=4*(m*m+1)**6
    print('denominator digits',len(str(bound)))
    assert 4*4096*3+64*(32+12+45*16**2)<10**6
