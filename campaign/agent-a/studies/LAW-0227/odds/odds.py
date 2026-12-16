from flint import arb as A,ctx
ctx.prec=192
def show(*args):print(*(x.str(9) if isinstance(x,A) else x for x in args))
y=A('.7210138631')
C=y/A('.685')
s=A('.01'); d=A('.10'); u=A('.05')
N=A('.1230803430709','4e-14')/A('1.1776e-61')**4
eps=1/N.sqrt()
assert A(2)/A('.315').sqrt()<4
grow=3*(1-(-u).exp())/4
reserve=(C-y-A('.02'))*(-3*u).exp()-2*d-eps
assert grow>s and reserve>0 and y-A('.02')-d>0
show('minimum volume growth at .05 Hubble units, dust floor',grow,reserve)
J=A(10)**20; dt=s/J; eta=A('1e-8'); l=eta/2
assert (y+A('.02'))*dt<l
cdf=(4*10**6+100)/(N*dt).sqrt()+20*(-A(49)**2/3).exp()
err=J*(cdf+4*(-l*l/(2*(dt+eps*l))).exp())
assert err<A('1e-80')
show('grid comparison cost below',A('1e-80'))
def survive(a,mu):
    def term(n):
        v=(2*n+1)*A.pi()/(2*a)
        assert v>abs(mu)
        return 2*v*(mu*a).cosh()/(a*(v*v+mu*mu))*(-(v*v+mu*mu)*s/2).exp()
    r=sum((-1)**k*term(k) for k in range(6))
    return r+A(0,term(6).upper())
def odds(init):
    lo=1-survive((1+s)*d+eta,init)-err
    hi=1-survive(d-eta,init)+err
    show('y, exit lower, exit upper',init,lo,hi)
    assert 0<lo<hi<1 and hi-lo<A('.02')
    return A((hi+lo)/2,((hi-lo)/2).upper())
def evaluate(name,p):
    for b in [A(1),A('.5')]:
        t=(95+b)/(100+2*b)
        for k in [1,5,20]:
            f=(k+b)/(100+2*b)
            q=f+(t-f)*p
            yes=q/f
            no=(1-q)/(1-f)
            assert yes>1 and A('.1')<no<1
            show("conditional bounds yes and no",yes.lower(),yes.upper(),no.lower(),no.upper())
            if k==1:assert yes>10
            if k==20:assert yes<10
            show(name,'beta, false flags, sensitivity, false positive rate, alarm BF, silence BF',b,k,t,f,yes,no)
evaluate('fixed',odds(y))
evaluate('two-point',(odds(y-A('.02'))+odds(y+A('.02')))/2)
