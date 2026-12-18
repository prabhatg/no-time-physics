a=next(l for l in reversed(open("kernel.log").readlines()) if l.startswith('normalized'))
data=list(map(float,a.split()[2:11]))
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 590" role="img" aria-labelledby="title desc">
<title id="title">Nine responses of the Wilson vacuum</title>
<desc id="desc">Only the first entry matches the coordinate symmetry target after using that entry to normalize it. All five required nulls are positive.</desc>
<rect width="900" height="590" rx="12" fill="#f6f8fb"/>
<g font-family="DejaVu Sans, sans-serif" fill="#142c3e">
<text x="30" y="42" font-size="25" font-weight="bold">Can the vacuum generate a spin-two kinetic term?</text>
<text x="30" y="73" font-size="16">Response per squared wave number and tensor norm, in lattice units</text>
<rect x="32" y="94" width="18" height="12" fill="#146b75"/>
<text x="60" y="106" font-size="15">Wilson determinant</text>
<path d="M277 90v20" stroke="#ad4618" stroke-width="4"/>
<text x="289" y="106" font-size="15">Fierz–Pauli target calibrated on the first reading</text>''')
for i,x in enumerate([0,.005,.01,.015,.02]):
    p=240+x*24000
    print(f'<path d="M{p} 131v371" stroke="#ccdae2"/><text x="{p}" y="524" font-size="14" text-anchor="middle">{x:.3f}</text>')
for i,(x,name) in enumerate(zip(data,['Axis cross','Axis plus','Diagonal cross','Diagonal mixed','Longitudinal','Coordinate shear','Single transverse','Transverse + long.','Diagonal holdout'])):
    y=151+i*41
    p=240+(data[0] if i<4 else 0)*24000
    print(f'<text x="32" y="{y+5}" font-size="16">{name}</text><rect x="240" y="{y-10}" width="{24000*x:.2f}" height="20" rx="3" fill="#146b75"/><path d="M{p:.1f} {y-14}v28" stroke="#ad4618" stroke-width="4"/><text x="{253+24000*x:.2f}" y="{y+5}" font-size="15">{x:.6f}</text>')
print('''<text x="30" y="566" font-size="14">LAW-0280   •   m = 0.25   •   80⁴ quadrature   •   The five lower responses must vanish for coordinate symmetry.</text>
</g></svg>''')
