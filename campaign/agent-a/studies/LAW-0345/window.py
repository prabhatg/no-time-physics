from flint import arb as A,ctx
ctx.prec=200
pi=A.pi()
ell=A('1.616255e-35')
pat=A('.12')
gain=42/(pi**2*pat**4)
def fmt(*v):
    return ' '.join(x.str(11) for x in v)
def components(k,L,l,D):
    h=k/L
    t=1+(L/k).log()
    bias=2*pi/A(6).sqrt()*D*h**2/(pi/24)**2*(1/A(144)+5*t/12)
    sd=gain*(10**9*(l/k)**2+200000*(l/k)**4*t.sqrt()/h)
    return bias,sd
def worst(k,l,D):
    u,v=[sum(components(k,L,l,D)) for L in (A('1e-18'),A(1))]
    return u.max(v)
def edge(a,b,low,l,D):
    def good(i):
        z=worst(i*A('1e-31'),l,D)
        assert z<A('.05') or z>A('.05')
        return z<A('.05')
    assert good(a)!=low and good(b)==low
    while b-a>1:
        mid=(a+b)//2
        if good(mid)==low:b=mid
        else:a=mid
    return a,b

print('D N inv low_bracket high_bracket (integers x 1e-31 m) B7 B8')
for D in [A(10)**8,5040/pat**4]:
    for n,i in [(1,'3'),(1,'3.4'),(1,'4.29'),(100,'3.4'),(100,'4.29'),(120,'3.4'),(120,'4.29')]:
        l=ell*A(n).sqrt()/A(i)
        low=edge(1,10**6,True,l,D)
        high=edge(10**6,10**12,False,l,D)
        print(D.str(7),n,i,low,high,fmt(*[worst(A('1e-25')*j,l,D) for j in (7,8)]))
        assert gain*10**9*(l/(A('1e-31')*high[1]))**2>A('1e-12')

print('L ramp linked_massless_max_k linked_mL1_sufficient_k')
for L,q in [(A(1),A('.001')),(A('1e-15'),A(1))]:
    for j in [0,1]:
        a=q**3/16
        I=a*(1+q*(j+1)/(j+2))
        S=a*(j+1)**2*(1/A(2*j+1)+q/(2*j+2))
        J=a*q*(1+q)**2/16
        J2=J*(j+1)**2/(2*j+1)
        U=(S.sqrt()+(2*J2).sqrt())**2
        K0=10**6*S/I**2
        K=2000000*U/(I-J)**2
        assert K>2 and K*K*(I-J)**2>2000000*A(1).exp()*J2
        print(L.str(4),j,fmt(L/K0.sqrt(),L/K.sqrt()))
        assert L/K.sqrt()>A('2e-24')
print('k mass H r pulse_mean RSD_h0 RSD_h26')
for k,alpha in [(A('7e-25'),None),(A('8e-25'),None),
                (A('8.013535955e-25'),A('.1')),(A('7.196350585e-25'),A('.3'))]:
    mass=A(6).sqrt()*A('1.973269804e-16')/k
    q='- -'
    if alpha:
        H=mass/alpha
        r=2*(H/A('2.435e18'))**2/(pi*pi*A('2.10e-9'))
        q=fmt(H,r)
    results=[]
    for h in (A(0),A(26)):
        # Integrate the transformed lab radii with the aberration Jacobian.
        a,b=h.cosh(),h.sinh()
        mean=A('1.5')*(A('1e-15')/k)**2/((a+b)*(a-b))
        assert mean.overlaps(A('1.5')*(A('1e-15')/k)**2)
        results.append(1/mean.sqrt())
    print(fmt(k,mass),q,fmt(mean,*results))
print('Exploratory nominal bump envelope at fixed alpha, kmax then kmin')
for prior,alpha in [('8.013535955e-25','.1'),('7.196350585e-25','.3')]:
    for kval in ['1.5123926e-24','1.40014e-26']:
        k=A(kval)
        mass=A(6).sqrt()*A('1.973269804e-16')/k
        r=2*(mass/A(alpha)/A('2.435e18'))**2/(pi*pi*A('2.10e-9'))
        z=A(prior)/k
        print(alpha,kval,fmt(mass,r,A('5.4')*z*z*z.sqrt()))
