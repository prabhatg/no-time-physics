from fractions import Fraction as F
rows=[('Scalar',1,1),('Scalar × direction',F(-1,3),F(1,3)),('Plus polarization',F(8,3),F(8,3)),('Cross polarization',F(-4,3),F(4,3))]
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 374" font-family="sans-serif" fill="#17354b"><rect width="860" height="374" fill="#f7fafc"/>')
print('<text x="28" y="36" font-size="21" font-weight="bold">Can a positive pair model match the reflected norms?</text>')
print('<text x="28" y="65" font-size="14">Same scalar calibration. Axial polarization tests at two distinct positive heights.</text>')
for x,s,color in [(30,'Products of edge readings','#ad422b'),(302,'Independent pair states','#00756e')]:
    print(f'<rect x="{x}" y="85" width="15" height="12" fill="{color}"/><text x="{x+22}" y="96" font-size="14">{s}</text>')
for k in range(-2,4):
    x=456+108*k
    col='#536b80' if k==0 else '#d3dfe7'
    print(f'<path d="M{x} 118 V338" stroke="{col}"/><text x="{x}" y="358" font-size="13" text-anchor="middle">{k}</text>')
for i,(name,a,b) in enumerate(rows):
    y=146+54*i
    print(f'<text x="28" y="{y+4}" font-size="15">{name}</text>')
    for v,shift,c in [(a,-9,'#ad422b'),(b,9,'#00756e')]:
        x=int(v*108)
        pos=456+x+(6 if v>0 else -6)
        anchor='start' if v>0 else 'end'
        print(f'<rect x="{456+min(x,0)}" width="{abs(x)}" y="{y+shift-7}" height="14" fill="{c}"/><text x="{pos}" y="{y+shift+5}" text-anchor="{anchor}" font-size="13">{v}</text>')
print('</svg>')
