from flint import arb as A,ctx
ctx.prec=160
C=32*A.pi()**2*(A('1555848.307')/A('9059.32'))**4
for shift,b in [('.0874414','1.75'),('.1874414','2.75')]:
    S=(4*A(shift)).exp()
    B=A(b)
    assert 1<B<100
    n=C*(B-S)/(B**4/12-B/3+A(1)/4)
    print('delay B S lower_N_times_fpeak',shift,b,S.str(12),n.str(12))
    for N in [1,100,10**6,10**10]:
        print('N fpeak_lower u_lower',N,(n/N).str(11),(1+n/N).log().str(10))
    loose=C*(B-S)/(B**4/12-B/3+A(1)/4+(B-1)/4)
    print('p_le_star lower_N_times_fpeak',loose.str(11))
