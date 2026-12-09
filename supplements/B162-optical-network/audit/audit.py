"""Independent PDF extraction and arbitrary-precision node-frequency adjustment.

Usage: python3 audit.py paper.pdf /path/to/secondary-optical-analysis
The second argument supplies tables to check, never input to the fit.
"""
from pathlib import Path
import csv,re,sys,json,unicodedata,hashlib
from decimal import Decimal
import pymupdf as pdf
import numpy as np
import mpmath as mp
from scipy.stats import chi2
mp.mp.dps=75
source=Path(sys.argv[1]);donor=Path(sys.argv[2]);doc=pdf.open(source)
def norm(x):return unicodedata.normalize('NFKC',x).replace('−','-')
def vertex(x):return ''.join(norm(x).split())
def rows(p):
    with p.open() as f:return list(csv.DictReader(f))
p=doc[5]; text=norm(p.get_text(sort=True)); words=p.get_text('words')
parsed=[]
for line in text.splitlines():
    mat=re.match(r'^\s*(\d{1,2})\s+(\d\.[\d ]*?)\((\d+)\)\s+(\d\.\d+)\s*×\s*10\s*(-\d+)\s+(Local|Fiber|GNSS)\s+',line)
    if not mat:continue
    item,r,lsd,u,exp,method=mat.groups();item=int(item)
    ids=[w for w in words if 115<w[0]<119 and w[4]==str(item) and w[1]>185]
    assert len(ids)==1
    y=ids[0][3]
    def clock(minx,maxx):
        col=sorted([w for w in words if minx<=w[0]<maxx and abs(w[3]-y)<4.5],key=lambda w:w[0])
        return vertex(''.join(w[4] for w in col))
    parsed.append((item,clock(342,400),clock(400,510),method,r.replace(' ',''),lsd,u+'e'+exp))
assert [r[0] for r in parsed]==list(range(1,39))
saved=rows(donor/'ratios.csv')
for x,y in zip(parsed,saved,strict=True):
    want=(int(y['id']),vertex(y['numerator']),vertex(y['denominator']),y['method'],y['ratio'],y['uncertainty_last_digits'],y['fractional_u'])
    assert x==want,(x,want)
s3='\n'.join(norm(doc[i].get_text()) for i in (22,23,24))
co={(int(i),int(j)):Decimal(r) for i,j,r in re.findall(r'r\s*\(\s*(\d+)\s*,\s*(\d+)\s*\)\s*=\s*(-?\d\.\d{3})',s3)}
assert co=={(int(r['left']),int(r['right'])):Decimal(r['rho']) for r in rows(donor/'correlation.csv')}
vertices=sorted({v for x in parsed for v in x[1:3]})
A=mp.matrix(38,len(vertices)-1);R=mp.eye(38);V=mp.matrix(38,38);Vdiag=mp.matrix(38,38)
u=[mp.mpf(x[-1])*mp.mpf('1e18') for x in parsed]; logR=mp.matrix([mp.log(mp.mpf(x[4]))*mp.mpf('1e18') for x in parsed])
for i,x in enumerate(parsed):
    for j,node in enumerate(vertices[1:]): A[i,j]=int(node==x[1])-int(node==x[2])
for (i,j),v in co.items():R[i-1,j-1]=R[j-1,i-1]=mp.mpf(str(v))
for i in range(38):
    for j in range(38):V[i,j]=u[i]*u[j]*R[i,j]
    Vdiag[i,i]=u[i]**2
def fit(cov):
    # This direct node fit takes the raw logs at 75 digits. No cycle training baseline enters.
    W=cov**-1; beta=mp.lu_solve(A.T*W*A,A.T*W*logR)
    d=logR-A*beta
    return float((d.T*W*d)[0])
forest=[];complement=[]
for i in range(38):
    test=forest+[i]
    if np.linalg.matrix_rank(np.array([[float(A[k,j]) for j in range(A.cols)] for k in test]))==len(test):forest.append(i)
    else:complement.append(i)
At=mp.matrix([[A[k,j] for j in range(A.cols)] for k in forest])
beta_tree=mp.lu_solve(At,mp.matrix([logR[k] for k in forest]))
c=logR-A*beta_tree
archive=rows(donor/'cycles.csv')
assert [int(v['heldout']) for v in archive]==[i+1 for i in complement]
maxdiff=max(abs(float(c[i])-float(z['observed_log_closure_1e18'])) for i,z in zip(complement,archive))
assert maxdiff<=5.1e-10
full,diagonal=fit(V),fit(Vdiag);df=38-len(forest)
out={'pdf_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'num_ratio_rows':len(parsed),'num_published_correlations':len(co),'num_nodes':len(vertices),'tree_rows':[i+1 for i in forest],'degrees_of_freedom':df,'cycle_closure_max_abs_difference_in_1e18':maxdiff,'full_GLS_chi2':full,'diagonal_GLS_chi2':diagonal,'full_GLS_p':float(chi2.sf(full,df)),'diagonal_GLS_p':float(chi2.sf(diagonal,df))}
print(json.dumps(out,indent=2,sort_keys=True))
