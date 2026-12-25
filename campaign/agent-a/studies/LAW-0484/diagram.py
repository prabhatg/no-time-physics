"""Deterministic plot of the two model tests."""
import math as m
from xml.etree import ElementTree as E
from scipy.stats import binom
root=E.Element("svg",xmlns="http://www.w3.org/2000/svg",width="1100",height="460",viewBox="0 0 1100 460")
def add(tag,**kw):
    return E.SubElement(root,tag,{k:str(v) for k,v in kw.items()})
def say(x,y,s,size=15,c="#142f42",align="start",bold=False):
    add("text",x=x,y=y,fill=c,style=f'font: {"bold" if bold else "normal"} {size}px sans-serif;text-anchor:{align}').text=str(s)
def poly(points,c,w=1):
    add("polyline",points=" ".join(f"{x:.2f},{y:.2f}" for x,y in points),stroke=c,fill="none",style=f"stroke-width:{w}px")
blue,red,grid="#007268","#b33c23","#d3dfe5"
add("rect",x=0,y=0,width=1100,height=460,fill="white")
say(32,37,"01   What remains after a loop?",21,bold=True)
say(32,66,"Normalized signal for a Gaussian packet")
say(574,37,"02   A whole collision pulse",21,bold=True)
say(574,66,"Probability of each score in 64 independent trials")
for l in range(6):
    y=355-48*l
    for x in (76,616):
        poly([(x,y),(x+420,y)],grid)
    say(65,y+5,f"{l/5:.1f}",14,align="end")
    say(605,y+5,f"{3*l}%",14,align="end")
for l in range(6):
    say(76+84*l,379,str(l),14,align="middle")
for l in range(20,61,10):
    say(616+(l-20)*10,379,str(l),14,align="middle")
for k,col in [(1,blue),(2,red)]:
    poly([(76+2.1*i,355-240*m.exp(-k*(i/40)**2/8)) for i in range(201)],col,3)
say(304,209,"Visibility",16,blue,bold=True)
say(122,297,"Contact rate",16,red,bold=True)
say(288,409,"Absolute area divided by ℓ²",16,align="middle")
for p,col in [(11/21,red),(.8,blue)]:
    poly([(616+(i-20)*10,355-1600*binom.pmf(i,64,p)) for i in range(20,63)],col,3)
poly([(851,107),(851,355)],"#34495d",1.5)
say(858,99,"Reject at 44",14,bold=True)
say(630,158,"Frozen cap",15,red,bold=True)
say(630,179,"11/21",15,red)
say(966,137,"0.80",15,blue,bold=True)
say(826,409,"Correct target outputs",16,align="middle")
say(550,442,"Predictions for proposed tests. Both panels require independent calibration. No laboratory counts are shown.",14,align="middle")
E.ElementTree(root).write("collision.svg",encoding="utf-8")
