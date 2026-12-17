import numpy as np
held=np.loadtxt('held.log')[:8]
print('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="482"><rect width="960" height="482" fill="#f6f7f4"/><g font-family="Arial,sans-serif" fill="#183249">')
def label(x,y,t,size=14,a='start'):
 print(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{size}">{t}</text>')
def line(x,y,X,Y,c='#ced7dc',w=1):
 print(f'<path d="M{x},{y}L{X},{Y}" stroke="{c}" stroke-width="{w}"/>')
label(40,40,'The first return disrupts uniform motion before it heats the bath',25)
label(40,76,'Time to 25% field dispersion',19)
label(40,100,'Eight held-out initial fields · time in inverse inflaton masses')
label(530,76,'Remaining vacuum-like stress',19)
label(530,100,'Trace divided by plateau energy · radiation is near zero')
for t in range(230,256,5):
 x=96+13*(t-228);line(x,122,x,390);label(x,410,t,13,'middle')
for j,row in enumerate(held):
 y=137+34*j;label(42,y+5,int(row[4]))
 a,b=[96+13*(t-228) for t in row[9:11]]
 line(a,y,b,y,'#314c63',2)
 print(f'<circle cx="{a}" cy="{y}" r="5" fill="#1868ac"/><circle cx="{b}" cy="{y}" r="7" stroke="#bf5619" stroke-width="2" fill="none"/>')
label(36,451,'Blue dot = 3D evolution     Orange ring = analytic prediction')
for j in range(-2,5):
 y=382-42*(j+2);line(560,y,922,y);label(550,y+4,j,13,'end')
for t in [0,30,60,90,120,150]:
 x=560+2.13*(t+20);label(x,410,t,13,'middle')
for file,i,c in [('path',9,'#1868ac'),('rapid',0,'#bf5619')]:
 a=np.genfromtxt(file+'.csv',names=True,delimiter=',').view(np.recarray)
 a=a[(a.id==i)&(a.t>=-20)&(a.t<=150)]
 vals=4*a.U-2*a.K+2*a.D
 pts=' '.join('%.2f,%.2f'%(560+2.13*(t+20),382-42*(v+2)) for t,v in zip(a.t,vals))
 print(f'<polyline points="{pts}" stroke="{c}" fill="none" stroke-width="2.6"/>')
label(700,152,'Calibrated decay',15)
label(700,276,'Strong friction rival',15)
label(530,451,'Time relative to the conservative outer turn')
print('</g></svg>')
