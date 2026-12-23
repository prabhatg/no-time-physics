import math
F=['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="435" viewBox="0 0 1060 435" role="img" aria-label="Two channel definitions predict different peaks. A separate two-pulse experiment reveals a bypass."><rect width="1060" height="435" fill="#f7fafc"/>']
ink='#102942';teal='#087467';blue='#4355aa'
def line(x,y,z,w,color='#d0dce6'):
 F.append(f'<path d="M{x} {y} L{z} {w}" stroke="{color}" stroke-width="1.4"/>')
def txt(x,y,t,size=16,color=ink,weight=400,side='start'):
 F.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" font-family="DejaVu Sans, sans-serif" text-anchor="{side}">{t}</text>')
txt(28,39,'1   Which modes count as active?',23,weight=700)
txt(594,39,'2   Does a bypass remain?',23,weight=700)
txt(28,69,'Eight modes  /  Same endpoint records',17)
txt(594,69,'Six modes  /  Detection at the receiver',17)
line(565,22,565,412)
for j in range(4):
 y=350-j*70
 line(73,y,525,y)
 txt(64,y+5,str(j*20)+'%',15,side='end')
for j in range(5): txt(73+113*j,378,['0','¼','½','¾','1'][j],16,side='middle')
for k,c in enumerate([teal,blue]):
 path=[]
 for i in range(501):
  x=math.sin(math.pi*i/1000)**2
  p=[7*x*(1-x)**5*(1+2*x),35*x**3*(1-x)**3][k]
  path.append('%.2f,%.2f'%(73+452*i/500,350-350*p))
 F.append(f'<polyline points="{" ".join(path)}" fill="none" stroke="{c}" stroke-width="4"/>')
txt(74,104,'Modes 1–2  ·  64.3%',16,teal,700)
txt(294,137,'Modes 3–4  ·  54.7%',16,blue,700)
txt(294,412,'Fraction of the transfer time',16,side='middle')
for y,t in [(108,'No intervention at full transfer'),(243,'After two local phase flips')]:
 txt(594,y,t,17,weight=700)
for y,t,p,c in [(123,'Bypass',1,teal),(168,'Cut',1,blue),(258,'Bypass',.86289,teal),(303,'Cut',.00725361,blue)]:
 txt(594,y+22,t,16)
 F.append(f'<rect x="677" y="{y}" width="254" height="30" fill="#e0e7ed"/><rect x="677" y="{y}" width="{254*p}" height="30" fill="{c}"/>')
 txt(1021,y+22,'100%' if p==1 else f'{100*p:.2f}%',17,c,700,'end')
txt(594,383,'Ideal models. Separate experimental designs.',16)
txt(594,409,'No laboratory counts.',16)
open('channel.svg','w').write('\n'.join(F+['</svg>'])+'\n')
