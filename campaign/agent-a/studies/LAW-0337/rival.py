"""Two-projector extrapolation, with exact arithmetic on rounded parent inputs."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from pathlib import Path
from collections import defaultdict
from hashlib import sha256

def fmt(*xs):
    return ' '.join(f'{float(x):.11g}' for x in xs)
def predictions(A,B):
    m=(B-A)/3
    n=(2*B+A)/3
    r=(4*B-A)/3
    det=m*r-n*n
    assert m+2*n+r==3*B and det==-A*B
    H,L=1/A,1/B
    G,J,P=(4*H-L)/3,(2*H+L)/3,(H-L)/3
    assert (m*G-n*J,n*G-r*J,-m*J+n*P,-n*J+r*P)==(-1,0,0,-1)
    assert G+J==2*H and H-P==J and 4*H-3*G==L
    return m,n,r,det,G,H,J/G,J,P,L

def violation(group,which,differ,eps):
    # Test the sign of all divided differences in an uncertainty box.
    # "which" 0 = H, 1 = L. Return largest violation after l1 normalization.
    bad=F(0); where=()
    for count in range(differ+1,9):
        for q in combinations(range(1,9),count):
            v=[F((-1)**(count+which),prod(i*i-j*j for j in q if j!=i)) for i in q]
            # Maximum of the signed functional over the measurement box.
            z=sum(w/(group[i][which]-(eps if w>0 else -eps)) for w,i in zip(v,q))
            gap=-z/sum(map(abs,v))
            if gap>bad:bad=gap;where=q
    return bad,''.join(map(str,where)) or 'none'

def run():
    data=Path('rival-input.dat')
    print('rival-input.dat SHA256',sha256(data.read_bytes()).hexdigest())
    datasets=defaultdict(dict)
    for row in data.read_text().splitlines():
        rho,n,flag,q,A,B=map(F,row.split())
        assert min(A,B)>F(1,10000)
        datasets[tuple(map(int,(rho,n,flag)))][int(q)]=A,B
    assert len(datasets)==6
    results=[]
    for key,group in datasets.items():
        assert sorted(group)==list(range(1,9))
        print('density rule extra',*key)
        vals=[]
        for q,(A,B) in group.items():
            y=predictions(A,B);vals.append(y)
            results.append(fmt(*key,q,A,B,*y))
        print('q8 Maa Mac Mcc det G H gamma J P L',fmt(*vals[-1]))
        errors=[max(abs(x[i]-target) for x in vals) for i,target in enumerate([0,1,1,-1,1,1,1,1,0,1])]
        print('max entry, G H gamma J P errors',fmt(max(errors[:3]),*errors[4:9]))
        print('monotonic gap L(64)-L(1)',fmt(vals[-1][-1]-vals[0][-1]))
        print('worst signs after arbitrary polynomial contacts through degree d. Positive gap excludes.')
        for d in (0,2):
            for eps in (F(0),F(1,10000)):
                pairs=[violation(group,i,d+1,eps) for i in (0,1)]
                print('d',d,'eps',fmt(eps),*[f'{label}={fmt(gap)}@{q}' for label,(gap,q) in zip(['H','L'],pairs)])
        # Adding a term proportional to (a-c)^2 preserves all parent calibrations.
        for q,(A,B) in group.items():
            shift=F(q*q,256)
            modified=predictions(A-3*shift,B)
            m,n,r=predictions(A,B)[:3]
            assert modified[:3]==(m+shift,n-shift,r+shift)
        print('blind shift at q8 new Maa Mac Mcc det G H gamma',fmt(*modified[:7]))
    Path('rival.dat').write_text('\n'.join(results)+'\n')
    print('one-sided boundary comparator, original 65536 only')
    # Normalized outward sums from parent edge.log. Conditional extension only.
    for q,sa,sb in [(1,'.0047458064','-.0284380031'),(2,'.0047448495','-.0283219495'),
                    (4,'.00474102521','-.0278606505'),(8,'.00472578123','-.0260613781')]:
        A,B=datasets[(65536,4,0)][q]
        print(q,'Maa Mac Mcc det G H gamma J P L',fmt(*predictions(A+F(sa),B+F(sb))))
if __name__=='__main__':run()

# Post-score constructive test using four contact coefficients and one scalar.
if __name__=='__main__':
    rows=Path('rival-input.dat').read_text().splitlines()
    residuals=[]
    for row in rows:
        rho,n,flag,q,A,B=map(F,row.split())
        if (rho,n,flag)!=(262144,192,1):continue
        u=q*q/64
        H=1+F('.00007')*u+F('.00239')*u*u
        L=1+F('.1041')*u-F('.00191')*u*u-3*F('.077625')*u/(u+F('2.25'))
        assert L==1+F('.0006')*u+F('.04409')*u*u-F('.046')*u**3/(u+F('2.25'))
        residuals.append((abs(1/H-A),abs(1/L-B)))
    assert len(residuals)==8 and max(map(max,residuals))<F(1,10000)
    print('exploratory contact witness max errors A B',fmt(*map(max,zip(*residuals))))
