"""Pre-registration for constructed cases. Only these design labels enter here.
The blind-to-design count reader is specified in protocol.md."""
import csv
from fractions import Fraction as F
from itertools import combinations
nodes='OPMB'
pairs=[''.join(p) for p in combinations(nodes,2)]
def C(d):return (d+1/d)/2
def t(d):return (4*d*d-1)/(4*d*d+1)
def factors(g):
    x,y,h=(F(11,3),F(4),F(33,4)) if g=='large' else (F(17,11),F(15,8),F(24,11))
    return dict(zip(pairs,[x,x,y,x*x,y/x if g=='line' else h,x*y if g=='line' else h]))
def generate(row):
    name,g,reg,dial,osc=row.values()
    d=factors(g)
    public=factors('large') if reg=='substitute' else {p:v**(2 if reg=='square' else 1) for p,v in d.items()}
    k=public['OP']
    R=(C(public['PB'])+C(public['MB']))/2-C(k)*C(public['OB'])
    s=(t(d['PB'])*t(d['MB'])*t(d['OB']))**2
    v=s*{'linear':1,'phase':-1,'tag':F(27,125)}[osc]
    gate='missing' if reg=='omit' else 'asymmetric' if name=='free' else 'negative' if R<0 else 'compatible'
    test='in' if reg=='direct' else 'out'
    def call(x):return x if gate=='compatible' else 'withhold'
    return [name,gate,1 if reg=='omit' else 0,int(reg=='substitute' or name=='large'),
            int(dial=='nominal'),call(test),call(test),call(test),call(test if osc=='linear' else 'out'),
            call(test),int(s==v),1000*(d['OP']**2-1)/(d['OP']**2+1),1/d['PB'],s,1-s,v,s*s,
            R if gate in ('compatible','negative') else 'NA']
if __name__=='__main__':
    with open('cases.csv') as f,open('forecast.csv','w',newline='') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow('case gate missing aliases_large first_reciprocal span_call recoil_call survival_call visibility_call double_call clocks_agree span impulse survival export visibility double residual'.split())
        for row in csv.DictReader(f):w.writerow(generate(row))
