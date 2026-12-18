import numpy as np
s=np.loadtxt('loop.log',skiprows=1)
d=np.loadtxt([x for x in open('timekernel.log') if x[0].isdigit()])
print('''<svg xmlns="http://www.w3.org/2000/svg" width="870" height="420" viewBox="0 0 870 420">
<rect width="870" height="420" fill="#fbfaf7"/>
<g font-family="DejaVu Sans,sans-serif" font-size="14" fill="#1c3347">
<text x="35" y="39" font-size="23" font-weight="bold">Breaking the pairing splits the two responses</text>
<text x="35" y="68">One walk species on 48³ sites. Each pair uses the same probe and normalization.</text>
<rect x="293" y="93" width="20" height="12" fill="#16678d"/><text x="320" y="105">Spatial gradient</text>
<rect x="503" y="93" width="20" height="12" fill="#be582d"/><text x="530" y="105">Time derivative</text>''')
for j in range(-3,4):
    x=474+94*j
    print(f'<path d="M{x} 122V366" stroke="{("#354c5b" if j==0 else "#d9e0e3")}"/><text x="{x}" y="390" text-anchor="middle">{j*.04:.2f}</text>')
for j,(e,name) in enumerate([(-.04,"−.04"),(0,"0"),(.04,"+.04")]):
    for a,tag in enumerate(["Link","Shear"]):
        y=134+84*j+35*a
        print(f'<text x="25" y="{y+9}">{tag}</text><text x="95" y="{y+9}">ε = {name}</text>')
        idx=(s[:,0]==48)&(s[:,1]==e)&(s[:,2]==a)
        for k,n in enumerate([s[idx,7][0],d[idx,4][0]]):
            w=2350*n
            text=474+w+(6 if n>=0 else -6)
            print(f'<rect x="{474+min(0,w):.3f}" y="{y-8+k*14}" width="{abs(w):.3f}" height="11" fill="{("#16678d" if k==0 else "#be582d")}"/><text x="{text:.3f}" y="{y+2+k*14}" font-size="12" text-anchor="{("start" if n>=0 else "end")}">{n:.3f}</text>')
print('</g></svg>')
