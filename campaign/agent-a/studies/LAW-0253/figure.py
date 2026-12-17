import numpy as np,math
g=np.genfromtxt("grid.log",names=True)
t=np.genfromtxt("stress.log",dtype=None,encoding='utf8',names=True)
print('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="448" viewBox="0 0 960 448"><rect width="100%" height="100%" fill="#f7f7f3"/><g font-family="Arial,sans-serif" fill="#152e40">')
def label(x,y,s,size=14,anchor='start'):
 print(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{s}</text>')
label(32,37,'Predicted cold energy per entropy / target',24)
label(32,64,'Homogeneous decay at c = 1. Each point uses the same inflaton and vacuum pole.',16)
def Y(y):return 250-42*math.log10(y)
for i in range(-3,4):
 y=Y(10**i)
 color='#223a47' if i==0 else '#d7dbde'
 print(f'<path stroke="{color}" d="M 90 {y} h 833"/>')
 label(78,y+5,'%g'%10**i,14,'end')
for i,(m,name) in enumerate([(-1,'Low'),(0,'Central'),(1,'High'),(2,'Wide join'),(3,'Ideal gas')]):
 x=180+i*163
 p=t[(t['input']=='base')&(t['mode']==m)]
 for j,(r,color) in enumerate([(1,'#145b98'),(.5,'#ac410d')]):
  z=x-19+38*j
  a=p[p['r']==r]['Y'][0]
  y=Y(a)
  print(f'<path d="M {z} 250 V {y}" stroke="{color}" stroke-width="3"/><circle cx="{z}" cy="{y}" r="6" fill="{color}"/>')
  label(z+(-3 if not j else 3),y+(-12 if a>=1 else 23),'%.4g'%a,13,'end' if not j else 'start')
 label(x,407,name,16,'middle')
label(89,96,'Pressure model',15)
for x,c,l in [(490,'#145b98','Electroweak calibration B*'),(735,'#ac410d','Grid point B*/2')]:
 print(f'<circle cx="{x}" cy="91" r="6" fill="{c}"/>')
 label(x+13,96,l,15)
print('</g></svg>')
