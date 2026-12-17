from paired import *
cases=list(grid())
assert cases[10][0]=='cap'
def plot_data(a):
    sol,_,_=go(a,True)
    m=a[2]*1e-12
    x=np.linspace(0,690,691)
    _,l,T,_,_,N=sol.sol(x)
    bias=2*M*m*abs(l)/(a[1]*T)
    return T,bias
Tc,D=plot_data(cases[0])
Ts,_=plot_data(cases[10])
print('''<svg xmlns="http://www.w3.org/2000/svg" width="980" height="574" viewBox="0 0 980 574" font-family="DejaVu Sans,sans-serif" fill="#153444">
<rect width="980" height="574" fill="#f7fafa"/>
<text x="39" y="42" font-size="24" font-weight="bold">The apparent reheating depends on the cold start</text>
<text x="40" y="72" font-size="15">Balanced currents, 5 meV gravity scalar, initial bath at 1 GeV. Shading marks excessive bias in the extrapolation.</text>''')
def X(v):return 112+v*1.18
def label(x,y,t,col='#153444',anc='middle',fs=14):
    print(f'<text x="{x}" y="{y}" font-size="{fs}" fill="{col}" text-anchor="{anc}">{t}</text>')
def line(x,y,a,b):print(f'<path d="M{x} {y}L{a} {b}" stroke="#D1DBE0"/>')
ix=np.where(D>.1)[0]
for base,top,lo,hi,ticks,title in [(300,126,-23,4,[-20,-15,-10,-5,0],'Temperature (GeV)'),(500,366,-8,4,[-8,-5,-3,-1,1,3],'Absolute drive / temperature (floor 10⁻⁸)')]:
    Y=lambda v:base-(v-lo)/(hi-lo)*(base-top)
    print(f'<rect x="{X(ix.min())}" y="{top}" width="{1.18*(ix.max()-ix.min())}" height="{base-top}" fill="#F7E2D7"/>')
    label(112,top-16,title,anc='start',fs=16)
    for t in ticks:
        line(112,Y(t),X(690),Y(t))
        label(96,Y(t)+5,('1' if t==0 else f'10^{t}'),anc='end')
    for data,c in ([(Tc,'#14677C'),(Ts,'#A9412A')] if base==300 else [(D,'#14677C')]):
        pts=' '.join(f'{X(i):.1f},{Y(np.clip(np.log10(v),lo,hi)):.1f}' for i,v in enumerate(data))
        print(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.8"/>')
label(738,119,'Extrapolated peak 274 GeV','#14677C')
label(793,261,'Saturated response','#A9412A')
label(672,415,'Small-bias ceiling 0.1','#A9412A')
label(562,350,'Peak ≈ 563','#A9412A')
for v in range(0,681,100):label(X(v),525,v)
label(515,556,'Jordan proper time in inverse mass units (mt)')
print('</svg>')
