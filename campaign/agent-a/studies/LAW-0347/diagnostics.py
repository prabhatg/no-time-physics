import csv
from math import sqrt,pi,exp,lgamma
from statistics import mean,stdev
from itertools import groupby
def flat(n):
    return (3*n*exp(lgamma(.5)+lgamma(n+1)-lgamma(n+1.5))-3*sum(1/i for i in range(1,n+1)))/(3*sqrt(pi*n))
def val(u):
    return '%.4f'%u
with open('orders.csv') as f:
    rows=list(csv.DictReader(f))
print('n, expected flat link ratio')
for n in [32,64,128,256,512]:print(n,val(flat(n)))
print('grid, usable; raw/max triangle failures and simultaneous failures (growth, flat); normalized flat mean bias obs-exp; growth/flat mean massive; massive SD/mean')
U=V=D=T=0
for key,g in groupby(rows,key=lambda j:(j['law'],j['p'],j['N'])):
    group=[r for r in g if int(r['n'])>=32]
    u=group[::2];v=group[1::2]
    if not u:continue
    def fail(q,s):return sum(float(j[s])>1 for j in q)
    def mass(q):return [float(j['X2']) for j in q]
    bias=mean(float(j['X0'])-flat(int(j['n'])) for j in v)
    print(*key,len(u),*[fail(q,s) for s in ['triangle','safe'] for q in (u,v)],val(bias),val(mean(mass(u))/mean(mass(v))),val(stdev(mass(u))/mean(mass(u))))
    T+=len(u);U+=fail(u,'safe');V+=fail(v,'safe')
    D+=sum(float(j['d'])>=3.5 and float(j['d'])<=4.5 for j in u)
print("usable, safe rejects order and flat, MM individuals within .5",T,U,V,D)
assert T==len(rows)-768
