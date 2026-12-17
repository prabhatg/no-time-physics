import numpy as np
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 458" role="img"><title>Pressure from the full scalar field versus one-point approximations</title><rect width="960" height="458" fill="white"/><g font-family="sans-serif" fill="#173144">')
def label(x,y,t,s=14,c='#173144',anchor='start'):
 print(f'<text x="{x}" y="{y}" fill="{c}" font-size="{s}" text-anchor="{anchor}">{t}</text>')
def line(points,c,w=1):
 print('<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in points)+f'" fill="none" stroke="{c}" stroke-width="{w}"/>')
teal,orange,blue,grey='#007565','#b34515','#44579b','#dae0e4'
label(28,32,'When the spatial arrangement matters',23)
a=np.loadtxt('tent.log',skiprows=1);b=np.loadtxt('closure.log',skiprows=1)
for panel in range(2):
 x=70+475*panel
 label(x,67,['Held periodic planes, 384²','Forward test, seed 260'][panel],17)
 label(x,91,'Weighted pressure / energy')
 X=lambda t:x+(t-300)*.47
 Y=lambda w:345-(w+1)*180
 for w in [-1,-2/3,-1/3,0,1/3]:
  line([(x,Y(w)),(X(1100),Y(w))],'#6b757b' if w==-1/3 else grey,1.4)
  label(x-10,Y(w)+4,{0:'0',-1:'−1',-1/3:'−⅓',-2/3:'−⅔',1/3:'⅓'}[w],14,anchor='end')
 for t in range(300,1101,200):label(X(t),368,str(t),14,anchor='middle')
 for i,color in ([(22,teal)] if panel else [(4,teal),(6,blue),(8,orange)]):
  line([(X(row[1]),Y(row[8])) for row in a if row[0]==i],color,2.8)
 if panel:
  for mode,c in [(1,blue),(0,orange)]:
   line([(X(r[3]),Y(r[6])) for r in b if r[0]==22 and r[1]==mode],c,2.8)
 for j,c in enumerate([teal,blue,orange]):
  label(x+j*136,400,(['Full field','Fixed slope','Uncoupled'] if panel else ['257','258','259'])[j],15,c)
label(28,438,'Horizontal axis gives the end of each 100-unit window in inverse inflaton masses. The darker rule marks w = −⅓.',15)
print('</g></svg>')
