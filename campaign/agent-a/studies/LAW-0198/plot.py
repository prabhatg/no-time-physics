from csv import DictReader
rows=list(DictReader(open('pair/scores.csv')))
print('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="450" viewBox="0 0 960 450" role="img" aria-label="Changing photon residue reduces the gap excess. Energy-dependent exchange misses one percent at all five settings.">')
print('<rect width="960" height="450" fill="#f8fafb"/><g font-family="DejaVu Sans, sans-serif" fill="#132f43">')
def text(x,y,s,size=15,style=''):
 print(f'<text x="{x}" y="{y}" font-size="{size}" {style}>{s}</text>')
text(35,44,'One photon spectrum, two different binding predictions',25,'font-weight="bold"')
text(35,75,'Excess in the moving gap at P = 2   /   e² = 1/8   /   Full line correction at order e²',16)
y=lambda v:342-11*v
for v in range(0,21,5):
 print(f'<path d="M89 {y(v)} H920" stroke="#d3dfe3"/>')
 text(40,y(v)+5,str(v)+'%')
print(f'<rect x="89" y="{y(1)}" width="831" height="22" fill="#cbe4cf"/>')
for j,(b,m,c,title) in enumerate([('0','avg','#903f22','Original, average'),('0','ret','#e07c3c','Original, E-dependent'),('2','avg','#0c5674','Matched, average'),('2','ret','#228c9e','Matched, E-dependent')]):
 text([37,239,484,690][j],106,'● '+title,16,f'fill="{c}"')
 for i,(L,W) in enumerate([(384,8),(512,8),(768,8),(576,12),(768,16)]):
  x=170+166*i
  if j==0:text(x,389,f'{L} / {W}',16,'text-anchor="middle"')
  a=[r for r in rows if (r['wire'],r['mode'],r['P'],r['L'],r['W'],r['model'],r['lambda'],r['g'])==(b,m,'2',str(L),str(W),'line','1.0','1.0')]
  if not a:continue
  assert len(a)==1
  z=y((int(a[0]['Slo'])+int(a[0]['Shi']))/2e6-100)
  print(f'<circle cx="{x+26*j-39}" cy="{z:.2f}" r="7" fill="{c}"/>')
text(39,430,'L / W denotes box sites and inverse pitch parameter. Green band is ±1%. Missing orange points were untested.',15)
print('</g></svg>')
