from tower import *
# asymptotics from 2 (1-4w)^1/2 and 16w/(1-4w)^1/2.
print('Lambda,QZ_limit,Q2Z_correction')
for L in (4,8,16,64,128):
    h=1/A(L)**2
    lead=sum(2*a*(A(str(y))*h).expint(2)/h for a,y in zip(s,x))
    corr=sum((16*b-4*a)*(A(str(y))*h).expint(3)/h**2 for a,b,y in zip(s,f,x))
    assert lead>0 and corr>0
    print(L,tick(lead),tick(corr),sep=',')
