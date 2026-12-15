from csv import DictReader
from fractions import Fraction as F
def text(x,y,t,s=14,c='#354960',anchor='start',w=400):
    print(f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" font-weight="{w}" text-anchor="{anchor}">{t}</text>')
print('<svg xmlns="http://www.w3.org/2000/svg" width="930" height="421" viewBox="0 0 930 421" font-family="DejaVu Sans, sans-serif"><rect width="930" height="421" fill="#fbfcfe"/>')
blue='#0b6175';red='#ad372c'
text(24,36,'Which test distinguishes a mobile neutral pair?',24,'#1d334c',w=700)
text(24,63,'Finite disk and recoiling waveguide   /   different models   /   exact comparison bounds')
for x in (18,473):
    print(f'<rect x="{x}" y="82" width="439" height="321" rx="10" fill="white" stroke="#ccd7dd"/>')
text(36,112,'Excluded energies in bare mass units',18,blue,w=700)
text(36,136,'Larger numbers exclude more of the spectrum.',13)
for j,k in enumerate((10,20,40,80)):text(157+76*j,166,'1/'+str(k),14,anchor='middle')
text(37,166,'N     m')
for row in DictReader(open('tight.csv')):
    k,n=int(row['k']),int(row['N'])
    if n>64:continue
    j=(10,20,40,80).index(k)
    y=175+26*(n.bit_length()-1)
    if j==0:text(45,y+17,str(n))
    v=int(row['r1000']);x=157+76*j
    c='#d8efef' if v>=1501 else '#f0f3f7'
    print(f'<rect x="{x-37}" y="{y}" width="74" height="24" fill="{c}"/>')
    text(x,y+17,f'{v/1000:.3f}',14,blue if v>=1501 else '#495c6f','middle',700 if v>=1501 else 400)
text(36,382,'Teal cells rule out a pole at 1.50 M.',14,blue,w=700)
text(492,112,'Gap ratio at momentum 2 M',18,blue,w=700)
text(492,136,'A teal dot means the speed test passed.',13)
for t in [1,2,3]:
    x=601+121*(t-1)
    print(f'<path d="M{x} 173v164" stroke="{red if t==1 else "#becbd4"}" stroke-dasharray="3 3"/>')
    text(x,164,'1 target' if t==1 else str(t),14,red if t==1 else blue,'middle')
for j,(W,h) in enumerate([(8,2),(8,4),(16,2),(16,4)]):
    y=195+40*j
    text(492,y+5,'π/'+str(W//2)+'   1/'+str(h*h//2))
    for d in DictReader(open('recoil/levels.csv')):
        if [d['W'],d['invH'],d['P'],d['rule']]==[str(W),str(h),'2','live']:
            x=601+121*(float(d['ratioLo'])-1)
            z=y+3*(int(d['L'])/16-2.5)
            print(f'<circle cx="{x:.2f}" cy="{z}" r="4.2" fill="{blue if F(d["spreadHi"])<F(1,100) else red}" stroke="white"/>')
text(492,351,'Rows give pitch and static work. Four sizes each.',13)
text(492,382,'All 16 moving gaps miss the target.',14,red,w=700)
print('</svg>')
