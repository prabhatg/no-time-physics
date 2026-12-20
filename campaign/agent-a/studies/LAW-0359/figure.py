from pathlib import Path
data=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 506" width="940" height="506" font-family="DejaVu Sans, sans-serif" fill="#182d43"><rect width="940" height="506" fill="#f9fbfc"/>']
def txt(x,y,t,size=15,bold=400,anchor='start'):
    data.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{bold}" text-anchor="{anchor}">{t}</text>')
txt(24,37,'Which mixed fractions can the return readings distinguish?',24,700)
txt(24,65,'Same absolute error budget. Each band uses its own synthetic calibration.',16)
def pos(f):return 285+460*f
for j in range(6):
    a=pos(j/5)
    data.append(f'<path d="M{a} 106V424" stroke="#dde5ee"/>')
    txt(a,99,str(20*j)+'%',14,400,'middle')
def row(y,title,l,h,color='#157569'):
    txt(24,y+5,title,15)
    data.append(f'<path d="M{pos(l):.2f} {y}H{pos(h):.2f}" stroke="{color}" stroke-width="13" stroke-linecap="butt"/>')
    txt(768,y+5,'%.2f–%.2f%%'%(100*l,100*h),15,600)
a=Path('prediction.dat').read_text().splitlines()[1].split()
p,q,u,v=map(float,a[2:])
def limits(name):
    r=next(t for t in open('match.log') if t.startswith(name+' 1 '))
    return list(map(float,r.split()[-4:-2]))
txt(24,134,'Three effective channels',16,700)
row(163,'Unitarity alone',u,v,'#65788b');row(198,'Also reciprocal',p,q)
txt(24,248,'Charged-pair loop model',16,700)
row(278,'Original pump',*limits('broad'),'#65788b')
row(316,'Narrow packet only',*limits('widthOnly'),'#65788b')
row(354,'Matched pump and packet',*limits('matched'))
row(392,'Offset by ten half-widths',*limits('detune10'),'#65788b')
x=pos(.76404)
data.append(f'<path d="M{x} 106V432" stroke="#bb482c" stroke-width="2.5" stroke-dasharray="5 4"/>')
txt(x,452,'76.404% benchmark',14,700,'middle')
txt(24,484,'Outer bounds for conversions only. Unobserved loss ≤0.003 per input. Gain ±2%. Additive error ±0.002.',14)
Path('returns.svg').write_text('\n'.join(data+['</svg>'])+'\n')
