"""Full Cartan Hessians, singlet projection and two independent normalizations."""
import csv, math
import numpy as np
from scipy.linalg import expm
import sympy as S
from fractions import Fraction as Q

sizes=(0,1,2,4,16,64)
X=S.Symbol('X')
kernel=S.polylog(2,X)+S.log(1-X)-S.log(1-X)/X
linear=kernel.series(X,0,3).removeO().expand().coeff(X)
assert linear==S.Rational(1,2)
print('Buchbinder-Pletnev two-hyper coefficient',linear)
rows=[]; transfer=[]; worst=0
for n in sizes:
    r=n+1
    eye=S.eye(r)
    p=eye[:,0]
    # long root and 4 full fundamentals with two weights each, in thirds
    DD3=10*p*p.T+sum((p*p.T for _ in range(8)),S.zeros(r))
    ND3=S.zeros(r)
    for j in range(1,r):
        for sign in (-1,1):
            x=p+sign*eye[:,j]
            y=p-eye[:,j]
            DD3+=(10+1+1)*x*x.T
            ND3+=(10+1+1)*y*y.T
    DD,ND=DD3/3,ND3/3
    A=DD[0,0]
    C=S.ones(r,1)
    assert ND*C==S.zeros(r,1) and DD*p==A*p and A-ND[0,0]==6
    assert A==8*n+6
    if n==0:
        rows.append([n,A,0,'NA',6,'NA','NA'])
        continue
    R=r*p-C
    assert C.dot(R)==0 and R.dot(R)==n*r
    BR=R.dot(ND*R)/R.dot(R)
    assert ND*R==BR*R
    # independent from the Cartan Hessian, compare coefficients of q^2
    kernel_ratio=4*n*(S.Rational(r,n)*linear)/(2*linear)
    assert 4*kernel_ratio==BR and BR==8*r and A-BR==-2
    assert ND==BR*(R*R.T)/(n*r)+8*(eye-C*C.T/r-R*R.T/(n*r))
    assert DD==8*eye+(A-8)*p*p.T
    assert p==(R+C)/r
    print('N',n,'DD',A,'ND00',ND[0,0],'NDrel',BR,'kernel',4*kernel_ratio,'leak cap',Q(4*n,r*r))
    rows.append([n,A,ND[0,0],BR,6,A-BR,Q(4*n,r*r)])
    # matrix exponential from the full operator, without projecting first
    for tag,t in [('zero',0),('short',0.01),('max',math.pi/(8*r)),('revival',math.pi/(4*r))]:
        col=expm(1j*t*np.array(ND,dtype=float))[:,0]
        theory=(1+n*np.exp(8j*r*t))/r
        loss=float(np.linalg.norm(col[1:])**2)
        predicted=4*n/r**2*math.sin(4*r*t)**2
        worst=max(worst,abs(col[0]-theory),abs(loss-predicted),abs(1-np.vdot(col,col)))
        transfer.append([n,tag,*[format(z,'.12g') for z in (t,col[0].real,col[0].imag,loss)]])
print('maximum absolute transfer error %.3e'%worst)
assert worst<1e-10
for path,cols,data in [
  ('spectrum','N DD ND00 NDrel gap00 gapRel maxLeak',rows),
  ('transfer','N case t real imag leakage',transfer)]:
    with open(path+'.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(cols.split());writer.writerows(data)
# All-rank algebra and constant-tau family.
d,n,s=S.symbols('d n s',positive=True)
def full(x):return d*x**2/4+(d-1)*x/2
delta=S.expand(8*(full(n+1)-full(n)-S.Rational(1,4)))
assert S.expand(delta-4*d*n-6*(d-1))==0
b00=4*d*n+s
assert S.simplify(delta-(n+1)*b00/n-(2*d-6-(n+1)*s/n))==0
with open('deficits.csv','w') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow('type d deficit_over_pi N anomaly residual conditional_relative_gap'.split())
    for name,sevens in zip('H0 H1 H2 D4 E6 E7 E8'.split(),[2,3,4,6,8,9,10]):
        D=Q(12,12-sevens)
        angle=Q(sevens,6)
        for count in sizes:
            measured=delta.subs({n:count,d:D})
            gap=measured-4*D*count
            assert gap==6*angle/(2-angle)==6*(D-1)
            writer.writerow([name,D,angle,count,measured,gap,2*D-6 if count else 'NA'])
        print(name,D,angle,gap,'if s=0 and N>=1',2*D-6)
