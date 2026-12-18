"""Physical-sheet continuum estimates, in units of ell, with interval arithmetic."""
from spectrum import A,C,P,tail,pi,a,c,U,detail,ctx
ctx.prec=196
lo=A('1.5102146442219');hi=A('1.5102146442221')
def H(t):
    h=A(0)
    for _,v in reversed(P[1]):h=-t*h+v
    return h
assert H(lo)<-tail and H(hi)>tail
b=lo.union(hi)
# signed.py separately checks exterior and derivative constants
x=A('5.567')
fac=1+c*U/(1-U*x/16)
assert U*x/16<A('.121') and fac<A('1.16')
moment=lambda n:(3+4*(A(n+1)/4))*(A(n+1)/4).gamma()/(4*a**(A(n+1)/4))
slope=(moment(2)+moment(3))/(2*A(6).sqrt())
lower=A('.131')*(1-2/ A(1).exp())*((-A('.5')).exp()-(-A(2)).exp())/(2*A(3).sqrt())
upper=slope*fac*pi.sqrt()/(2*(2*b).sqrt())
print('b log slope lower upper')
detail(b,fac,slope,lower,upper)
assert lower>A('.004') and upper<6 and slope*fac<6
for L in [2,3,4,8,16]:
    s=A(L)**2
    h=(-s*b).exp()/(s*s*s.sqrt())
    print('Gaussian L',L,'lower upper',*(z.str(10) for z in (h/250,6*h)))
# compact temporal p-fold convolution of normalized [-L,L] boxes,
# compact spatial uniform ball of radius L. Separate pole lower bound.
for p in (3,4,6):
    # k<=1/(2L): sinc(kL)>=23/24, spatial transform >=7/8.
    floor=(A(23)/24)**(2*p)*(A(7)/8)**2/8
    C0=fac*x/pi*b**(A(5)/4-p)/(2*(p-1)*floor*(p-A(5)/4))
    for L in [2,4,8,16]:
        print('box spline p L bound',p,L,(C0*A(L)**(2-2*p)).str(10))
# separation normalized as R=lab/ell. Homodyne and global binary error.
for s in [1,2,4,8,16,32,64,256]:
    k=A(s)**4;z=k.sqrt()
    E=(k+2+2*z)/((k+1+z)*(z+2))
    assert E>=1/(9*z) and E<=5/z
    for name,A0 in [('one',A(1)),('log',A(s+1).log()),('compensated',A(s+1).log()/E)]:
        cost=E*A0
        q=(-4*cost).exp()
        l=q/(2*(1+(1-q).sqrt()))
        h=((2*cost).sqrt()).erfc()/2
        assert l<h
        print('visibility s schedule eta lower upper',s,name,*(v.str(10) for v in (E,l,h)))
