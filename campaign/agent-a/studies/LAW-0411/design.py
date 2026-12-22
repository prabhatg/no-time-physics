from statistics import NormalDist
N=NormalDist()
z=N.inv_cdf(.95)+N.inv_cdf(.9)
print('one-sided target',round(z,7))
for name,d,s in [('delta degrees',30,10),('octant sin2',.04,.015),('0nu rate meV2',100,50),
                 ('sum meV',20,10),('fixed energy X-ray line mixing times fraction',1e-11,5e-12),
                 ('extra relativistic species',1,.17)]:
    print(name,'shift',d,'need SD',f'{d/z:.6g}','example SD',s,'power',f'{N.cdf(d/s-N.inv_cdf(.95)):.6f}')
for T in [1,.5]:
    print('one species T/Tnu',T,'Delta',T**4,'Planck illustrative pull',round((3.046+T**4-2.99)/.17,4))
