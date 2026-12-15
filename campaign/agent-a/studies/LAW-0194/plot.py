import csv
from html import escape
rows=list(csv.DictReader(open('recoil/scores.csv')))
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 552" role="img"><title>Moving gaps compared with their covariant values</title><rect width="1000" height="552" fill="#fafbf8"/>')
def text(x,y,s,size=16,weight=400,color='#16324a',anchor='start'):
 print(f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(str(s))}</text>')
def line(x,y,u,v,col='#dbe2e4',w=1):
 print(f'<path d="M {x} {y} L {u} {v}" stroke="{col}" stroke-width="{w}"/>')
def horizontal(x):return round(291+(x-.92)*255,2)
text(36,42,'A speed match can hide excess binding in motion',28,700)
text(36,75,'Each dot is one face-center box at P = 2. The target gap ratio is 1.',18)
for x in (1,1.5,2,2.5,3):
 u=horizontal(x)
 line(u,111,u,442,'#177462' if x==1 else '#dbe2e4',2 if x==1 else 1)
 text(u,104,x,14,anchor='middle')
text(919,104,'Gap passes',14,600,anchor='middle')
for index,(j,m) in enumerate([(2,0),(2,1),(4,0),(4,1),(16,0),(16,1)]):
 y=143+index*53
 subset=[v for v in rows if (v['X'],v['weight'],v['cap'],v['invH'])==('3',str(m),'0',str(j))]
 assert len(subset)==8
 if not m:
  text(36,y+6,'h = 1/'+str(j),17,700)
  if index:line(36,y-27,964,y-27)
 text(164,y+6,'Weighted' if m else 'Point',17)
 text(921,y+6,str(sum(int(v['gapPass']) for v in subset))+' / 8',17,600,anchor='middle')
 for k,v in enumerate(subset):
  x=horizontal((int(v['scoreLo'])+int(v['scoreHi']))/2e10)
  color='#006f87' if int(v['speedPass']) else '#be4d24'
  print(f'<circle cx="{x}" cy="{y+4*k-14}" r="4.1" stroke="#fff" stroke-width=".65" fill="{color}"/>')
text(36,476,'●   Speed passes',16,600,'#006f87')
text(260,476,'●   Speed fails',16,600,'#be4d24')
text(498,476,'All rows keep X = 1 and 3, with no capacitor.',16)
text(36,519,'Point and weighted transitions use the same oscillator. Both gates allow a 1% deviation.',17)
print('</svg>')
