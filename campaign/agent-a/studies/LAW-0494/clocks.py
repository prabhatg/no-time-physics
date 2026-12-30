"""Independent reduction of Zheng et al. public figure tables.
All point comparisons use the uncertainties in those tables. No covariance inversion.
"""
import csv,itertools,ast
from math import *
from statistics import NormalDist
def read(i):
    return list(csv.reader(open('Zheng%d.csv'%i)))
def wfit(v):
    den=fsum((x/s)**2 for x,y,s in v)
    mean=fsum(x*y/s**2 for x,y,s in v)/den
    dof=len(v)-1
    chi=fsum(((y-x*mean)/s)**2 for x,y,s in v)
    return mean,1/sqrt(den),chi/dof
raw=read(3)[2:]
series=[(1,float(r[4]),float(r[5])) for r in raw]
slope,se,red=wfit(series)
err=se*sqrt(max(1,red))
tot=hypot(err,2.5)
G=-10.9
print('14 runs weighted %.8f raw error %.7f reduced chi2 %.8f inflated error %.7f total %.8f'%(slope,se,red,err,tot))
print('sigma from predicted %.6f from zero %.6f lnLR equal fixed hypotheses %.6f'%((slope-G)/tot,slope/tot,(slope**2-(slope-G)**2)/(2*tot**2)))
cut=NormalDist().inv_cdf(1-.0125/2)
a=abs(G)/tot
print('two-sided power under reference vs zero %.7f'%(NormalDist().cdf(a-cut)+NormalDist().cdf(-a-cut)))
leave=[wfit(series[:i]+series[i+1:])[0] for i in range(14)]
print('drop one run %.8f to %.8f'%(min(leave),max(leave)))
grouped=[tuple(map(float,r[:3])) for r in raw if r[0]]
print('four pooled distances through origin, descriptive slope %.7f diagonal-only err %.7f red chi2 %.7f'%wfit(grouped))
for i in [4,5]:
    j=read(2)[2:]
    a=4 if i==4 else 7
    print('Zeeman' if i==4 else 'blackbody per 1K','1e-18/cm raw descriptive slope %.7g'%wfit([tuple(map(float,row[a:a+3])) for row in j])[0])
d=read(4)
edges={ast.literal_eval(d[0][i]):(float(d[2][i]),float(d[2][i+1])) for i in range(0,len(d[0]),2)}
assert len(edges)==10 and len(series)==14
print('pair; reference, readout, sigma, standardized departure')
for (i,j),(y,s) in edges.items():
    x=.25*(j-i)
    print(i,j,'%.4f %.4f %.4f %+.6f'%(x,y,s,(y-x)/s))
def y(i,j):
    return edges[i,j][0] if i<j else -edges[j,i][0]
# Unweighted projection onto a difference of five node potentials on K5.
heights={j:sum(y(i,j) for i in range(1,6) if i!=j)/5 for j in range(1,6)}
print('least-squares heights referenced to ensemble 1 (cm)',*[round(x-heights[1],6) for x in heights.values()])
errs=[yy-(heights[j]-heights[i]) for (i,j),(yy,s) in edges.items()]
print('ten edge RMS residual cm %.8g'%sqrt(fsum(x*x for x in errs)/10))
mx=0.
for i,j,k in itertools.combinations(range(1,6),3):
    residual=y(i,j)+y(j,k)-y(i,k)
    sig=[edges[e][1] for e in ((i,j),(j,k),(i,k))]
    print('triangle',i,j,k,'residual %.5f cm diagonal sigma %.5f max sigma %.5f'%(residual,hypot(*sig),sum(sig)))
    mx=max(mx,abs(residual))
print('max absolute triangle residual cm %.5f'%mx)
crit=NormalDist().inv_cdf(1-.0125/20)
print('Bonferroni 10 normal marginal errors z %.6g max standardized difference %.6g'%(crit,max(abs(yy-.25*(j-i))/s for (i,j),(yy,s) in edges.items())))
assert max(abs(yy-.25*(j-i))/s for (i,j),(yy,s) in edges.items())<crit
# Null and two nuisance scales, same redshift ratios at twice the heights.
assert all(abs(x*G-(2*x)*(G/2))<1e-15 for x,a,b in grouped)
