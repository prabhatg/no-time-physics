from pathlib import Path
import math
from detector import collision, response, z, F
from scipy.special import kv,roots_legendre
import numpy as np
ink='#182f45'; grey='#536a7b'; red='#a33d19'; blue='#025893'; green='#00745e'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="470" viewBox="0 0 1080 470" font-family="DejaVu Sans, sans-serif"><rect width="1080" height="470" fill="#fafbf9"/>']
def txt(x,y,t,size=14,color=ink,w=400,a='start'):
    s.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{color}" font-size="{size}" font-weight="{w}">{t}</text>')
def line(x,y,u,v,c='#d4dfe5',w=1):
    s.append(f'<path d="M{x:.2f},{y:.2f} L{u:.2f},{v:.2f}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{c}"/>')
txt(30,35,'LAW-0361    /    ONE LAYER RULE, TWO DIFFERENT TESTS',15,grey,700)
txt(30,76,'A second route changes the reading',22,ink,700)
txt(30,103,'Normalized clock and detector correlation at full overlap',15,grey)
txt(563,76,'The high-momentum cost',22,ink,700)
txt(563,103,'Einstein moment accumulated per log interval',15,grey)
line(535,62,535,411)
X=lambda x:342+1160*x
for i in [-.15,-.1,-.05,0,.05,.1]:
    line(X(i),133,X(i),351,ink if i==0 else '#d4dfe5')
    txt(X(i),374,f'{i:g}',13,grey,400,'middle')
for j,(k,label) in enumerate([(0,'Direct'),(1,'Relay +'),(-1,'Relay −')]):
    y=166+74*j
    txt(22,y+4,label,14)
    for t,c,h in [(.25,green,-8),(1,blue,11)]:
        b=(response(t,z,k)/response(t,1,k)).imag
        line(X(0),y+h,X(b),y+h,c,4);dot(X(b),y+h,c)
        txt(X(b),y+h-10 if h<0 else y+h+21,f'{b:+.4f}',14,c,700,'middle')
txt(28,409,'Filter ¼',15,green,700);txt(120,409,'Filter 1',15,blue,700)
u=lambda x:610+104*(x+1)
v=lambda y:350-92*y
for i in [0,.5,1,1.5,2]:
    line(610,v(i),1026,v(i));txt(596,v(i)+5,f'{i:g}',14,grey,400,'end')
for i in [-1,0,1,2,3]:
    txt(u(i),374,str(10.**i).removesuffix('.0'),13,grey,400,'middle')
g,w=roots_legendre(260)
y=np.exp(13*g-9)
wt=13*w*np.pi/12*y**2*np.exp(-np.pi/24*y**2)
a=4/math.sqrt(6)
for j,(name,color) in enumerate([('BD',blue),('Rational',green),('Positive pole',red)]):
    pts=[]
    for p in np.linspace(-1,3,181):
        b=10.**p
        r=[(b*y/2*kv(2,np.sqrt(b*y)))@wt,(1+b/(2*a))**-2,a/(b+a)][j]
        pts.append(f'{u(p):.2f},{v(-b*math.log1p(-r)):.2f}')
    s.append(f'<polyline points="{" ".join(pts)}" stroke="{color}" stroke-width="3" fill="none"/>')
    txt(608+[0,70,192][j],140,name,15,color,700)
txt(610,409,'Squared momentum z in units of 1/L²',15,grey)
txt(30,448,'A nonzero plateau on the right makes the integral diverge. These are theoretical predictions, with no laboratory data.',15,ink)
Path('transport.svg').write_text(''.join(s)+'</svg>'+chr(10))
