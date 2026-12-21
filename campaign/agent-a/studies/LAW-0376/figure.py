from pathlib import Path
import math,re
a=['<svg xmlns="http://www.w3.org/2000/svg" width="1050" height="550" viewBox="0 0 1050 550"><rect width="1050" height="550" fill="#f6f9fc"/>']
def text(x,y,msg,n=17,w=400,c='#182f48',align="start"):
    a.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{n}" fill="{c}" font-weight="{w}" text-anchor="{align}">{msg}</text>')
def line(x,y,u,v,c='#ccd8e4',w=1):
    a.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
data=Path('transfer.log').read_text().splitlines()
assert '2.5000000000000e-5' in data[1] and '1.5810276679842e-5' in data[1]
blue,orange,grey='#126567','#b54b22','#4b6072'
text(50,51,'Same equilibrium noise, different voltage pulses',30,700)
text(50,86,'Four-node design   /   1 pC input   /   100 µs exponential weighting   /   model predictions',18,400,grey)
text(50,142,'Endpoint correlation',19,700)
text(50,193,'0.246154',38,700,blue)
text(50,230,'Both networks have the same',17)
text(50,256,'static voltage distribution.',17)
text(50,311,'Grounded resistors',18,700)
text(50,344,'Uniform      100 kΩ at all nodes',16,400,blue)
text(50,374,'Altered        50 kΩ at inner nodes',16,400,orange)
line(370,125,370,450)
text(409,142,'Weighted voltage at the fourth node  (µV)',19,700)
def proj(v):return 430+v*18
for j in range(0,31,5):
    X=proj(j);line(X,182,X,418)
    text(X,446,str(j),16,400,grey,'middle')
for y,val,c,txt in [(227,25,blue,'25.00'),(317,15.81028,orange,'15.81')]:
    line(430,y,proj(val),y,c,29)
    text(proj(val)+12,y+7,txt,19,700,c)
text(430,382,'Uniform prediction with ±0.012 correlation guard',15,400,grey)
lo,hi=proj(.06216643767*65/189*1000),proj(.07967442772*65/189*1000)
line(lo,404,hi,404,blue,4)
for x in [lo,hi]:line(x,396,x,412,blue,3)
line(50,473,995,473)
text(50,513,'The guard covers sampling uncertainty at the ideal center. Loss, charge and readout need separate checks.',16,400,grey)
Path('results.svg').write_text('\n'.join(a+['</svg>'])+'\n')
