from math import *
from collections import defaultdict
from statistics import mean,stdev
g=defaultdict(list)
for s in open('sj.log'):
    if s.startswith('entropy '):
        M,i,r,j,x,n,p,q,A,S=map(float,s.split()[1:])
        if M==2048 and r==4:g[j,x].append(S/A*1000)
print('<svg xmlns="http://www.w3.org/2000/svg" width="880" height="410" viewBox="0 0 880 410"><rect width="880" height="410" fill="#f8fafc"/><g font-family="sans-serif" fill="#15324b">')
def txt(x,y,s,f=15,w=400):print(f'<text x="{x}" y="{y}" font-size="{f}" font-weight="{w}">{s}</text>')
txt(32,38,'Entropy per unit area changes with the retained modes',24,700)
txt(32,66,'Six paired diamonds at mean count 2,048 and r = 4. Error bars show one standard error.',15)
for y in range(0,26,5):
    h=338-9*y
    print(f'<path d="M76 {h}H832" stroke="#ccdae4"/>')
    txt(42,h+5,str(y))
for j,dx,col,label,tx in [(1,-50,'#125593','Primary',320),(2,0,'#be5226','Double rank',460),(0,50,'#008478','Local cut only',644)]:
    print(f'<rect x="{tx}" y="83" width="13" height="13" fill="{col}"/>')
    txt(tx+20,95,label)
    for i,x in enumerate([.55,.70,.85]):
        a=g[j,x];m=mean(a);e=9*stdev(a)/sqrt(len(a));h=338-9*m;b=207+i*248+dx
        print(f'<rect x="{b-19}" y="{h}" width="38" height="{9*m}" fill="{col}"/><path d="M{b} {h-e}v{2*e}m-5 0h10m-10 {-2*e}h10" stroke="#132735" fill="none"/>')
        if j==2:txt(b-16,361,'%.2f'%x)
txt(32,95,'1,000 × S ℓ² / area',15,600)
txt(310,393,'Subdiamond to parent radius ratio',15,600)
print('</g></svg>')
