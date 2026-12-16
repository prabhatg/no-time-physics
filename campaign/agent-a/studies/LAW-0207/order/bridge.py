from model import *
from flint import acb
params={199:('7.50471961327e-8','.000116257124395'),
        150:('-4.87346590656e-9','.000076385678776')}
for row in open('model.log').readlines()[1:9]:
    t,q,_,n,_,k,*_=row.split()
    t=int(t);m=A(t)/100
    p=m if q=='m' else A(q)
    dm,G=[A(x,'1e-15') for x in params[t]]
    s=acb(m+dm,-G/2)**2
    F=-2*(s+p*p).sqrt().imag
    d=F/G/dil(m,p)
    assert abs(d-1)<A('1e-6')
    # Allow room for the nominal mass shift
    a=A(475)/10000
    assert d*(1+a)/(1-a)<A('1.10') and d*(1-a)/(1+a)>A('.90')
    prob=sum(w**int(n) for y in [F*T,G*T] for w in bounds((-y).exp(),(-y*(1+a)).exp(),(-y*(1-a)).exp()))
    z=p*L;decay=1-(-F*T).exp()
    loc=sum((1-decay+decay*w)**int(k) for w in bounds(vis(z),vis(z*11/10),vis(z*9/10)))
    print(t,q,'error T L upper ticks',int((prob*10**9).upper().ceil().unique_fmpz()),int((loc*10**9).upper().ceil().unique_fmpz()),prob<A('.1'),loc<A('.1'))
