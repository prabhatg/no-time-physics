from flint import arb as A,ctx
ctx.prec=128
delta=3*(A(43)/427)**(A(4)/3)
print('thermal extra, total, Planck residual, design sensitivity ratio',
      *(v.str(13) for v in (delta,delta+A('3.044'),(delta+A('.054'))/A('.17'),delta/A('.0307'))))
for M in [10**6,10**9,10**12]:
    f=A('1e-11')*M*M/(174**2)
    print('cutoff GeV, f GeV for 10 meV',M,f.str(14))
ratio=A('5.36')*A('.938272')
print('equal asymmetric mass, asymmetry for 3',ratio.str(12),(ratio/3).str(12))
print('peak coefficient', (24/A(480).sqrt()).str(12))
print('island period ratio',((A('7.751128683406e-8')+A(0,'1e-20'))/(A('2.645623945604e-58')+A(0,'1e-70'))).str(10))
