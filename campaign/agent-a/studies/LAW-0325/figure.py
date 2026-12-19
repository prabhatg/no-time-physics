import numpy as np
print("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 415" width="980" height="415" fill="#112d40" font-family="sans-serif">
<title>Readout rate and energy per candidate. Observed endpoint entropy after calibration.</title>
<rect width="980" height="415" fill="#f3f7fa"/>
<text x="28" y="44" font-weight="bold" font-size="22">What pays for a record?</text>
<text x="505" y="44" font-weight="bold" font-size="22">Does the density correction transfer?</text>
<text x="28" y="74" font-size="15">Unit gap, fixed impulse g = 0.45</text>
<text x="505" y="74" font-size="15">Curved endpoint shift in nats, mean ± one SE</text>""")
def label(x,y,s,c='#112d40'):
    print(f'<text x="{x}" y="{y}" fill="{c}" font-size="15" text-anchor="middle">{s}</text>')
for j,n in enumerate([100,200,400,800]):
    a=np.loadtxt('meters%d.dat'%n).mean(0);x=80+j*107
    for i,z in enumerate([a[0],a[5]]):
        c=['#086758','#b04a19'][i];l=x+(2*i-1)*20
        print(f'<rect x="{l-18}" y="{302-400*z}" width="36" height="{400*z}" fill="{c}"/>')
        label(l,292-400*z,'%.2f'%z,c)
    label(x,327,n)
label(223,360,'Candidate events')
label(128,392,'Carrier energy to gaps','#086758')
label(360,392,'Work to scalar','#b04a19')
Y=lambda y:276-1400*y
print(f'<path d="M510 {Y(.0763055)} h420 M510 276 h420" stroke="#526779" stroke-dasharray="6,5"/>')
label(725,124,'Weyl target +0.0763','#526779')
for j,n in enumerate([400,800,1600]):
    v=np.loadtxt('smooth%d.dat'%n)[:,-1];y=Y(v.mean());s=1400*v.std(ddof=1)/np.sqrt(len(v));x=575+145*j
    print(f'<path d="M{x} {y-s} v{2*s}" stroke="#185d96" stroke-width="3"/><circle cx="{x}" cy="{y}" r="6" fill="#185d96"/>')
    label(x+38,y+5,'%.3f'%v.mean());label(x,327,n)
label(719,360,'Events per sampled diamond')
label(719,392,'Endpoint densities supplied to the calibrated rule')
print('</svg>')
