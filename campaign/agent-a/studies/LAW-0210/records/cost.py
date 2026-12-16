from flint import arb as A,ctx
ctx.prec=180
def row(label,*v):print(label,*[x.str(10) for x in v])
L=A('.24');T=A(2).log()/A('.00011638')
def H(p,z,x,y):
    return (p*x).sqrt()+((1-p)*(1-x)).sqrt()*((z-y)/2).cos()
print('100m P x raw ratio corrected ratio corrected ratio with V=.5 and affinity cost ratio')
for m,g in [(199,11638),(150,7639)]:
 for k in [1,5,6,8]:
    x=T*A(g)/10**8*m/(A(m)**2+(100*k)**2).sqrt()
    z=k*L
    p=(-x).exp()
    c=(1-p)**2/(p*x*x)
    assert (c-(2*(x/2).sinh()/x)**2).contains(0)
    if k==1:assert c>A('1.01')
    if k==8:assert c<A('1.01')
    assert c>1
    V=A('.5')
    Ht=H(p,z,(-x*5/4).exp(),z)
    Hl=H(p,z,p,z*5/4)
    corr=c*V**2*z.sin()**2/(1-V**2*z.cos()**2)
    row(str(m)+' '+str(k),x,z*z*c,c,corr,Hl.log()/Ht.log())
    # Equal coordinate test: choose q to match a phase shift of .24.
    delta=A('.24')
    j=H(p,z,p,z+delta)
    q=(p.sqrt().acos()+j.acos()).cos()**2
    assert (j-H(p,z,q,z)).contains(0) and 0<q<p
    row('equal-affinity duration factor',-q.log()/x)
x=A('.345')
row('normalized bound at .345',(2*(x/2).sinh()/x)**2)
assert (2*(x/2).sinh()/x)**2<A('1.01')
