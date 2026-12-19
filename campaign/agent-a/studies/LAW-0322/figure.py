from orders import *
print('''<svg width="960" height="455" viewBox="0 0 960 455" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans,sans-serif" fill="#162a41">
<title>Two orders with identical interval counts and different propagation</title>
<rect width="960" height="455" rx="10" fill="#f7f9fc"/>
<text x="38" y="43" font-weight="bold" font-size="23">A massive field distinguishes these two orders</text>
<text x="38" y="73" font-size="15">Read upward. Each diagram shows all nine relations, including transitive ones.</text>
<path d="M480 104V380" stroke="#ced5df"/>''')
for h,name,detail,color in [(0,'A   •   No four-event chain','0.28009259','#217368'),(1,'B   •   One four-event chain','0.28011671','#ac441c')]:
    c=adj(P[h])
    if h:
        ix=[0,1,5,3,2,4]
        c=c[np.ix_(ix,ix)]
    def title(y,s,f): print(f'<text x="{240+480*h}" y="{y}" font-size="{f}" text-anchor="middle" fill="{color}" font-weight="bold">{s}</text>')
    title(120,name,18)
    pts=[(95,324),(105,249),(206,162),(358,324),(307,227),(362,162)]
    pts=[(x+480*h,y) for x,y in pts]
    for i,j in zip(*np.nonzero(c)):
        x,y=pts[i];a,b=pts[j]
        if (i,j)==(0,5):
            print(f'<path d="M{x} {y} Q{x+180} {y+20} {a} {b}" stroke="#95a4b6" fill="none" stroke-width="2"/>')
            continue
        bold=i in (1,3) and j in (2,4)
        print(f'<path d="M{x} {y} L{a} {b}" stroke="{color if bold else "#95a4b6"}" stroke-width="{4 if bold else 2}"/>')
    for i,(x,y) in enumerate(pts):
        print(f'<circle cx="{x}" cy="{y}" r="14" fill="{color}"/><text x="{x}" y="{y+5}" fill="white" text-anchor="middle" font-size="14">{i}</text>')
    title(376,'Retarded amplitude   '+detail,17)
print('''<text x="480" y="413" font-size="14" text-anchor="middle">Six empty intervals, two with one interior event and one with two in each order.</text>
<text x="480" y="436" font-size="13" text-anchor="middle">Colored lines change partners. Amplitudes use five parallel events per vertex, m = 1 and density 30.</text></svg>''')
