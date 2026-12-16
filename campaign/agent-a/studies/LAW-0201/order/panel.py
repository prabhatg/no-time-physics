from flint import arb as A,ctx
ctx.prec=200
raw={}
for row in open('fourier.log'):
    m,d,p,q=map(int,row.split())
    raw[m,d]=p,q
for m in [100,150,199]:
    l=max(raw[m,d][0] for d in range(1,61))
    assert (l+1)*100**2<97**2*10**24
    print('fixed species max overlap squared lower ticks',m,l)
p=A(9)/40960000
order=A(443)/1000000
def fail(n,k):
    # P(X<k) ≤ (1−p+p z)^n z^(1-k), z=k/(np) in (0,1)
    z=k/(n*p)
    assert 0<z<1
    return (1-p+p*z)**n*z**(1-k)
nk=955000000000;nl=44700000000
assert nk+nl+300000000==10**12
f1=fail(nk,200000)
f2=fail(nl,1500)
r1=2*(A(999977)/10**6)**200000+178*(A(9999)/10**4)**200000
r2=60*(A(97)/100)**1500
total=order+f1+r1+37249*(f2+r2)
assert total<A('.05')
print('error upper 1e-16',*[int((x*10**16).upper().ceil().unique_fmpz()) for x in [order,f1,r1,37249*f2,37249*r2,total]])
print('cost',3840*(nl+300000000)+nk, 'hits for one panel',200000+37249*1500)
