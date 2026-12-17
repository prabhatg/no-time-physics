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
  line(x,Y(v),x+324,Y(v),'#c45328' if v==-1 else '#becad3')
  label(x-7,Y(v)+4,f'{v:g}',12,'#263d57','end')
 for v,t in zip(xs,labels):label(X(v),300,t,13,'#263d57','middle')
 for j,(series,name) in enumerate(zip(values,legends)):
  col=colors[j]
  label(x+115*j,337,name,14,col)
  pts=' '.join(f'{X(i)},{Y(y)}' for i,y in zip(xs,series))
  print(f'<polyline points="{pts}" stroke="{col}" fill="none" stroke-width="2.4"/>')
  for i,y in zip(xs,series):
   print(f'<circle cx="{X(i)}" cy="{Y(y)}" r="4" fill="{col}"/>')
w=[16,32,48,64]
r=read('rate/neutral')+read('rate/localized')
s=[[next(int(a['Slo'])/1e5-100 for a in r if a['m']==m and int(a['W'])==i and int(a['L'])==16*i and float(a['P'])==2) for i in w] for m in ['1.50','1.99']]
draw(70,'Moving gap before recoil','Excess (%) vs refinement W, logarithmic scale',w,w,[.2,.5,1,2,5,10,20],s,['m = 1.50','m = 1.99'],True)
r=read('counted/all')
m=[3,4,5]
s=[[next(int(a['ratioLo'])/1e6 for a in r if int(a['m'])==i and a['z']=='12' and a['t']=='2' and int(a['shift'])==j) for i in m] for j in [0,1]]
draw(514,'Geometry at fixed pitch','Mixed / shear vs smaller transverse count m',m,m,[-1.2,-1,-.8,-.6,-.4,-.2,0],s,['Aligned','Shifted'])
label(748,337,'Target −1',14,colors[2])
print('</svg>')
