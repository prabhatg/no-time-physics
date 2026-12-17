from csv import DictReader
rows=list(DictReader(open('bulk/scores.csv')))
neutral=list(DictReader(open('bulk/neutral.csv')))
print('<svg xmlns="http://www.w3.org/2000/svg" width="980" height="465" viewBox="0 0 980 465" role="img" aria-label="The soft light speed approaches the matter speed after one calibration. The largest sampled charged group speed exceeds 1.2.">')
print('<rect width="980" height="465" fill="#f7f9fb"/><g font-family="DejaVu Sans, sans-serif" fill="#132f43">')
def text(x,y,s,size=15,style=''):
 print(f'<text x="{x}" y="{y}" font-size="{size}" {style}>{s}</text>')
text(37,41,'The light cone improves, but a fast charged branch survives',25,'font-weight="bold"')
text(37,73,'Bulk determinant at fixed physical volume   /   Low momentum P = ¼   /   1% tolerance in green',16)
y=lambda v:372-(v-.85)*540
for v in [.9,1,1.1,1.2,1.3]:
 print(f'<path d="M90 {y(v)} H938" stroke="#d3dfe3"/>')
 text(40,y(v)+5,f'{v:.1f}')
print(f'<rect x="90" y="{y(1.01)}" width="848" height="10.8" fill="#b9dcc4"/>')
for b,k,c,title in [('1','cTlo','#994921','Original light'),('2','cTlo','#0c5674','Adjusted light'),('2','vLo','#783b83','Fastest sampled charge')]:
 pts=[]
 for i,w in enumerate([8,12,16,24,32,48,64]):
  a,=[r for r in rows if r['b']==b and r['P']=='0.25' and int(r['L'])==4*w and int(r['W'])==w]
  x=110+100*i;v=int(a[k])/1e7
  pts.append(f'{x},{y(v):.2f}')
  print(f'<circle cx="{x}" cy="{y(v)}" r="5" fill="{c}"/>')
  if b=='1':text(x,395,str(w),16,'text-anchor="middle"')
 print(f'<polyline points="{" ".join(pts)}" stroke="{c}" stroke-width="2.5" fill="none"/>')
 text(730,y(v)+4,title,16,f'fill="{c}"')
text(40,438,'W sets inverse lattice spacing. The added spatial term was calibrated at W = 16 and held fixed.',16)
print('</g></svg>')
