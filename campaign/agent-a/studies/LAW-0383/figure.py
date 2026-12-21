from pathlib import Path
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 950 468" width="950" height="468"><title>Smeared response and site variance at increasing density</title><rect width="950" height="468" fill="#f6f9fc"/>']
def text(x,y,a,size=16,color='#16344c',w=400):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-weight="{w}" font-size="{size}" fill="{color}">{a}</text>')
def line(x,y,X,Y,color='#c9d7e1',w=1):
 s.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{color}" stroke-width="{w}"/>')
data=[list(map(float,l.split())) for l in Path('wave.log').read_text().splitlines()[1:]]
data=[d for d in data if d[1]==1 and d[2]==0]
text(26,46,'A smoother average can hide growing point noise',27,w=700)
text(26,80,'4D massless scalar  /  sharp links  /  24 Poisson orders at each expected count',18)
for i,(title,ymax,col) in enumerate([('Retarded RMS error',80,'#115a86'),('SJ reading × 1,000',2,'#007464'),('Mean site variance',8,'#9f4828')]):
 x=28+310*i
 text(x,134,title,19,w=700)
 z=[100*d[3] if i==0 else 1000*d[6] if i==1 else d[8] for d in data[:4 if i==0 else 3]]
 for k in range(3):
  y=350-92*k
  line(x,y,x+260,y)
  text(x,y-6,str(int(ymax*k/2))+('%' if i==0 else ''),13)
 if i==1:
  line(x+25,175,x+261,175,col,2)
  text(x+36,195,'1.903 continuum',14,col)
 for j,v in enumerate(z):
  xp=x+50+(61 if i==0 else 82)*j
  y=350-184*v/ymax
  s.append(f'<rect x="{xp-17}" y="{y:.2f}" width="34" height="{350-y:.2f}" fill="{col}"/>')
  text(xp-18,378,int(data[j][0]),14)
  text(xp-19,round(y-8),f'{v:.1f}%' if i==0 else f'{v:.2f}',14,col,700)
text(29,429,'Expected events per diamond. The 2,048-event runs measured response only.',17)
Path('results.svg').write_text(''.join(s)+'</svg>\n')
