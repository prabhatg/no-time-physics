import csv
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 930 342" font-family="sans-serif" font-size="14" fill="#183347"><rect width="930" height="342" fill="#f7fafc"/>')
def label(x,y,t,s=14,c='#183347',a='start'):
 print(f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{c}">{t}</text>')
def line(x,y,z,w,c='#cfdae3',s=1):
 print(f'<path d="M{x} {y}L{z} {w}" stroke="{c}" stroke-width="{s}"/>')
def chart(x0,title,Y,names,rows):
 label(x0-28,32,title,18)
 y0,y1=Y(-1),Y(1)
 print(f'<rect x="{x0}" y="{min(y0,y1)}" width="360" height="{abs(y0-y1)}" fill="#c2efdb"/>')
 for i in rows:
  y=Y(i)
  line(x0,y,x0+360,y)
  label(x0-8,y+5,f'{i:g}',13,a='end')
 for j,n in enumerate(names):
  label(x0+180*(2*j+1)/len(names),282,n,14,a='middle')
def series(xs,ys,c):
 for j,(x,y) in enumerate(zip(xs,ys)):
  if j:line(xs[j-1],ys[j-1],x,y,c,2.7)
  print(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{c}"/>')
blue='#005a8e';red='#b44821'
data=[float(l.split()[5])*1e-7+100 for l in open('mesh/moment.log') if not l.startswith('limit')]
chart(62,'Gravity error   100 × (1 + B/A)',lambda i:250-4*i,['2','4','8','16','32','64'],[0,10,20,30,40,50])
series([92+60*i for i in range(6)],[round(250-4*y,3) for y in data],blue)
label(62,314,'Signed scalar subtraction, inverse pitch t',14,blue)
chart(524,'Shallow gap error   100 × (S − 1)',lambda i:151-25*i,['P = 1','P = 2','P = 3'],[-4,-2,0,2,4])
for file,col in [('trial',red),('feed',blue)]:
 r={int(l['P']):int(l['S0']) for l in csv.DictReader(open('memory/'+file+'.csv')) if l['cloud']=='1' and l['m']=='199' and l['n']=='10' and l['k']==('0' if file=='trial' else '128')}
 series([584,704,824],[round(151-25*(r[p]*1e-7-100),3) for p in (1,2,3)],col)
label(524,310,'Supplied continuum band',14,red)
label(524,330,'Rest-matched recoil band at pitch 1/128',14,blue)
print('</svg>')
