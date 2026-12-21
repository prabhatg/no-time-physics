from pathlib import Path
import csv
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="430" viewBox="0 0 1100 430"><rect width="1100" height="430" fill="#f6f9fc"/>']
ink,blue,red,teal,grid='#152e49','#205ba8','#b74428','#00766e','#ccd8e5'
def text(x,y,t,size=14,c=ink,weight=400,align='start'):
 s.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial,sans-serif" text-anchor="{align}" font-size="{size}" font-weight="{weight}">{t}</text>')
def line(x,y,a,b,c=grid,w=1):
 s.append(f'<path d="M{x:.2f} {y:.2f} L{a:.2f} {b:.2f}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
 s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{c}" stroke="white"/>')
def data(f):return list(csv.DictReader(Path(f+'.tsv').read_text().splitlines(),delimiter='\t'))
def frame(left,y,vals):
 for t in vals:
  line(left,y(t),left+270,y(t))
  text(left-7,y(t)+5,'%g'%t,12,ink,400,'end')
text(24,32,'LAW-0385    /    Three independent checks',21,ink,700)
for x,label in [(24,'01    Stable flat equations'),(391,'02    Singular start'),(750,'03    Torsion balance')]:text(x,76,label,17,ink,700)
X=lambda a:70+1350*(a+.05)
Y=lambda b:320-6200*(b-.018)
frame(70,Y,[.02,.03,.04,.05])
for a in [-.05,0,.05,.1,.15]:text(X(a),340,'%g'%a,12,ink,400,'middle')
pts=' '.join('%.2f,%.2f'%(X(float(r['a'])),Y(float(r['b']))) for r in data('loop'))
s.append(f'<polygon points="{pts}" fill="#a5e4db" stroke="{teal}" stroke-width="2"/>')
dot(X(.02),Y(.03),ink)
text(24,103,'Coefficient b against a',14)
text(24,376,'Dot at (.02, .03). All stable coefficients',14)
text(24,398,'fail particle spectral positivity.',14)
Y=lambda r:320-950*(r-.82)
frame(429,Y,[.85,.90,.95,1])
line(429,Y(1),699,Y(1),ink,1.5)
text(391,103,'Corrected mean and 95% interval',14)
for k in range(4):
 x=452+74*k
 text(x,340,str(12+4*k),12,ink,400,'middle')
 for j,col in [(1,blue),(2,red)]:
  r=next(row for row in data('stats') if row['name']=='corrected' and int(row['p'])==j and int(row['e'])==12+4*k)
  if int(r['valid'])<2:continue
  a=x+(-7 if j==1 else 7)
  lo,hi=map(lambda f:Y(float(r[f])),['low95','high95'])
  line(a,lo,a,hi,col,2)
  dot(a,Y(float(r['mean'])),col)
text(391,376,'Radiation',14,blue,700)
text(476,376,'Matter',14,red,700)
text(550,376,'by log₂ expected N',14)
text(391,398,'Valid runs only. Two cells lack intervals.',14)
X=lambda l:794+45*(l-50)
Y=lambda v:320-850*(v-.28)
frame(794,Y,[.3,.35,.4,.45,.5])
line(X(50),Y(1/3),X(56),Y(1/3),ink,1.5)
for l in (50,52.3,56):text(X(l),340,'%g'%l,12,ink,400,'middle')
for name,col in [('plus',blue),('absolute',teal)]:
 a,b=[float(row[name]) for row in data('force')[1:3]]
 line(X(50),Y(a),X(56),Y(b),col,2)
 for l,f in [(50,a),(56,b)]:dot(X(l),Y(f),col)
dot(X(52.3),Y(1/3),red)
text(750,103,'Reported limits on α by range (μm)',14)
text(750,376,'Positive',14,blue,700)
text(828,376,'Absolute',14,teal,700)
text(908,376,'Target 1/3',14,red,700)
text(750,398,'Lines show linear interpolation.',14)
Path('results.svg').write_text(''.join(s)+'</svg>\n')
