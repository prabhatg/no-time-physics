from jointscan import estimate,validated,ga,A
from itertools import product
from decimal import Decimal as D
import numpy as np
original=ga.X
for mc in [30000,45000]:
    for m in [37123000]:
        vals=[]
        for signs in product((-1,1),repeat=4):
            ga.X=tuple(float(D(str(x))+d*D(z)) for d,x,z in zip(signs,original,['.05','.05','.10','.04']))
            mu,gap,*_=estimate(mc,.32,m)
            vals.append((gap,mu,ga.X))
        print(mc,'failed of 16',sum(abs(a)>.25 for a,_,_ in vals))
        for gap,mu,ga.X in [min(vals),max(vals)]:
            b=validated(mc,.32,m,mu,gap)
            print(ga.X,'M12 %.9g gap %.9g'%(mu,gap),b.str(10),abs(b)>A('.25'))
        assert b>A('.25')
    ga.X=original
    for m in [1555850,37123000,1511519871]:
        mu,gap,*_=estimate(mc,.32,m)
        print(mc,m,'M12 %.9g gap %.9g'%(mu,gap))
