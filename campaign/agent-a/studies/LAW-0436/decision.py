"""Run without arguments for synthetic boundary tests. Only score after QC passes."""
import csv, math, sys
from fractions import Fraction
from rank import cases
rules=dict(zip([r[0] for r in cases],[(11,6),(8,3),(113,5),(52,35),(52,35),(843,456),(9,5),(13017,6642)],strict=True))
def score(law,rows):
    n,k=rules[law]
    if len(rows)!=n: raise ValueError("incomplete or extended series")
    count=0
    for i,row in enumerate(rows,1):
        idx,x,y=row
        if idx!=str(i) or x not in (('0','1','M') if law=='0432' else ('0','1')): raise ValueError("invalid ID or reading")
        if law in ("0430","0432"):
            if y not in ('0','1'): raise ValueError("key required")
            count+=x==y
        else:
            if y!='': raise ValueError("unexpected key")
            count+=int(x)
    _,a,b,_,_=next(r for r in cases if r[0]==law)
    p,q=map(float,map(Fraction,(a,b)))
    return count,'high' if count>=k else 'low',round(count*math.log(q/p)+(n-count)*math.log((1-q)/(1-p)),8)
def project(y,a,b):
    # Paired complex transmission, straight template and crossed template
    D=abs(b-a)
    if not all(math.isfinite(abs(z)) for z in (a,b,y,D)) or D<.02849:
        raise ValueError("bad projection")
    t=((b-a).conjugate()*(y-(a+b)/2)).real/D
    if not math.isfinite(t): raise ValueError("nonfinite score")
    return int(t>0)
def tests():
    from rank import find,cases
    for name,p,q,_,_ in cases:
        assert rules[name]==find(float(Fraction(p)),float(Fraction(q)))
    assert project(.03j,0j,.03j)==1 and project(.015j,0j,.03j)==0
    for law,(n,k) in rules.items():
        for c in (k-1,k):
            rows=[[str(i+1),str(int(i<c)),'1' if law in ('0430','0432') else ''] for i in range(n)]
            r=score(law,rows)
            assert r[:2]==(c,'high' if c==k else 'low')
            print(law,*r)
        for bad in (rows[:-1],rows+rows[:1],rows[1:]+rows[:1],rows[:-1]+[[str(n),'2','']]):
            try: score(law,bad)
            except ValueError: continue
            raise AssertionError("bad series accepted")
if __name__=='__main__':
    if len(sys.argv)==1: tests()
    else:
        _,law,path,flag=sys.argv
        if flag!='--qc-passed':sys.exit("stop for failed or incomplete QC")
        with open(path,newline='',encoding='utf-8') as f:
            r=csv.reader(f,strict=True)
            if next(r)!=['trial','reading','secret']:raise ValueError("bad header")
            print(law,*score(law,list(r)))
