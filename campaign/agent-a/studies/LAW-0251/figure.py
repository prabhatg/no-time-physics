import numpy as np
z=np.loadtxt('phase.log',skiprows=1)
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 570" font-family="sans-serif" font-size="14" fill="#193448"><title>Abundance in the earlier friction model</title><rect width="880" height="570" fill="#f7fafb"/>')
def text(x,y,t,s=14):
 print(f'<text x="{x}" y="{y}" font-size="{s}">{t}</text>')
text(30,39,'The same abundance appears at several inflation scales',24)
text(30,65,'Cold energy per entropy relative to the target  ·  earlier friction model  ·  central pressure',16)
for i,m in enumerate([4,5,6]):
 a=z[(z[:,0]==m)&(z[:,2]==.2)]
 y=100+i*135
 text(22,y+49,str(m)+' meV',16)
 X=lambda x:115+(x-.044)*36500
 Y=lambda b:y+105-np.log10(1+9*b)*46
 if i==0:
  print(f'<rect x="115" y="{y}" width="{X(.05415)-115}" height="105" fill="#dee5ea"/>')
  text(124,y+17,'Peak below 170 GeV')
 for b in [0,1,10]:
  print(f'<path d="M115,{Y(b)}H845" stroke="{("#c45024" if b==1 else "#cedce2")}" stroke-dasharray="{("5 3" if b==1 else "0")}"/>')
  text(88,Y(b)+4,b)
 points=' '.join('%.2f,%.2f'%(X(x),Y(b)) for x,b in a[:,[1,4]])
 print(f'<polyline fill="none" stroke="#0a6b77" stroke-width="2.1" points="{points}"/>')
 for p,q in zip(a,a[1:]):
  if (p[4]-1)*(q[4]-1)<0 and p[9]>0:
   x=p[1]+(q[1]-p[1])*(1-p[4])/(q[4]-p[4])
   print(f'<circle cx="{X(x)}" cy="{Y(1)}" r="4.2" fill="#c45024"/>')
for x in np.linspace(.044,.064,6):text(X(x)-15,503,'%.3f'%x)
text(393,529,'H inf / m',16)
text(44,555,'Dots mark interpolated matches above 170 GeV. Vertical scale is log(1 + 9 × ratio). No likelihood is implied.')
print('</svg>')
