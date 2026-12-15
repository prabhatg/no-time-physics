from flint import arb as A,ctx
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    import model as m
ctx.prec=300
def pr(k,*xs):print(k,*[A(x).str(10) for x in xs])
def solve(fn,l,h):
    a,b=A(l),A(h)
    assert fn(a)<0 and fn(b)>0
    for _ in range(78 if l==10 else 145):
        c=((a+b)/2).mid()
        if fn(c)<0:a=c
        else:assert fn(c)>0;b=c
    return a.union(b)
def kap(z):return z*(z.exp()+1)/(2*(z.exp()-1))
def p(z):return 1/(z.exp()+1)
def h(z):return (1+(-z).exp()).log()+p(z)*z
c=m.c; ln2=A(2).log()
assert 52*ln2<c<53*ln2
zmax=solve(lambda z:kap(z)-A('1.014'),'.01',2)
pr('zmax,zmax_bits',zmax,zmax/ln2)
def test(name,z):
    k=kap(z)
    # P_zeta=k*A_vac; scalar mass and reheating recomputed using A_vac.
    y=solve(lambda y:m.match(y,m.As/k)[-1],10,200)
    H,mass,*rest=m.match(y,m.As/k)
    e=m.eps(y)
    nt=-2*e;r=-8*nt/k
    dr=-8*nt-r
    ds=dr/24
    pr(name+' z,kappa,1/k, fixed eps r, refit m, r, nt',z,k,1/k,16*m.e/k,mass,r,nt)
    pr('three-sigma one-at-a-time precision sigma_r,sigma_nt,sigma_lnPt_per_endpoint',dr/3,ds,ds*A(10).log()/A(2).sqrt())
for N in [53,54,60]:
    z=solve(lambda x:c-N*h(x),0,5)
    pz=p(z)
    var=N*z*z*pz*(1-pz)
    pr('N, gap, E_GeV, capacity/S, vs target, swap bath IFT moment',N,z,z*m.H/(2*m.P),var/c,var/(4*m.e*c),2*(pz**2+(1-pz)**2))
    test(str(N),z)
for label,z in [('bit',ln2),('trit',A(3).log()),('molecule',c),('89 steps',c/89)]:
    test(label,z)
# Ito residual D S'' in dimensionless field phi/M
eta=m.e*(2-m.y)
# S''/S=(8 epsilon -2 eta), D/M^2=1/S
pr('Ito D Spp, leading b, leading running n_t per ln k, pivot T_GH GeV',8*m.e-2*eta,2*m.e*m.S,4*m.e*(eta-2*m.e),m.H/(2*m.P))
