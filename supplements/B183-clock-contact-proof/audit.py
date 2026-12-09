"""Certify matching G547 triples by rational sign changes and Vieta identities."""
import argparse
import csv
from fractions import Fraction as F
import json
from pathlib import Path

def product3(xs): return xs[0]*xs[1]*xs[2]

def exact_triplet(initial, delta):
    a,b=F(6,25),F(18,25)
    S=sum(initial)
    P=sum(initial[i]*initial[j] for i in range(3) for j in range(i+1,3))
    V=product3(initial)
    ratio=lambda k,s,p,v:(s-k*k*v)/(1-k*k*p)
    ra,rb=[ratio(k,S,P,V) for k in (a,b)]
    p=P+delta
    sa=ra*(1-a*a*p)
    sb=rb*(1-b*b*p)
    v=(sa-sb)/(b*b-a*a)
    s=sa+a*a*v
    assert [ratio(k,s,p,v) for k in (a,b)]==[ra,rb]
    assert all(1-k*k*p>0 for k in [a,b])
    poly=lambda x:x**3-s*x*x+p*x-v
    intervals=[(F(-3,5),F(-2,5)),(F(1,5),F(2,5)),(F(4,5),F(1))]
    assert all(poly(l)*poly(h)<0 for l,h in intervals)
    # All roots are real, one per disjoint bracket; all elementary symmetric
    # coefficients are thus realized simultaneously by a real material triple.
    mark=3+3*F(1,2)/8+F(42,100)*(s*s-2*p)
    return ra,rb,s,p,v,mark

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('g547',type=Path,help='G547 experiment directory')
    p=parser.parse_args().g547
    cases=json.loads((p/'cases.json').read_text())
    data={r['case']:r for r in csv.DictReader((p/'scores.csv').open())}
    reference=next(c for c in cases if c['label']=='reference')['matched_reference']
    ref=tuple(F(str(x)) for x in reference)
    rows=[]
    for name,shift in [('wide-a',F(1,20)),('wide-b',-F(1,20))]:
        ra,rb,s,pr,v,mark=exact_triplet(ref,shift)
        assert abs(float(mark)-float(data[name]['observed']))<2e-12
        rows.append(dict(case=name,ratio_A=str(ra),ratio_B=str(rb),e1=str(s),e2=str(pr),e3=str(v),span=str(mark),decimal_span=float(mark)))
    assert rows[0]['ratio_A']==rows[1]['ratio_A'] and rows[0]['ratio_B']==rows[1]['ratio_B']
    bound=(F(rows[1]['span'])-F(rows[0]['span']))/2
    print(json.dumps(dict(root_intervals=[['-3/5','-2/5'],['1/5','2/5'],['4/5','1']],witness=rows,exact_minimax_error=str(bound),decimal_minimax_error=float(bound)),indent=2))
if __name__=='__main__':main()
