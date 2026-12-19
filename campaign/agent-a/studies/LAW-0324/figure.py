import numpy as np
print("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 410" width="920" height="410" font-family="sans-serif" fill="#162f46">
<title>Thinning loses the bulk and the curved entropy shift misses its benchmark</title>
<rect width="920" height="410" fill="#f6f9fb"/>
<text x="32" y="42" font-size="22" font-weight="bold">How many events survive?</text>
<text x="490" y="42" font-size="22" font-weight="bold">Does the endpoint response agree?</text>
<text x="32" y="73" font-size="16">Mean retained events, 64 trials per size</text>
<text x="490" y="73" font-size="16">Entropy shift in nats, mean ± one SE</text>""")
def label(x,y,s):
    print(f'<text x="{x}" y="{y}" font-size="15" text-anchor="middle">{s}</text>')
for j,n in enumerate([64,256,1024]):
    m=np.loadtxt('growth%d.dat'%n)[:,3].mean()
    x=107+120*j
    print(f'<rect x="{x-36}" y="{305-7*m}" width="72" height="{7*m}" fill="#127874"/>')
    label(x,294-7*m,'%.1f'%m);label(x,330,n)
def Y(z):return 230-1300*z
for y in [0,.0763055156]:
    print(f'<path d="M490 {Y(y)} h390" stroke="#587585" stroke-dasharray="5 4"/>')
label(681,116,'Unit prediction +0.0763')
for j,n in enumerate([200,400,800,1600]):
    A=np.loadtxt('weyl%d.dat'%n);D=A[:,5]-A[:,10];x=539+j*96
    y=Y(D.mean());s=D.std(ddof=1)*1300/np.sqrt(len(D))
    print(f'<path d="M{x} {y-s} v{2*s}" stroke="#a13d26" stroke-width="3"/><circle cx="{x}" cy="{y}" r="5" fill="#a13d26"/>')
    label(x,y-s-9,'%+.3f'%D.mean());label(x,330,n)
label(225,367,'Candidates in a uniform permutation order')
label(685,367,'Events in a curved diamond')
print('</svg>')
