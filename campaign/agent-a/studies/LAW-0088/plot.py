import json
A,B=json.load(open('results.json'))
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 365" role="img">
<title>Different target fringes with equal witness records</title>
<rect width="820" height="365" fill="#f7fafc"/><g font-family="sans-serif" fill="#15364d">
<text font-weight="bold" font-size="23" x="26" y="40">When can the clocks tell two preparations apart?</text>
<text x="26" y="72">Each line joins two simulated targets. The listed clock records agree exactly.</text>''')
def pos(x):return 300+440*(x+.4)/1.5
for tick in [-.25,0,.25,.5,.75,1]:
    x=pos(tick)
    print(f'<path d="M{x} 95 v185" stroke="#c4d1dc"/><text x="{x}" y="305" text-anchor="middle">{tick}</text>')
for y,i,n,title,subtitle,col in [(145,12,1,'Separate averages','Paired readings resolve this','#086e66'),(242,14,9,'All two-probe readings','Three V probes resolve this','#aa4323')]:
    vals=[r['plus'][0]-r['plus'][2] for r in B if r['row'] in [i,i+1] and r['n']==n]
    print(f'<text x="26" y="{y-5}" font-weight="bold">{title}</text><text x="26" y="{y+18}" font-size="15">{subtitle}</text>')
    print(f'<path d="M{pos(min(vals))} {y} H{pos(max(vals))}" stroke="{col}" stroke-width="4"/>')
    for v in vals:
        print(f'<circle cx="{pos(v)}" cy="{y}" r="7" fill="{col}"/><text x="{pos(v)}" y="{y-15}" fill="{col}" text-anchor="middle">{v:.3f}</text>')
print('<text x="520" y="341" text-anchor="middle">Real part of target fringe (dimensionless)</text></g></svg>')
