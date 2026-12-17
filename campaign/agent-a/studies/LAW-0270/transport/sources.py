from cascade import *
b=Bath()
print('# channel case time N V L scalarL gg WW YY soft_to_V thermalA_to_V')
for mode in ['bare','shifted']:
    solve(b,mode,mode=mode,audit=True)
solve(b,'blocked',mode='shifted',blocked=True,audit=True)
