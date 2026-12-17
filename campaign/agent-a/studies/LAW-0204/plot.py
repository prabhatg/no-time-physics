"""Exact-score inputs, rounded for display."""
from gravity import A,pair,M
from math import log10
import csv
def text(x,y,s,size=16,color='#18334a',anchor='start',weight=400):
 print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
def line(x,y,u,v,c='#dce5e9',w=1):
 print(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
def curve(pts,c):
 print('<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)+f'" fill="none" stroke="{c}" stroke-width="3.5"/>')
def dot(x,y,c):
 print(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
navy='#173750';teal='#00786f';rust='#bb4c28'
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 475" font-family="DejaVu Sans, sans-serif"><rect width="1240" height="475" fill="#fafcfb"/>')
text(30,40,'LAW-0204    •    Three tests of a shared spacetime response',26,navy,weight=700)
line(30,58,1200,58)
for i,(head,sub) in enumerate([('Gravity','Best paired shear error (%)'),('Moving neutral pair','Shallow gap excess (%)'),('Clock and ruler','Hits out of 256 attempts')]):
 x=35+410*i
 text(x,98,head,22,weight=700);text(x,125,sub,16)
for x in (412,822):line(x,85,x,445)
gx=lambda k:85+300*k/.8
gy=lambda err:366-212*err/5
for j in [0,1,2,3,4,5]:
 y=gy(j)
 line(85,y,385,y,teal if j==1 else '#dce5e9')
 text(73,y+5,j,14,anchor='end')
for j in range(5):text(gx(.2*j),389,f'{.2*j:g}',14,anchor='middle')
curve([(gx(j/100),gy(float(20*pair(M*j/100)))) for j in range(1,80)],navy)
dot(gx(.5260115),gy(1),rust);text(222,298,'0.526',16,rust,'end',700)
text(236,430,'Lower wave k / Mₚ',16,navy,'middle')
data=list(csv.DictReader(open('wave/pair.csv')))
for j in range(0,8):
 y=366-28*j
 line(492,y,780,y,teal if j==1 else '#dce5e9')
 text(480,y+5,j,14,anchor='end')
for p in [1,2,3]:text(405+115*p,389,p,14,anchor='middle')
for name,c,legend,x in [('pole',navy,'Local',490),('joint',rust,'BD, L = 0.5',604)]:
 pts=[(405+115*int(r['P']),366-28*(int(r['S0'])/1e9-1)*100) for r in data if r['n']=='10' and r['m100']=='199' and r['rule']==name and float(r['L'])<=.5]
 curve(pts,c)
 for p,q in pts:dot(p,q,c)
 line(x,147,x+20,147,c,4);text(x+26,152,legend,14,c)
text(632,430,'Momentum P, exchange only',16,navy,'middle')
rows=[x.split() for x in open('order/summary.log') if x.startswith(('fixed 256','poisson 256'))]
for i,(c,legend,x) in enumerate([(navy,'Fixed',855),(rust,'Poisson',973)]):
 line(x,158,x+20,158,c,6);text(x+26,163,legend,14,c)
 for j,k in enumerate([4,6,8,10]):
  y=203+53*j+i*16
  if i==0:text(853,y+11,['Count time','Chain time','Spatial','Both¹'][j],15)
  u=int(rows[i][k]);line(960,y,960+2.2*u,y,c,10);text(967+2.2*u,y+4,u,13,c)
text(850,430,'¹ Chain time and spatial distance',15)
print('</svg>')
