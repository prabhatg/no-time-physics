import sympy as S
from flint import arb as A,ctx
ctx.prec=180
R=S.Rational
G=R(4,27)
z,u=S.symbols('z u')
for name,M,mu in [('A',R(931,432),R(1,12)),('B',R(169,81),R(1,9))]:
    print(name)
    # bare M_b² minus temporal shift squared
    bounds=[1-3*G/4-R(1,9)-3*G/4,M-G/2-mu**2,2-G/4-G/4-R(1,9)]
    print('bare minus temporal square row bounds',bounds)
    assert min(bounds)>0
    vp,vm=[1-G/(M-(1+q*(R(1,3)-mu))**2) for q in [1,-1]]
    print('slopes',vp,vm,'tagged',(vp+vm)/2,'shared',2*vp*vm/(vp+vm),'sum kinetic masses',1/vp+1/vm)
    print('acceleration',R(10,9)*vp,R(10,9)*vm)
    for n in (1,2,3):
        # Exact 3x3 compression for n equal components k_i=sqrt(z).
        # Remainder modes are heavier near rest.
        e=R(4,3)
        coefficients=[]
        for order in (1,2,3):
            E=e+u*z**order
            x=1+n*z-(E-R(1,3))**2
            b=M+n*z-(E-mu)**2
            eq=S.expand(x*b*(x+1)-G*z*(n*(x+1)+x)).coeff(z,order)
            value=S.solve(eq,u)[0]
            e+=value*z**order
            coefficients.append(S.expand(e**2).coeff(z,order))
        print('components',n,'E² terms',coefficients,'lattice sixth',n*R(1,360))
        assert coefficients[1]+n*R(1,12)==(-R(3,256)*n*n if name=='A' else 0)
        if name=='B':assert coefficients[2]==R(73,768)*n*n-R(1,48)*n
    # spatial uniform swap asymptotic. k_i proportional to u, keep linear and cubic.
    delta=R(1,3)-mu
    gap=M-(1+delta)**2
    a=1+vp*z/2
    l=a+delta
    b1=1-(1+delta)*vp
    def J(s,t):
        L=1+vp*z*s/2
        B=L+delta
        inv=1/gap-(b1*s-G*t)*z/gap**2
        invNorm=1-z*s*(vp/2+(1+delta)*G/gap**2)
        return 1-(G*(L+B)*inv/2+G**2*t*z*(B+L)/(2*gap**2))*invNorm
    print('J/k at zero',J(1,1).subs(z,0),'swap/u³ limit',S.expand(J(5,1)+J(1,1)-2*J(5,4)).coeff(z,1))
dphi=512*A.pi()/3465/600
print('minimal and medium redshift',dphi.str(14),(10*dphi/9).str(14))
print('pressure term parameter for minimal redshift',-G/4)
print('pointwise photon tree mean path bound m=0.511MeV e=0.30 (m)',(A('1.97327e-13')/(A('0.511')*A('0.09')*A('6e-15'))).str(10))
