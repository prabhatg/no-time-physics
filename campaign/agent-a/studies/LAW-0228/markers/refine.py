from flint import arb as A,ctx
ctx.prec=160
print('gaps log10lambda linear quadratic motion T_bound T_pass')
for n in [1,9,65,257]:
    for k in [6,9,12,15]:
        eps=(3*A(40*(2*n+3)).log()/10**k).sqrt()
        r=eps/(1-eps)
        dt=A('16.25')*r
        sq=(9+dt)*dt+A('20.25')*r
        if sq>=A('.49'):
            print(n,k,'open')
            continue
        dx=sq/(A('.7')+(A('.49')-sq).sqrt())
        beta=3/A(13).sqrt()
        if 2*n*(dt+dx)>=1-beta:
            print(n,k,'open')
            continue
        b=(beta+2*n*dx)/(1-2*n*dt)
        gam=1/(1-b*b).sqrt()
        linear=5*dt+3*dx
        quadratic=2*n*n*(dx+b*dt)**2*gam**3/(1-2*n*dt)
        motion=A(9)/(8*n)
        T=linear+quadratic+motion
        print(n,k,*('%.9f'%float(val.mid()) for val in (linear,quadratic,motion,T)),T<A('.01'))
