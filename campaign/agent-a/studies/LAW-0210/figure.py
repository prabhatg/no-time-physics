from pathlib import Path
import re
def nums(line):
 return [float(x) for x in re.findall(r'\[([.\d]+) \+/-',line)]
data=Path('model.log').read_text().splitlines()
s,r,g,c=nums(data[3])
v=[nums(data[i*5+2])[1] for i in [0,4,1,2]]
print('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="572" viewBox="0 0 960 572" font-family="DejaVu Sans, sans-serif"><title>Two scale tests and four collapse margins</title><rect width="960" height="572" fill="#f7f9fb"/>')
def text(x,y,t,size=17,w=400,col='#152d44'):
 print(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{col}">{t}</text>')
def box(x,y,w,h,c):
 print(f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="{h}" fill="{c}"/>')
def dot(x,y,c):
 print(f'<circle cx="{x:.2f}" cy="{y}" r="6" fill="{c}"/>')
red='#a43b23'
teal='#006960'
blue='#36578b'
text(30,39,'One spectrum, two independent tests',26,700)
text(30,77,'Momentum in Planck units',19,700)
def pos(x):return 249+2700*(x-.1)
for x in [g,c]:
 box(pos(.99*x),90,pos(1.01*x)-pos(.99*x),145,'#d1dbe7')
for i,(label,x) in enumerate(zip(['Paired gravity','Causal conversion','Inverse rms radius','Source slope'],[g,c,r,s])):
 y=110+37*i
 text(30,y+6,label)
 box(249,y-1,535,2,'#dce4e9')
 dot(pos(x),y,[blue,blue,teal,red][i])
 text(805,y+6,f'{x:.6f}',17,600)
text(30,264,'Shading shows the separate 1% target bands. Only the secondary radius is close to gravity.',16)
box(30,283,896,1,'#c7d0da')
text(30,318,'Distance from the spinless collapse threshold in parts per million',19,700)
text(30,345,'A negative value is subcritical. The measured soft charge and stress budget are held fixed.',16)
def place(x):return 357+x*.18
box(357,363,2,151,'#152d44')
for i,(label,u) in enumerate(zip(['Five groups, matched','Move one neutralization','Five groups, no matching','Six groups, matched'],v)):
 p=(u-1)*1e6
 y=382+38*i
 col=teal if p<0 else red
 text(30,y+6,label)
 box(min(357,place(p)),y-2,abs(.18*p),4,col)
 dot(place(p),y,col)
 text(805,y+6,f'{p:+,.2f}',17,600,col)
text(30,550,'LAW-0210    /    Conditional calculations for a projected source    /    No spin or pair channels',15,500,blue)
print('</svg>')
