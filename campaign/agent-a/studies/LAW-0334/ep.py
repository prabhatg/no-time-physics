from flint import arb as A,ctx
ctx.prec=160
def q(z,a):
    u=A(a);r=u.root(3)
    f=A(z)/u; b=1-2*f; c=f*(z-1)/r
    return (A('.093')-A('.036')/r-A('.020')*b*b-A('.00014')*c,
            A('.0017')*b,A('.00055')*f,A('.0001')*(-A('1.4')+A('8.2')*f+A('7.7')*c))
def charge(z,a,g):
    h,i,j,e=q(z,a)
    return g+(1-g)*(h+i+j)+4*e
def show(name,*args):
    print(name,*[x.str(14) if isinstance(x,A) else x for x in args])
d=A('.001'); roll=A('1e-12')
sg=A('2.3e-5');se=(A('2.3')**2+A('1.5')**2).sqrt()*A('1e-15');sa=A('1.1e-18')
def score(name,k,p,e,alpha):
    z=[(p-A('2.1e-5'))/sg,(e+A('1.5e-15'))/se,(alpha-A('1e-18'))/sa]
    show(name,p,e,alpha,'z',*z,'penalized',sum(i*i for i in z)+2*k)
p=lambda y:-2*y/(1+y)
score('volume or exact frame',0,A(0),A(0),A(0))
score('universal',1,p(d*d),A(0),A(0))
for g in [8,6,10]:
    G=A(g)
    a,b,h,s=[charge(*pair,G) for pair in [(22,48),(78,195),(26,56),(14,28)]]
    show('dg/d, Ti Pt Fe Si charge/d',g,a,b,h,s)
    for earth in (h,s):
        K=(a-b)*earth;mean=(a+b)*earth/2
        eta=d*d*K/(1+d*d*mean)
        show('eta',eta)
        if g==8 and earth is h:
            score('nonuniversal',2,p((G*d)**2),eta,4*d*roll)
            score('nonuniversal no roll',1,p((G*d)**2),eta,A(0))
            assert abs(eta) > A('1e-10') and p((G*d)**2)<A('-1e-4')
        # independently reported 1.96-sigma outer envelope; conservative by sign
        e=A('1.5e-15')+A('1.96')*se
        D=(e/(abs(K)-mean*e)).sqrt()
        show('eta conditional max |d|, Fe-like force fraction envelope',D,D**2*h*h)
    show('gamma minus one, approximate +/-10 percent charge products',p((G*d)**2),p(A('.9')*(G*d)**2),p(A('1.1')*(G*d)**2))
    show('alpha drift Yb ratio drift mp/me drift leading, 5 percent light sensitivity',4*d*roll,-A('6.95')*4*d*roll,(G-1)*d*roll,A('.95')*(G-1)*d*roll)
show('clock 95 absolute outer d at given roll',(A('1e-18')+A('1.96')*sa)/(4*roll))
show('kinetic density fraction at H=7e-11/yr',(roll/A('7e-11'))**2/3)
