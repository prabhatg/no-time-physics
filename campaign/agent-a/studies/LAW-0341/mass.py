from flint import arb,ctx
ctx.prec=300
p=arb.pi();al=p/24;j=1/(2*p*arb(6).sqrt());c=arb(6).sqrt()/(2*p)
C=3*arb.const_euler()/2-1-arb(4).log()-al.log()/2
assert c<arb('.4') and abs(C)<1
assert 12*j<1 and 12*j/2-c<arb('1e-70') and abs(12*j/2-c)<arb('1e-70')
e=arb('1e-8');D=10-e.log()
assert e*D<arb('.01')
# Use radius eta/10, |center+1|<=.4*eta*D.
assert arb('.4')*e*D*(D+4)+400*e*(D+2)<arb('.1')
print('disk excess/radius upper',10*(arb('.4')*e*D*(D+4)+400*e*(D+2)))
assert c*p-arb('.1')>1 and c*p+arb('.1')<arb('1.4')
ell=arb('1.616255e-35')/3
for lab,w in [('e',arb('3.8616e-13')),('p',arb('2.1031e-16'))]+[(s,arb(s)/arb(6).sqrt()) for s in ['1e-19','1e-22','1e-25']]:
    eta=(ell/w)**2
    assert eta<e
    t=w/(299792458*eta)
    print(lab,'eta',eta.str(9),'mean e-fold seconds lower upper',(t/arb('.8')).str(9),(t/arb('.45')).str(9))
