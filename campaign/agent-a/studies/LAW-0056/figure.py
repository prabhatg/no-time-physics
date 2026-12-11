from pathlib import Path
import csv
ink='#122e42'
teal='#007773'
rust='#ad492c'
grey='#496476'
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 470" width="940" height="470"><rect width="940" height="470" fill="#f7fafb"/><g font-family="DejaVu Sans, sans-serif">']
def text(x,y,t,size=18,color=ink,bold=0):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}">{t}</text>')
def box(x,y,w,c):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="3" fill="{c}"/>')
D={(r['route'],r['clock']):r for r in csv.DictReader(open('distributions.csv')) if r['leg_status']=='delivered'}
text(32,43,'The averages agree. Individual readings spread widely.',28,ink,1)
text(32,82,'Eight-mark route    /    delivered readings    /    10th to 90th percentile with mean',18,grey)
for t in range(0,161,40):
    x=217+t*4
    text(x-7,131,t,16,grey)
    out.append(f'<path d="M{x} 142 V376" stroke="#c6d3da"/>')
for i,(r,k) in enumerate([('eight','A'),('eight','B'),('depleted','A'),('depleted','B')]):
    y=160+52*i+17*(i//2)
    row=D[r,k]
    a,b,m=[float(row[f]) for f in ['q10','q90','mean']]
    col=teal if i<2 else rust
    text(30,y+20,('Ordinary' if i<2 else 'Low fuel')+'    '+k,18,ink,1)
    box(217+4*a,y+6,4*(b-a),col)
    out.append(f'<circle cx="{217+4*m}" cy="{y+21}" r="7" fill="white"/>')
    text(217+4*b+12,y+26,format(m,'.2f'),16,col,1)
text(32,415,'A and B average about 64 turns with ordinary supplies and 34 with low fuel.',19,ink,1)
text(32,448,'Delivery falls from 99.90% to 45.20%. Missing pairs change both averages.',18,grey)
Path('comparison.svg').write_text('\n'.join(out+['</g></svg>'])+'\n')
