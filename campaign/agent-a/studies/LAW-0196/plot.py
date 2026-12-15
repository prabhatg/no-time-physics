"""Plot only certified lower limits, with separate scales."""
from csv import DictReader
rows=list(DictReader(open('maxwell/scores.csv')))
def floors(name):
 return [int(r['ratioLo'])/1e6 for r in rows if r['variant']==name and r['M']==r['L'] and r['muL']=='0']
soft=[int(s.split()[6])/1e9 for s in open('maxwell/ewald.log') if 'score floor' in s]
assert len(soft)==3
print('<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="445" viewBox="0 0 1000 445" role="img" aria-label="Lower limits on the moving binding excess remain above one percent in every cube">')
print('<rect width="1000" height="445" fill="#f6f8fa"/><g font-family="DejaVu Sans, sans-serif" fill="#112943">')
def label(x,y,s,size=16,style=''):
 print(f'<text x="{x}" y="{y}" font-size="{size}" {style}>{s}</text>')
label(36,43,'Minimum excess over the relativistic binding prediction',25,'font-weight="bold"')
label(36,74,'Certified lower bounds in cubic boxes   ·   Upper bounds exceed this scale',16)
groups=[('Original',floors('raw')),('Axial correction',floors('axis')),('Full static',floors('bulk')),('Static + soft',soft)]
for k,(s,vs) in enumerate(groups):
 x=54+k*239
 for i,v in enumerate(vs):
  y=360-(v-1)*4200
  assert 96<y<318
  color=['#234868','#227876','#995012'][i]
  print(f'<rect x="{x+i*66}" y="{y:.2f}" width="55" height="{360-y:.2f}" fill="{color}"/>')
  label(x+i*66+28,y-9,'%.2f%%'%(int((v-1)*10000)/100),14,'text-anchor="middle"')
  label(x+i*66+28,384,[384,512,768][i],14,'text-anchor="middle"')
 label(x+94,417,s,17,'text-anchor="middle" font-weight="bold"')
print('<path stroke="#ba3152" stroke-dasharray="6 3" stroke-width="2" d="M10 318 H985"/>')
label(10,311,'1%',14)
print('</g></svg>')
