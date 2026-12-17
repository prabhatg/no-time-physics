from endpoint import A,pi,beta,f,M,H2,C as hard,E
G=A('1555848.307');H=H2.sqrt(); V=2*G**2; B=hard(100000,100000,100000,30000)
eps=4*beta*f/M; high=eps.exp();low=(-eps).exp()
q=A('.021')*f*f/(4*M*M)
def show(tag,*x):print(tag,*[A(v).str(10) for v in x])
show('V H f B A4',V,H,f,B,high)
# Potential-gradient remainder. Use 1e3 as generous single component cap.
assert 1000*3 < V*H
assert 100*high*B < G**4
assert H*f/V < A('.001')
# z>=exp(-90): -ln(z)/(1-z) <= 91. z smaller handled by a separate cap.
assert 90/(1-A(-90).exp())<91 and 2*(1-q)**2*G**4>182*B*high
jitter=2*B*(high-1)/f
tiny=4*high*B*90*A(-90).exp()/f
# Include derivative of exponential and the portal, angular and chiral stresses separately.
yforce=4*beta*high*(B+2*E)/M
extra=100*E/f+100*A('.0755')**4/f+100*A('3e-15')
show('jitter tiny trace other cap/HV',jitter,tiny,yforce,extra,3000/(H*V))
assert jitter+tiny+yforce+extra<1000
def passbound(spectrum,d,ratio,uv):
    lo=hi=A(0)
    assert ratio>=4
    for m,n in zip(spectrum,d):
        m=A(m);K=ratio*m
        dof=4*n/(2*pi**2)
        e=(1+4*m*m/K**2).sqrt()
        lo+=dof*e*K**4/3
        hi+=dof*e*(15*m*V/f)**2*(uv/K).log()
    show('Pauli tail total',lo/G**4,hi/G**4,(lo+hi)/G**4)
    return (lo+hi)/G**4
for uv in [10*G,M]:
    print('modes up to',uv.str(7))
    for m in [100000,300000]:
        x=passbound([m,30000,1100],[9,12,2],4,uv)
        if m==100000:assert x<A('.01')
# Extra low band tightening, valid for K/m<4 with a changed amplitude coefficient.
for ratio in [1,2,3,4,5,8]:
    tot=A(0);coef=A('6.5')+A('33.75')/ratio
    for m,n in zip([100000,30000,1100],[9,12,2]):
        m=A(m);K=ratio*m
        dof=4*n/(2*pi**2)
        e=(1+4*m*m/K**2).sqrt()
        tot+=dof*e*(K**4/3+(coef*m*V/f)**2*(M/K).log())
    show('ratio coefficient max fraction',ratio,coef,tot/G**4)
