from pathlib import Path
import re
def values(line):
 return [float(a) for a in re.findall(r'\[([\d.]+) \+/-',line)]
lines=Path('spin/rates.log').read_text().splitlines()
a,b,c,d=values(next(x for x in lines if x.startswith('5 62 0 ')))
e=values(next(x for x in lines if x.startswith('taper 4 ')))[1]
print('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="400" viewBox="0 0 960 400" font-family="DejaVu Sans, sans-serif"><title>Critical strength in five instantaneous equations</title><rect width="960" height="400" fill="#f4f7fb"/>')
def text(x,y,s,size=17,w=400,col='#182d45'):
 print(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{col}">{s}</text>')
text(28,42,'Same photon spectrum, different stability decisions',25,700)
text(28,75,'Interaction strength divided by the critical value at unlimited momentum',18)
text(322,112,'Bounded',16,600,'#026958')
text(613,112,'Unbounded',16,600,'#a23a20')
for i,(s,v) in enumerate([('Spinless point density',a),('Dirac density only',b),('Dirac with transverse current',c),('Dirac with full spatial current',d),('Dirac transverse, taper 4',e)]):
 y=143+43*i
 text(28,y+6,s)
 col='#026958' if v<=1 else '#a23a20'
 print(f'<rect x="312" y="{y-8}" width="{245*v:.2f}" height="16" rx="2" fill="{col}"/>')
 text(823,y+6,f'{v:.6f}',17,600,col)
print('<path d="M557 100 V344" stroke="#14283b" stroke-width="2" stroke-dasharray="4 4"/>')
text(532,94,'1.0',14,700)
text(28,374,'The last three rows agree on elastic tree scattering. The bound depends on their extension away from it.',16)
print('</svg>')
