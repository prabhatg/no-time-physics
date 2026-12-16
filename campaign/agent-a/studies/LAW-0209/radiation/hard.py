from flint import arb as A,ctx
ctx.prec=265
pi=A.pi()
i={k:A(v) for k,v in (l.split() for l in open('inputs.txt'))}
alpha=1/i['inverse_alpha']
def pr(k,*vs):
    print(k,*[v.str(15) for v in vs])
def poly(n,x,h=False):
    # S_(n−1),2 has the additional H_{k−1} in the numerator
    y=A(0);H=A(0);p=A(1)
    for j in range(1,241):
        p*=x
        y+=p*(H if h else 1)/j**n
        H+=A(1)/j
    assert abs(x)<A('.51') and n>=2
    y+=A(0,abs(p)*abs(x)/(1-abs(x)))
    if not h:assert y.overlaps(x.polylog(n))
    return y
def kkv():
    r=3-2*A(2).sqrt()
    l=A(2).log();u=A(3).log();t=r.log()
    z=pi**2/6;y=A(3).zeta();w=pi**4/90
    h=A(1)/3
    a=(A(56)/27-901*z/216-11303*w/192+19*l/6-2701*z*l/108
       +253*z*l**2/24+251*l**4/144+913*z*u**2/64+83*u**4/256
       -21*z*l*t/4-49*z*t**2/16+7*l*t**3/16+35*t**4/384
       +581*z*poly(2,h)/16-(21*l+7*t)*poly(3,-r)/2
       +(63*l/4+63*t/8)*poly(3,r)-249*poly(4,-h)/32
       +249*poly(4,h)/16+251*poly(4,A(1)/2)/6
       +7*(poly(4,-r)-poly(3,-r,True))
       +63*(poly(3,r,True)-poly(4,r))/4+11449*y/432-91*y*l/6-35*y*t/8
       +(49*z*t/2-7*t**3/72-35*t*poly(2,r)/6+35*poly(3,r)/6
         -175*poly(2,r,True)/3+14*poly(2,r*r,True)/3+119*y/3)/A(2).sqrt())
    return 9*a/(2*(pi**2-9))
if __name__=='__main__':
    para=pi**2/4-5
    ortho=kkv()
    print('KKV A',ortho.str(40))
    assert abs(ortho+A('10.286614808628262240150169210991'))<A('1e-29')
    assert abs(ortho+A('10.286606'))<A('.000010')
    LO=[alpha**5/2,2*(pi**2-9)*alpha**6/(9*pi)]
    K=[1+alpha*a/pi for a in (para,ortho)]
    rates=[w*i['mass_eV']/i['hbar']/10**6 for w in LO]
    ratios=[]
    for tag,r,k in zip(['para','ortho'],rates,K):
        ref=i[tag]
        ratios.append(ref/r)
        pr(tag+' tree hard NLO us^-1 ps relative residual pulls',r,k,r*k,10**6/(r*k),r*k/ref-1,(r*k-ref)/i[tag+'_unc'])
        assert abs(r*k/ref-1)<A('.01')
        assert abs(r*k-ref)>i[tag+'_unc']
    a,b=ratios
    x=2*a*b/(a+b);d=(a-b)/(a+b)
    pr('universal fit required multipliers, optimal, worst, singlet-calibrated triplet residual',a,b,x,d,a/b-1)
    assert A('.005')<d<A('.01') and a/b-1>A('.01')
    # one EFT witness with identical singlet and distinct positive triplet coefficient
    pr('singlet-fixed triplet with +10 alpha/pi, residual',rates[1]*(K[1]+10*alpha/pi),(K[1]+10*alpha/pi)/b-1)
    p=K[1]/(K[0]+K[1]);B=(p/2).sqrt()+((1-p)/2).sqrt()
    n=int((A('.01').log()/B.log()).ceil().unique_fmpz())
    assert B**n<A('.01')<B**(n-1)
    pr('paired clocks P, affinity, n, uniform type error bound',p,B,A(n),B**n)
    # lossless paired exponential likelihood after eliminating common normalization
    a=K[1]/K[0]
    B=-(a.sqrt()*a.log())/(1-a)
    n=int((A('.01').log()/B.log()).ceil().unique_fmpz())
    assert B**n<A('.01')<B**(n-1)
    pr('continuous ratio density affinity, n, error bound',B,A(n),B**n)
