from math import log10
from flint import arb as A
from scale import loss
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 420" role="img" aria-label="Density required for the high momentum coefficient. Logarithmic axes.">')
print('<rect width="800" height="420" fill="#fafcff"/><g font-family="Arial,sans-serif" fill="#173650">')
def label(x,y,s,sz=14,align='start'):
 print(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{sz}">{s}</text>')
label(37,36,'The cost of recovering the gravity coefficient',24)
label(37,63,'Positive local weights   /   band ratio 2   /   high-momentum limit',16)
def pos(x,y):return round(110+99*(x-1),2),round(330-82*(y+1),2)
for j in [-1,0,1,2]:
 y=pos(0,j)[1]
 print(f'<path d="M105 {y} H710" stroke="#d4dfe7"/>')
 label(93,y+4,str(10**j)+'%',14,'end')
for x in range(1,8):
 label(pos(x,0)[0],357,'10'+str(x).translate(str.maketrans('1234567','¹²³⁴⁵⁶⁷')),14,'middle')
label(405,393,'Event density / Q²',16,'middle')
def point(x):
 d=float(loss((16/A(str(10**x))).sqrt()))
 return pos(x,log10(100*d))
coords=[point(1+j/16) for j in range(97)]
print('<polyline fill="none" stroke="#046e78" stroke-width="3" points="'+' '.join(f'{x},{y}' for x,y in coords)+'"/>')
for n,t in [(139.106,'139'),(21162.805,'21,163'),(2263488.66,'2,263,489')]:
 x,y=point(log10(n))
 print(f'<circle cx="{x}" cy="{y}" r="5" fill="#bd5019"/>')
 label(x+13,y-8,t,16)
print('</g></svg>')
