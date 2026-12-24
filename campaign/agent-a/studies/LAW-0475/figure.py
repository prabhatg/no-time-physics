"""Compare exact model predictions. No data."""
from pathlib import Path
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 385" font-family="DejaVu Sans,sans-serif" fill="#142c41"><rect width="980" height="385" rx="14" fill="#f7f9fb"/>']
def label(x,y,t,h=13,c="#142c41",a="start",w=400):
    o.append(f'<text x="{x}" y="{y}" font-size="{h}" text-anchor="{a}" fill="{c}" font-weight="{w}">{t}</text>')
def bar(x,y,w,h,c):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="2"/>')
green="#00796b";red="#bd572a"
for off,title,subtitle,A,B in [(0,"All settings","Both sources give the same count distribution.",[50,30,15,5],[50,30,15,5]),(488,"Three uniform words","Each slot independently receives 000 or 111.",[0,60,0,40],[30,30,0,40])]:
    label(off+26,36,title,20,w=650)
    label(off+26,60,subtitle,14)
    for j in [0,20,40,60]:
        y=280-3*j
        bar(off+63,y,392,1,'#d6dfe5')
        label(off+55,y+4,str(j)+'%',12,'#526479','end')
    for i,(a,b) in enumerate(zip(A,B)):
        c=off+113+97*i
        for p,x,col in [(a,c-17,green),(b,c+17,red)]:
            if p:bar(x-15,280-3*p,30,3*p,col)
            label(x,272-3*p,str(p),13,col,'middle',600)
        label(c,302,str(i),14,a="middle")
    label(off+255,324,"Number of empty slots",14,a="middle")
for x,c,t in [(164,green,"Every optimal source"),(482,red,"Matched ordered control")]:
    bar(x,350,15,15,c)
    label(x+25,363,t,15)
Path("noise.svg").write_text('\n'.join(o+['</svg>'])+'\n')
