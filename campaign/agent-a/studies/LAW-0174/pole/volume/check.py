from flint import arb as A,ctx
import z3 as z
ctx.prec=220
p=8*A.pi()
L=A('1.616e-35')
h=A('2.2e-18')/A('2.998e8')
q=A('1.1e-52')*L**2
c=4/A(6).sqrt()
r=(h*L)**2
def show(t,*a):print(t,*[v.str(13) for v in a])
show('q_obs, r=H²G, Omega_obs',q,r,q/(3*r))
for name,x in [('cube',A(1)),('cone',A('.1291009094').union(A('.1291184254')))]:
    Nc=x/r**2
    show(name+' Np, B arithmetic, B/obs',Nc,1/Nc.sqrt(),1/(Nc.sqrt()*q))
    for nm,zeta in [('reduced',p),('ordinary',A(1))]:
        N=Nc/zeta**2
        offset=c*p/zeta**2
        sigma=p/zeta**2/N.sqrt()
        assert sigma.overlaps(p*r/(zeta*x.sqrt()))
        show(nm+' N, raw q, raw/obs',N,offset,offset/q)
        show('log visibility for Poisson relative offset',N*(c.cos()-1))
        for label,f in [('HT ideal',A(1)/2),('unit marks',A(1)),('centered c',c)]:
            w=sigma*f
            show(label+' q_rms, q_rms/obs, Omega_rms',w,w/q,w/(3*r))
        if name=='cube' and nm=='reduced':
            assert sigma.overlaps(1/Nc.sqrt())
            assert N*(c.cos()-1)<-A('1e240')
            show('effective q shift in bare Poisson transform',c.sin()/p)
            show('per-count dimensionless phase tolerance',p*q)
            show('Gaussian unit mark P(.9qobs < q < 1.1qobs)',
                 ((A('1.1')*q/(A(2).sqrt()*sigma)).erf()-(A('.9')*q/(A(2).sqrt()*sigma)).erf())/2)
# If DeltaT = l² sqrt(V), then Delta lambda >= 1/(2 l² sqrt(V)).
b,d,t,u,v,k,m=z.Reals('b d t u v k m')
def check(title,*conds):
    s=z.SolverFor("QF_NRA")
    s.add(*conds)
    r=s.check()
    print(title,r)
    assert r==z.unsat
check('fixed-N cancellation',k*(m-v)-k*(m-u)!=-k*v+k*u)
check('HT lower',t>0,d>=0,2*t*d>=1,4*t*t*d*d<1)
check('unimodular shift',b+d!=b+k+(d-k))
check('count phase increment',t>0,u>t,b>0,d*t==b,v*u==b,v>=d)
print('smearing extension, reduced spacing, Hubble cube')
N=1/(p*r)**2
for name,e in [('route',(c/2).sin()**8),('reference',A('.1'))]:
    a=c*e.sqrt()
    show(name+' e, phase per N, raw q, centered rms q, log visibility',e,a,a/p,a*r,N*(a.cos()-1))
eps=(p*q/c)**2
show('forced e, e N, effective length over Hubble radius',eps,eps*N,(eps*N)**(-A(1)/4))
assert eps*N<2
