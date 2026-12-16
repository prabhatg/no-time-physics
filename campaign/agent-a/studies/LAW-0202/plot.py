import csv
def read(path):return list(csv.DictReader(open(path+'.csv')))
print('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="365" viewBox="0 0 900 365"><rect width="900" height="365" fill="#f6f8fb"/>')
def label(x,y,t,size=14,c='#132e49',anchor='start'):
 print(f'<text x="{x}" y="{y}" font-size="{size}" font-family="sans-serif" fill="{c}" text-anchor="{anchor}">{t}</text>')
def line(a,b,c,d,color):
 print(f'<path d="M{a} {b} L{c} {d}" stroke="{color}"/>')
from math import log
colors=['#00796b','#6651b8','#c45328']
def draw(x,title,units,xs,labels,ys,values,legends,logaxis=False):
 label(x-34,33,title,19)
 label(x-34,59,units)
 def X(v):return x+12+300*(v-xs[0])/(xs[-1]-xs[0])
 def Y(v):
  f=log if logaxis else float
  return round(275-185*(f(v)-f(ys[0]))/(f(ys[-1])-f(ys[0])),2)
 for v in ys:
  line(x,Y(v),x+324,Y(v),'#c45328' if v==1 and not logaxis else '#becad3')
  label(x-7,Y(v)+4,f'{v:g}',12,'#263d57','end')
 for v,t in zip(xs,labels):label(X(v),300,t,13,'#263d57','middle')
 for j,(series,name) in enumerate(zip(values,legends)):
  col=colors[j]
  label(x+148*j,337,name,14,col)
  pts=' '.join(f'{X(i)},{Y(y)}' for i,y in zip(xs,series))
  print(f'<polyline points="{pts}" stroke="{col}" fill="none" stroke-width="2.4"/>')
  for i,y in zip(xs,series):
   print(f'<circle cx="{X(i)}" cy="{Y(y)}" r="4" fill="{col}"/>')
p=[1,2,3]
r=read('fermion/boost')
b=[[next(int(x['Slo'])/1e7-100 for x in r if x['k']=='128' and x['R']=='2' and x['m']=='199' and x['mode']==mode and int(x['P'])==i) for i in p] for mode in ('lab','both')]
b[1]=[next(int(x["SLo"])/1e7-100 for x in read("closure/mass") if x["k"]=="128" and x["n"]=="10" and x["m"]=="199" and x["mode"]=="two" and int(x["P"])==i) for i in p]
draw(74,'Shallow neutral binding','Gap excess (%) vs momentum, pitch 1/128',p,p,[0,1,2,3,4,5],b,['Lab','Modified boost'])
label(348,337,'1% gate',13,colors[2])
k=[8,10,12,14,16]
r=read('charge/scores')
s=[[next(int(x['extraLo'])/1e9 for x in r if x['kind']==name and x['eta']=='1' and x['m']=='1' and int(x['k'])==i) for i in k] for name in ('Maxwell','atom')]
draw(515,'Residual scalar energy floor','Excess over free energy vs k, pitch 2⁻ᵏ',k,k,[.01,.1,1,10,100,1000,10000],s,['Maxwell','With contact'],True)
print('</svg>')
