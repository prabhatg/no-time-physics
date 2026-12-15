import sys,numpy as np
x=np.loadtxt(sys.argv[1]).reshape(18,320,-1)
print('<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="410" viewBox="0 0 1000 410" role="img" aria-labelledby="t"><title id="t">Dependence of observed plaquette on initial conditions at L=8</title><rect width="1000" height="410" fill="#f7f8fb"/>')
def label(x,y,t,size=15,col='#173452',anchor='start'):
 print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" font-family="DejaVu Sans,sans-serif" text-anchor="{anchor}">{t}</text>')
label(24,36,'Improved compact action   /   8³ × 12   /   mean plaquette',21)
for i,(color,name) in enumerate([('#00685d','Flat start'),('#b14810','Random start')]):
 label(25+140*i,68,name,16,color)
label(970,68,'Each point averages eight trajectories',15,anchor='end')
Y=lambda v:round(335-(v-.7)*750,3)
for j in range(3):
 l=85+312*j
 X=lambda k:round(l+255*k/39,3)
 label(l+130,103,'β = '+str(2<<j),16,anchor='middle')
 for u in [.7,.8,.9,1.0]:
  print(f'<path d="M{l} {Y(u)}h255" stroke="#cbd3da"/>')
  label(l-10,Y(u)+4,f'{u:.1f}',13,anchor='end')
 for k in (0,19.5,39):label(X(k),357,str(round(4+8*k)),13,anchor='middle')
 for i,c in enumerate(['#00685d','#b14810']):
  v=x[12+j*2+i,:,10].reshape(40,8).mean(1)
  p=' '.join(f'{X(k)},{Y(y)}' for k,y in enumerate(v))
  print(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="2.3"/>')
label(500,389,'Trajectory after warmup',16,anchor='middle')
print('</svg>')
