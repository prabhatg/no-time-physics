from measure import line,integral,A,ctx,T
from model import L
for tag,left in [(199,'4.14523'),(150,'4.20874')]:
    ctx.prec=192
    M=line(tag)
    ctx.prec=138
    norm=integral(tag,'.02').real
    for i in [0,1]:
        p=A(left)+A(i)/10**5
        a=integral(tag,'.02',p,T)/norm
        v=integral(tag,'.02',p,T,derivative=True)/norm
        r=abs(a)**2
        dr=2*(a.real*v.real+a.imag*v.imag)
        df=dr*dr/(r*(1-r))-(1-r)*(p*L)**2
        assert df>0 if not i else df<0
        print(tag,float(p),int((df*10**12).floor().unique_fmpz()))
