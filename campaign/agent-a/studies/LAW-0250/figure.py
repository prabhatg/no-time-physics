from csv import DictReader
import math
src=list(DictReader(open('path.csv')))
print('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="556" viewBox="0 0 960 556" font-family="DejaVu Sans,sans-serif" fill="#122a43"><rect width="960" height="556" fill="#f7fafb"/>')
def label(x,y,t,sz=14,w=400,col='#122a43',a='start'):
 print(f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="{w}" fill="{col}" text-anchor="{a}">{t}</text>')
def line(x,y,z,u,c='#d7e1e8',dash='none',w=1):
 print(f'<line x1="{x}" y1="{y}" x2="{z}" y2="{u}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
label(34,41,'A vacuum burst can reverse direction',27,700)
label(34,71,'Energy moves from the rolling field into hidden photons and partially returns. No visible bath is assumed.',16)
case=[r for r in src if r['case']=='f10_2' and 427<=float(r['x'])<=513]
for offset,title,ymax,ds,unit in [(75,'Energy density',.032,[('vector_A','#087e83','Hidden photons')], 'Fraction of initial energy'),(538,'Cumulative local work',.08,[('work_A','#145a99','Forward'),('return_A','#b85526','Returned')], 'Fraction of initial energy')]:
 label(offset,121,title,19,700)
 label(offset,145,unit,13,400,'#4e6478')
 def X(t):return offset+355*(t-427)/86
 def Y(t):return 402-215*t/ymax
 for j in range(5):
  val=j/4*ymax
  line(offset,Y(val),offset+355,Y(val))
  label(offset-9,Y(val)+5,'%.1f%%'%(val*100),12,400,'#4e6478','end')
 for j in [430,450,470,490,510]:
  label(X(j),423,j,13,400,'#4e6478','middle')
 label(offset+177,449,'Jordan time × scalaron mass',14,400,'#4e6478','middle')
 for i,(key,col,title2) in enumerate(ds):
  xx=offset+160*i
  line(xx,166,xx+25,166,col,w=4)
  label(xx+33,171,title2,14,700,col)
  pts=' '.join('%.2f,%.2f'%(X(float(r['x'])),Y(float(r[key]))) for r in case)
  print(f'<polyline fill="none" stroke="{col}" stroke-width="3.2" stroke-linejoin="round" points="{pts}"/>')
 if offset==75:
  y=Y(.00579398)
  line(offset,y,offset+355,y,'#a94b23','5 4',1.8)
  line(offset+177,166,offset+204,166,'#a94b23','5 4',1.8)
  label(offset+209,171,'170 GeV equivalent',13,700,'#a94b23')
  line(X(432.879),191,X(432.879),402,'#87669c','3 4',1.4)
  label(X(432.879)+6,206,'Exit',13,700,'#78568d')
label(34,493,'The dashed threshold converts energy density to a temperature only under immediate equilibration.',15,600)
label(34,521,'LAW-0250   /   f/M = 0.01   /   m = 5 meV   /   384 momentum bins per helicity   /   samples every 0.25 units of mt',13,400,'#4e6478')
print('</svg>')
