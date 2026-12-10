"""Post-score check of ESR 2014, using decimal MHz and first-order propagation."""
from decimal import Decimal as D, getcontext
getcontext().prec=45
x=[D(a) for a in ('384225534.98','777210326.98','546455143.0','546474960.7')]
s=[D(a) for a in ('1.6','1.25','0.43','0.43')]
R=x[0]*x[1]/(x[2]*x[3])
rel=[a/b for a,b in zip(s,x)]
for sign in (-1,0,1):
    # Sensitivity only. Correlate the two rest inputs, leave all others independent.
    u=(sum(z*z for z in rel)+2*sign*rel[2]*rel[3]).sqrt()
    print('Rest correlation',sign,'product ppb',round((R-1)*10**9,8),'+/-',round(R*u*10**9,8),
          'root ppb',round((R.sqrt()-1)*10**9,8),'+/-',round(R.sqrt()*u*10**9/2,8))
print('Registered z',round(D('3.0')/D('4.6'),8))
