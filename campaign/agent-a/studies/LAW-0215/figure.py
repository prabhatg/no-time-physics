from math import log10
import re
data=[(float(q),float(x)) for q,x in re.findall(r'Q=(\S+) F Xg Xn fractional error .*?\] \[.*?\] \[.*?\] \[(\S+)',open('paths.log').read())[:12]]
assert len(data)==12
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 430" role="img" aria-label="Signed layers reduce the excess at six spacelike momenta.">')
print('<rect width="820" height="430" fill="#fbfcfd"/><g font-family="Arial,sans-serif" fill="#18344c">')
def label(x,y,s,size=14,anchor='start'):
 print(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{s}</text>')
label(36,36,'Excess over the matter response',24)
label(36,62,'Percent at fixed density 4.67329  ·  logarithmic axes  ·  six sampled momenta',16)
def pos(q,x):return round(102+151*(log10(q)+3),2),round(328-33*(log10(x*100)+5),2)
for j in range(-5,3):
 y=pos(1,10**(j-2))[1]
 print(f'<path d="M98 {y}H760" stroke="#d6dee5"/>')
 label(89,y+5,('%g'%10**j)+'%',13,'end')
for q,_ in data[:6]:label(pos(q,1)[0],353,'%g'%q,14,'middle')
label(762,355,'Q',16)
for i,color,name in [(0,'#a34319','Empty intervals'),(1,'#056f7c','Three signed layers')]:
 coords=[pos(*p) for p in data[6*i:6*i+6]]
 print('<polyline fill="none" stroke="'+color+'" stroke-width="3" points="'+' '.join(f'{x},{y}' for x,y in coords)+'"/>')
 for x,y in coords:print(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')
 print(f'<rect x="{110+300*i}" y="385" width="22" height="7" fill="{color}"/>')
 label(144+300*i,394,name,16)
print('</g></svg>')
