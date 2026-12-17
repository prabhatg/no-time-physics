from pathlib import Path
rows=[list(map(float,s.split()[1:])) for s in Path('sign.log').read_text().splitlines() if s.startswith('trial 64 ')]
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 420"><rect width="880" height="420" rx="12" fill="#f8fafc"/><g font-family="DejaVu Sans, sans-serif" fill="#153349">')
def text(x,y,s,size=16,anchor='start',color='#153349'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{s}</text>')
text(42,41,'Stable readings can hide a changing reference',26)
text(43,71,'64 occupied levels with spare capacity  /  independent signs at ±π/3',16)
xs=[94+i*127 for i in range(5)]
for i in range(5):
    y=334-i*55
    print(f'<path d="M82 {y}H635" stroke="#cedce5"/>')
    text(68,y+5,f'{i/4:.2f}',14,'end')
for x,row in zip(xs,rows):text(x,360,int(row[1]),15,'middle')
text(351,393,'Number of uses  (selected trials)',16,'middle')
for idx,col,desc,dy in [(2,'#006d77','Correct per sign',0),(7,'#af4519','Return fidelity',-21)]:
    pts=[(x,334-220*r[idx]) for x,r in zip(xs,rows)]
    print('<polyline points="'+' '.join(f'{x},{y:.2f}' for x,y in pts)+f'" fill="none" stroke="{col}" stroke-width="3"/>')
    for x,y in pts:print(f'<circle r="5" cx="{x}" cy="{y:.2f}" fill="{col}"/>')
    text(639,pts[-1][1]+dy,desc,18,'start',col)
    text(639,pts[-1][1]+dy+25,f'{rows[-1][idx]:.6f}',19,'start',col)
print('</g></svg>')
