from flint import arb as A, ctx
ctx.prec=170
pi=A.pi();G=A('1555848.307');M=A('2.435e18');a=A('.002030978105')
H=G**2/(A(3).sqrt()*M); S=3*H**2*a; f=(M*A('.938272')).sqrt()
L=A('.0000104791')
def show(name,*vs):
    print(name,*[A(x).str(9) for x in vs])
def exp(x):return A(x).exp()
def omega(x,F,d):
    return (A(8)/11*3*x*d).sqrt()*a/F
def kernel(l,t):
    h=(l*l+A('2.25')).sqrt()
    return (exp((h-A('1.5'))*t)-exp(-(h+A('1.5'))*t))/(2*h)
def check(r,T,delta='0.1',mass=1,k=0,vol=1):
    F=A(r)*L
    eta=(H/F)**2/vol
    low=omega(T,F,A(mass))
    if low<k:return
    l=(low**2-k**2).sqrt()
    high=omega(2*T,F,A(mass)); ratio=high*H/(4*pi*F)
    B=eta*kernel(l,T)
    lift=(1-A(delta))*l*l/2
    D=(1-A(delta))*eta*exp(-3*T)*l*A('.995')/2
    h=(lift+A('2.25')).sqrt()
    Q=D/lift*(exp((h-A('1.5'))*T/2)/2-1)
    # Positive endpoint probability bound for two width-.2 projectors of the tangent system
    overlap=(A('.04')/(2*pi*B)).sqrt()
    show('r T k volume omegaMinRatio EFTmax comm rmsmin overlap Qbound',r,T,k,vol,l,ratio,B,(B/2).sqrt(),overlap,Q)
    return ratio,B,Q
if __name__=='__main__':
    show('H S f L temperature',H,S,f,L,H/(2*pi))
    show('one 45 estimate, equal pair 45, U natural, U fitted',H**2*f/(L*45000),H**2*f/(L*90000),H**2*f/(L*600000),H**2*L**2/(S*A(8)/11))
    for r in ['.1',1,2,3,5,10,15,25,50,100]:
        for t in [A('.25'),A(1)]:
            u,v,w=check(r,t)
            if r==1 and t<1:assert u<1 and v>1e9 and w>A('.005')
            if r==3 and t==1:assert u<A('.2') and w>1
    for s in ['0.1','0.5']:
        print('locality deviation',s)
        for v in [1,1000]:
            check(3,A(1),s,vol=v)
    print('nonzero comoving modes tangent only')
    for p in [2*pi,20,80]:
        check(3,A(1),k=p)
    print('natural normalization, trajectory artificially held')
    for r in [1,3]:
        for t in [A('.25'),A(1)]:check(r,t,mass='.00031292872')
    for r in [1,3,10]:
        F=L*r
        stop=A('.000254')
        show('F/L fitted |X| at H and fraction of stopping distance',r,H**2*F**2/(S*A(8)/11),H**2*F**2/(S*A(8)/11)/stop)
    for l in [A('.00000525'),A('.00001722')]:
        for r in [1,3]:
            show('L F/L natural fitted freeze U pair',l,r,H**2*r*r*f/(600000*l),H**2*(r*l)**2/(S*A(8)/11))
    # Radial comparison for all angles. Arbitrary radial minimum and momenta.
    for v in [A(5)/7-A('1e-8'),A('.95060')]:
        p=A('2.5')/v+A(1)/3
        t=A('1.0')
        while v*((exp(3*t)-1)/3-t)<A('2.5'):t+=A('.01')
        show('min gradient forward backward total mode preparation',v,p,t,p+t,A(350).log())
        assert p+t<A(350).log()
