"""Direction review only. No revised masses, new trials or fitted parameters."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import csv,math,re
from statistics import NormalDist
from decimal import Decimal as D, getcontext
import z3 as z
root=Path(__file__).resolve().parent
studies=root.parent/'studies'
claims=studies/'LAW-0400/claims.tsv'
b=claims.read_bytes()
assert sha256(b''.join(b.splitlines(True)[:811])).hexdigest()=='ed857ad036d567b9b15a17aefcf9ef29dd71839676bc6984d9bada4bd1824f36'
def read(f): return list(csv.DictReader(f.read_text().splitlines(),delimiter='\t',quoting=csv.QUOTE_NONE))
a=read(claims)
index=(root.parents[2]/'docs/evidence-law-0404.md').read_text()
ids=set(re.findall(r'LAW-\d{4}',index))
print('B prefix OK. Total indexed claims',len(a),sorted(Counter(r['kind'] for r in a).items()))
print('status',sorted(Counter(r['status'] for r in a).items()))
assert set(r['LAW'] for r in a)=={f'LAW-{n:04d}' for n in range(1,401)}
m=read(studies/'LAW-0404/milestone.tsv')[-231:]
assert len(set(r['sector'] for r in m))==11
for n in range(384,405):
    rows=[r for r in m if r['study']==f'LAW-{n:04d}']
    assert len(rows)==len({r['sector'] for r in rows})==11
print('384-404',len(m),sorted(Counter(r['classification'] for r in m).items()))
print('first words Control or Unchanged',sum(bool(re.match(r'^\[?(Control|Unchanged)\b',r['evidence in earlier table or current report'])) for r in m))
ranges=[(1,32,'contact'),(33,96,'readout'),(97,143,'shared laws'),(144,166,'compactification'),(167,224,'order and induced fields'),(225,273,'stress and scalar sector'),(274,323,'vacuum and matter'),(324,383,'transfer and identifiability'),(384,393,'causal field closure'),(394,400,'holography'),(401,402,'UV flow'),(403,404,'galaxies')]
seen=[]
with (root/'map.tsv').open('w') as f:
    print('ID','reading block','title from catalogue or report','index mention','catalogue entries','record',sep='\t',file=f)
    for lo,hi,name in ranges:
        for n in range(lo,hi+1):
            k=f'LAW-{n:04d}'
            seen.append(k)
            v=[r for r in a if r['LAW']==k]
            if v:
                title=v[0]['title']
                status=', '.join(sorted(set(r['status'] for r in v)))
            else:
                report=(studies/k/'README.md').read_text()
                title=next(l for l in report.splitlines() if l.startswith('# ')).split(k)[1].lstrip(' ·•')
                status='separate checkpoint'
            print(k,name,title,'yes' if k in ids else 'no',len(v) if v else '-',status,sep='\t',file=f)
assert len(set(seen))==len(seen)==404
print('IDs',len(seen),'missing study flags',[r['LAW'] for r in a if 'folder missing' in r['title']])
print('not mentioned literally in evidence snapshot',sorted(set(seen)-ids))
# CODATA 2022 D3-D6 as printed. SI factors of 1e-9 cancel.
getcontext().prec=45
x,y,rb,cs=map(D,['4.59135925890','3.0023694721','86.9091805291','132.9054519585'])
u,v,s,t=D('0.00000000065')/x,D('0.0000000012')/y,D('0.0000000065')/rb,D('0.0000000086')/cs
ratio=cs*y/(rb*x)
delta=ratio.ln()*10**9
massvar=s*s+t*t-2*D('.1032')*s*t
print('Cs/Rb ln ratio ppb %.7f, mass uncertainty ppb %.7f'%(delta,massvar.sqrt()*10**9))
normal=NormalDist()
c=normal.inv_cdf(.975)
def power(k):return normal.cdf(k-c)+normal.cdf(-k-c)
for fac in [D(1),D('2.5')]:
    se=float(fac*(u*u+v*v+massvar).sqrt()*10**9)
    print('width factor %.1f SD_ppb %.7f nominal pull %.4f power_1ppb %.4f'%(fac,se,float(delta)/se,power(1/se)))
print('1 ppb max SD at 90 percent power %.5f'%(1/3.241516))
# Log readouts, zero point mu, species contrast d and apparatus contrast b.
mu,d,b,i,alt=z.Reals('mu d b i alt')
def test(label,expected,*conds):
    solver=z.Solver()
    solver.add(*conds)
    answer=solver.check()
    assert answer==expected
    print(label,answer)
test('same two diagonal observations with unequal species shifts',z.sat,d!=alt,mu+d+b==mu+alt+(b+d-alt),d==1,b==0,alt==0)
test('shared apparatus, additive',z.unsat,(mu+d)-mu!=d)
test('rectangle identifies interaction',z.unsat,(mu+d+b+i)-(mu+d)-(mu+b)+mu!=i)
test('species gain survives full cross',z.sat,d!=alt,d+i==alt,b==0,d==1,alt==0)
q,r,k1,k2,k3=z.Reals('q r k1 k2 k3')
test('two closed ports',z.unsat,q!=0,k1*q-k2*q==0,k1!=k2)
test('third port',z.sat,q==1,r==1,k1==1,k2==2,k3==3,k1*q-k2*(q+r)+k3*r==0)
