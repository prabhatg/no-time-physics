"""Use unrounded, calibrated net pW/kg. No optional blocks."""
import sys,csv
from fractions import Fraction as F
from math import isfinite
from scipy.stats import norm
def decide(rows):
    if len(rows)!=16:raise ValueError('exactly 16 blocks')
    total=F(0)
    for j,(block,value,qc) in enumerate(rows,1):
        if block!=str(j) or qc!='pass' or not isfinite(float(value)):
            raise ValueError('invalid block')
        total+=F(value)
    return float(total/16),'high' if total>720 else 'low',float((130*total-16*6175)/3200)
def selftest():
    data=[[str(j),'45','pass'] for j in range(1,17)]
    for p in ('15','45','45.00000001','80'):
        for row in data:row[1]=p
        out=decide(data)
        assert out[1]==('high' if F(p)>45 else 'low')
        print(*out)
    for bad in (data[1:],data+data[:1],data[::-1],data[:-1]+[['16','NaN','pass']],data[:-1]+[['16','80','bad']]):
        try:decide(bad)
        except ValueError:continue
        raise RuntimeError('bad data accepted')
    a=norm.sf(3);m=norm.sf(3.5)
    print('size %.12g miss %.12g power %.12g'%(a,m,1-m))
    assert max(a,m)<.01
    for rho in (0,.04,.10,.20):
        se=10*(1+15*rho)**.5
        print('corr %.2f size %.9g power %.9g'%(rho,norm.sf(30/se),norm.cdf(35/se)))
    print('max_rho %.10g'%(((3/norm.isf(.01))**2-1)/15))
    print('Fisher_per_mean_parameter',16/40**2)
if __name__=='__main__':
    if len(sys.argv)==1:selftest()
    else:
        _,path,flag=sys.argv
        if flag!='--calibration-locked':sys.exit('invalid calibration flag')
        with open(path,newline='',encoding='utf-8') as file:
            r=csv.reader(file,strict=True)
            if next(r)!=['block','net_pWkg','qc']:raise ValueError('bad header')
            print(*decide(list(r)))
