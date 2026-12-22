import numpy as np
out=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="414" viewBox="0 0 900 414" role="img"><title>Testing equal mixing directions and a lepton reflection</title><rect width="900" height="414" fill="#f8fafc"/><g font-family="DejaVu Sans, sans-serif" fill="#102b44">']
def t(x,y,label,size=15,bold='normal',color='#102b44',anc='start'):
 out.append(f'<text x="{x}" y="{y}" font-weight="{bold}" fill="{color}" text-anchor="{anc}" font-size="{size}">{label}</text>')
def line(x,y,X,Y,col='#9eacba',w=1):
 out.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{col}" stroke-width="{w}"/>')
t(26,36,'Two tests of the same family exchange',24,'bold')
t(26,65,'The mass bound depends on matching scale. The phase test depends on ordering and atmospheric inputs.',14)
line(26,84,874,84);line(454,105,454,355)
t(26,120,'Minimum muon share',18,'bold')
t(26,146,'Rigorous lower bound over the input box',13)
t(476,120,'Lepton reflection at 270°',18,'bold')
t(476,146,'NuFIT 7.0 joint Δχ² relative to each ordering',13)
z=[float(l.split()[-2]) for l in open('spectrum.log') if l.startswith('mu fraction') and l.split()[-3]=='5']
q=[float(l.split()[7]) for l in open('grid.txt').readlines()[1:5]]
for i in range(4):
 y=190+i*42
 for x,v,label,w,lim in [(26,z[[1,0,2,3][i]],['10⁷ GeV','Benchmark','10⁹ GeV','10¹² GeV'][i],310,.50),(476,q[i],['NO · IC23','IO · IC23','NO · tables','IO · tables'][i],35,5.991)]:
  t(x,y+5,label,14)
  color='#ae4328' if v>lim else '#007470'
  line(x+106,y,x+106+v*w,y,color,14)
  t(x+114+(lim if v<lim and (lim-v)*w<55 else v)*w,y+5,(f'{100*v:.2f}%' if x==26 else f'{v:.3f}'),14,'bold',color)
for x in [132+155,582+5.991*35]:line(x,162,x,340,'#152e48',2)
t(26,366,'Line = 50% ceiling for circular mixing',14,'bold')
t(476,366,'Line = 5.991 nominal two-parameter contour',14,'bold')
t(26,397,'LAW-0417   /   A bar below its line leaves this particular test open. Neither test establishes emergence.',13)
open('tests.svg','w').write(''.join(out)+'</g></svg>\n')
