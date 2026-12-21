from pathlib import Path
# Use the numeric tail, independent of words in the row heading
data=[list(map(float,l.split()[-7:-1])) for l in Path("flight.log").read_text().splitlines() if l.startswith("R v")]
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 870 405" width="870" height="405"><title>Residual phase bias after velocity reversal</title><rect width="870" height="405" fill="#f7f9fb"/>']
def label(x,y,s,n=16,col='#1c3348',bold='normal'):
 svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{n}" font-weight="{bold}" fill="{col}">{s}</text>')
label(28,42,'Reversing the launch leaves a measurable bias',26,bold='bold')
label(28,73,'Mean of two opposite velocities • one radial trajectory • parts per million',16)
label(28,114,'Source gap       Speed',15)
for i,(R,v,F,a,b,ppm) in enumerate(data):
 y=136+50*i
 clr='#b94430' if ppm>1000 else '#157665'
 label(30,y+18,f'{R*100:.0f} cm')
 label(135,y+18,f'{v*100:.1f} cm/s')
 svg.append(f'<rect x="239" y="{y}" width="{.09*ppm:.3f}" height="23" fill="{clr}"/>')
 label(249+.09*ppm,y+18,f'{ppm:,.0f}',16,clr,'bold')
svg.append('<path d="M329 120V333" fill="none" stroke="#354d63" stroke-width="2" stroke-dasharray="5 4"/>')
label(320,111,'1,000 ppm tolerance',15)
label(28,373,'Predicted before trajectory correction. The paired phase ratio resolves a single drift.',16)
Path('results.svg').write_text(''.join(svg)+'</svg>'+chr(10))
