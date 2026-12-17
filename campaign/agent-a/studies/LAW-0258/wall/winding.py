from flint import arb as A,ctx
for bits in [128,192]:
    ctx.prec=bits
    def show(name,*r): print(bits,name,*[a.str(11) for a in r])
    M=A('2.435e18');mp=A('.938272');d=A('.005');chi=A('.0755')**4
    f=(M*mp).sqrt();m=(2*chi).sqrt()/f;S=A('6.0100448094e12');l=d.cos().sqrt()
    B=3*f/(M*A(6).sqrt());j=B*S/(2*f*f*m)
    def derivative(a):
        return l*((a-d)/2).sin()-(a/2).sin()-j*(-B*a.sin()).exp()*a.cos()
    lo,hi=A('2.6'),A('3.4')
    # Differentiate a cancellation-free identity for the difference of sines.
    u=lo.union(hi)
    slope=((l*(d/2).cos()-1)*(u/2).cos()+l*(d/2).sin()*(u/2).sin())/2+j*(-B*u.sin()).exp()*(u.sin()+B*u.cos()**2)
    assert slope>0
    for _ in range(90):
        a=((lo+hi)/2).mid()
        val=derivative(a)
        if val>0:hi=a
        else:
            assert val<0
            lo=a
    a=lo.union(hi)
    assert derivative(lo)<0 and derivative(hi)>0
    E=4*f*f*m*(l*(1-((a-d)/2).cos())+1+(a/2).cos())+S*((-B*a.sin()).exp()-1)
    P=2*chi*(1-d.cos());h=P/(A('1.6')*(S+E))
    T=(M*h/(A.pi()**2*A('10.75')/90).sqrt()).sqrt()
    Y=3*T/4*P/(3*M*M*h*h)/A('.4374643e-9')
    R=E/(S+E)*Y
    show('slope a E E/S T targets conversion',slope,a,E,E/S,T,R,1/R)
