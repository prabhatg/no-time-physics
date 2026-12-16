from math import sqrt
import re
pairs=[]
for line in open('pair.log'):
    if line.startswith('base sign'):pairs.append(float(re.findall(r'\[([0-9.]+) ',line)[0]))
rows=[('Expanding, one tip',*sorted(pairs[2:])),('One tip',*sorted(pairs[:2])),('Both tips',.1,sqrt(.05))]
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 395"><rect width="920" height="395" fill="#f5f8f9"/>')
def label(x,y,v,size=15,w=400,anchor='start'):
    print(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" fill="#173247" font-size="{size}" font-weight="{w}" text-anchor="{anchor}">{v}</text>')
def x(t):return 218+635*t
label(26,38,'Matched order averages can hide different wave amplitudes',23,700)
label(26,69,'Each row matches total count, mean links at the indicated tips and pair probability.',17)
for t in [i/5 for i in range(6)]:
    label(x(t),111,f'{t:.1f}',15,400,'middle')
    print(f'<path d="M{x(t)} 123v188" stroke="#b9c6c9" stroke-dasharray="4,4"/>')
for i,(title,a,b) in enumerate(rows):
    y=158+65*i
    label(26,y+6,title,16,600)
    print(f'<path d="M{x(a)} {y}H{x(b)}" stroke="#4f7487" stroke-width="3"/>')
    for j,t in enumerate([a,b]):
        color=['#c25422','#00736b'][j]
        print(f'<circle cx="{x(t)}" cy="{y}" r="7" fill="{color}"/>')
        label(x(t)+(12 if j else -12),y+5,format(t,'.4f'),15,600,'start' if j else 'end')
label(26,346,'A is the bare direct-sheet amplitude divided by the conformal prediction. The desired value is 1.',16)
label(26,374,'The two-tip pair requires corrections differing by a factor of √5. All three pairs pass null focusing.',15)
print('</svg>')
