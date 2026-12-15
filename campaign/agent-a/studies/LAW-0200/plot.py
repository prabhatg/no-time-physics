import csv
def read(path):return list(csv.DictReader(open('bulk/'+path+'.csv')))
print('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="365" viewBox="0 0 900 365"><rect width="900" height="365" fill="#f6f8fb"/>')
def label(x,y,t,size=14,c='#132e49',anchor='start'):
 print(f'<text x="{x}" y="{y}" font-size="{size}" font-family="sans-serif" fill="{c}" text-anchor="{anchor}">{t}</text>')
def line(a,b,c,d,color):
 print(f'<path d="M{a} {b} L{c} {d}" stroke="{color}"/>')
def panel(x,points,hi,text1,text2,legends):
 label(x-26,32,text1,19)
 label(x-26,57,text2,14)
 def Y(y):return round(276-184*y/hi,2)
 for level in [0,1,hi/2,hi]:
  y=Y(level)
  line(x,y,x+336,y,'#909eb2' if level!=1 else '#c14733')
  label(x-7,y+5,f'{level:g}',13,'#364b60','end')
 for i,(w,vals) in enumerate(points):
  u=x+26+i*94
  label(u,300,str(w),14,'#253841','middle')
  for j,v in enumerate(vals):
   c=['#007970','#5a58a6'][j]
   print(f'<rect x="{u-21+j*23}" y="{Y(v)}" width="19" height="{round(276-Y(v),2)}" fill="{c}"/>')
 label(x+322,300,'W')
 for j,t in enumerate(legends):label(x-12+170*j,338,t,15,['#007970','#5a58a6'][j])
rows=read('neutral')+read('localized')
ws=[16,32,48,64]
panel(75,[(w,[100*(int(r['Slo'])/1e7-1) for r in rows if int(r['W'])==w and int(r['L'])==16*w]) for w in ws],18,'Localized binding excess (%)','P = 2, side 32π. Red line marks 1%.',['Rest 1.50','Rest 1.99'])
cost={int(w):int(x)/1e7 for w,a,x,y in map(str.split,open('bandwidth/bound.log'))}
panel(515,[(w,[cost[w],2*cost[w]]) for w in ws],5.5,'Minimum mass correction','Contact through ν = 2, side 2π. Limit 1.',['Strength 1/8','Strength 1/4'])
print('</svg>')
