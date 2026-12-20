from flint import arb as R,ctx
ctx.prec=180
def fmt(x):return x.str(9)
def volume(t):
    x=R(t)
    return x-3*(1-(-x).exp())+R(3)/2*(1-(-2*x).exp())-(1-(-3*x).exp())/3
def future(t):
    x=R(t)
    return ((3*x).exp()-1)/3-3*((2*x).exp()-1)/2+3*(x.exp()-1)-x
def W(y):
    return (-y).exp()*(1-9*y+8*y*y-4*y**3/3)
for key,H,rhos in [('0.1','6.03e9',['1.95616e-22','-2.50261e-20']),('0.3','2.24e9',['1.14430e-23','-3.07698e-21'])]:
    mu=R(key)
    q=R(6).sqrt()/mu
    k=q*R('1.973269804e-16')/R(H)
    alpha=4*R.pi()/(3*q**4)
    A=alpha*volume(30)
    factor=4/(3*R(6).sqrt()*q*q)
    print('mu q k alpha past trace_unit',*map(fmt,(mu,q,k,alpha,A,factor)))
    print('F sMax B lowerD upperD traceLow traceHigh fit1 fit2')
    for f in [0,3,5,10,30]:
        B=future(f)*alpha
        s=(30+f)*alpha
        assert s<R('0.057')
        lo=1-A-B
        hi=1-A*W(30*alpha)-B*(W(f*alpha)-10*A)
        assert W(f*alpha)-10*A>R('.45')
        if f>=5: assert hi<0
        if f==0: assert lo>0
        matches=[]
        for rho in map(R,rhos):
            matches.append(not (hi*factor<rho-abs(rho)/100 or lo*factor>rho+abs(rho)/100))
        assert not any(matches)
        print(f,*map(fmt,(s,B,lo,hi,factor*lo,factor*hi)),*matches)
    scale=R('1.616255e-35')/3
    print('eps gamma counts signalSDlo signalSDhi traceSDlo traceSDhi 1percent_source_resolved')
    for eps in [R(1), (scale/k)**4]:
        gamma=1/eps.sqrt()
        dlo=(W(30*alpha)-10*A)*(eps*A).sqrt()
        dhi=((16+25*A)**2+625*eps*A).sqrt()*(eps*A).sqrt()
        print(*map(fmt,(eps,gamma,A/eps,dlo,dhi,dlo*factor,dhi*factor)),
              *[('yes' if dhi*factor<abs(rho)/100 else 'no' if dlo*factor>abs(rho)/100 else 'undecided') for rho in map(R,rhos)])
    print('conePast linked',fmt(gamma*mu**2/12*(1-(-R(30)).exp())**2))
for size in ['7.5e-25','1e-4']:
    L=R(size)
    x=R('52e-6')/L
    force=(1+x)*(-x).exp()
    print('unit Yukawa range, force deviation, meets 1 percent',size,fmt(force),force<R('0.01'))
    print('2pi f L/c at 1 kHz',fmt(2*R.pi()*1000*L/299792458))
# Proper-time check of sharp species targets.
for lam in [1/(8*R.pi()),R(1),1/(72*R.pi())]:
    c=96*R.pi()**2*lam
    allowed=[i for i in range(1200) if abs(R(i)/c-1)<R('.01')]
    print('C and passing integers',fmt(c),allowed)
