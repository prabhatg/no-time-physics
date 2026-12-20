"""Stable SVG from the archived count and response logs."""
from pathlib import Path
import csv
raw=list(csv.DictReader(open('order.csv')))
s=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="540" viewBox="0 0 960 540" font-family="DejaVu Sans,sans-serif"><rect width="960" height="540" fill="#f8fafc"/>']
def rect(x,y,w,h,c):s.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{c}" rx="2"/>')
def txt(x,y,t,size=16,c='#142d44'):s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}">{t}</text>')
txt(34,46,'LAW-0350    One extra order statistic separates the branches',24)
txt(34,82,'Share of comparable pairs in a 1,024-event diamond     •     512 trials per branch',17)
C=['#08776b','#ad472e']
for j in [0,1]:
    v=[2*int(r['comparable'])/(1024*1023) for r in raw if r['branch']==str(j) and r['n']=='1024']
    counts=[sum((i+80)/1000<=x<(i+81)/1000 for x in v) for i in range(80)]
    assert sum(counts)==len(v)
    for i,a in enumerate(counts):rect(49+i*10.5+5*j,292-4*a,5,4*a,C[j])
    txt(58+525*j,119,['Lower curvature   •   94.1% correct','Higher curvature   •   93.8% correct'][j],16,C[j])
rect(49+10.5*32.044,132,1.5,160,'#293852')
txt(401,155,'cut 11.20%',14)
for n in range(8,17):txt(37+(n-8)*105,316,str(n)+'%',14)
rect(49,292,840,1,'#78889a')
txt(34,362,'Scalar excitation / de-excitation for the same two branches, gap 0.2',18)
for j in [0,1]:
    lines=[a.split() for a in Path('response.log').read_text().splitlines() if a.startswith(str(j)+' ')]
    for i,l in enumerate(lines):
        x=48+224*i
        if not j:txt(x,400,'Width '+l[1],15)
        w=float(l[2])
        rect(x,417+28*j,230*w,14,C[j])
        txt(x+6+int(230*w),430+28*j,f'{w:.4f}',14,C[j])
txt(34,506,'Synthetic order samples and ideal Gaussian responses. Clock, gain and state assumptions matter.',15)
Path('separation.svg').write_text(''.join(s)+'</svg>\n')
