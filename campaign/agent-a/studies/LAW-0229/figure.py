from math import log10
rows=[list(map(float,x.split())) for x in open('coherence.log').readlines()[1:5]]
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 425" font-family="sans-serif" fill="#152e46"><rect width="780" height="425" fill="#fff"/>')
def label(x,y,t,size=14,a='start',c='#152e46'):
    print(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{size}" fill="{c}">{t}</text>')
def line(x,y,u,v,c='#dce4ec',w=1,d=0):
    print(f'<path d="M{x},{y}L{u},{v}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d}"/>')
label(25,34,'What a hidden gravitational pole would change',23)
label(25,61,'Predicted coherence deficit (%) for an extra 1% of the fitted pole residue')
for v in range(8):
    y=352-34*v
    line(68,y,742,y)
    label(56,y+5,str(v/2),a='end')
for j,x in enumerate(rows):label(83+209*j,377,str(x[0]),a='middle')
label(390,409,'Euclidean momentum squared q (log scale)',a='middle')
for i,c,t in [(1,'#005c77','h = 4'),(2,'#ab4308','h = 50')]:
    label(75+105*(i-1),91,t,15,c=c)
    for k in [0,2]:
        p=None
        for j,r in enumerate(rows):
            x,y=83+209*j,round(352-6800*r[i+k],3)
            if p:line(*p,x,y,c,2.6,6 if k else 0)
            print(f'<circle cx="{x}" cy="{y}" r="4" fill="{c if not k else "white"}" stroke="{c}" stroke-width="2"/>')
            p=x,y
for x,t,d in [(380,'One visible pole',0),(570,'Five masses',6)]:
    line(x,86,x+35,86,'#40556b',2.5,d)
    label(x+42,91,t)
print('</svg>')
