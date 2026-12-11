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
text(30,44,'Six possible counts at exactly the same length',29,ink,1)
text(30,78,'9 winding marks    /    0 carriers left    /    18 heat units    /    97 ruler marks',19,grey)
text(30,122,'Bright count',17,ink,1)
text(215,122,'Six occupied sites in order',17,ink,1)
text(677,122,'Dark pairs',17,ink,1)
text(806,122,'Span',17,ink,1)
with open('observations.csv') as f:
    rows={int(r['bright']):r['strip'] for r in csv.DictReader(f) if r['kind']=='neighbour' and r['span']=='97' and r['winding']=='9' and r['X']=='0'}
assert sorted(rows)==list(range(6))
for i in range(6):
    y=140+44*i
    text(66,y+23,i,22,ink,1)
    for j,s in enumerate(rows[i]):
        box(215+70*j,y,64,teal if s=='L' else '#465269')
        text(220+70*j,y+21,'bright' if s=='L' else 'dark',15,'white')
    text(713,y+22,5-i,19)
    text(820,y+22,97,19)
text(30,431,'Each strip has one continuous dark group.',20,ink,1)
text(30,458,'Every additional dark site adds one mark and each dark pair removes one.',18,grey)
Path('comparison.svg').write_text('\n'.join(out+['</g></svg>'])+'\n')
