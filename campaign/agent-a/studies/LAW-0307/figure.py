print('<svg xmlns="http://www.w3.org/2000/svg" width="930" height="350" viewBox="0 0 930 350" font-family="sans-serif"><rect width="930" height="350" fill="#fbfaf7"/>')
ink="#162f43";blue="#08716b";red="#b54a21"
def text(x,y,s,size=15,c=ink,anchor="middle"):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}">{s}</text>')
def line(x,y,a,b,c=ink):
    print(f'<path d="M{x} {y} L{a} {b}" stroke="{c}" stroke-width="2"/>')
def dot(x,y,c=ink):
    print(f'<circle cx="{x}" cy="{y}" r="8" fill="{c}"/>')
text(465,34,'Which three-event records are possible?',23)
line(420,58,420,315,"#d3d7d5")
for i in range(2):
    x=112+185*i
    text(x,85,['Two layers','One pair only'][i],17)
    line(x-37,207,x-37,123)
    if i==0:line(x+37,207,x-37,123)
    dot(x-37,207);dot(x-37,123);dot(x+37,207 if not i else 165,blue if not i else red)
    text(x,251,['Allowed','Forbidden'][i],18,blue if not i else red)
text(205,302,'Edges indicate causal precedence',14)
text(664,85,'Fraction with exactly one comparable pair',17)
flat=[r for r in open('triples.log') if r.startswith('summary flat')][0].split()
for j,(lab,p,c) in enumerate([('Layered',0,blue),('Flat prediction',33/175,ink),('Flat simulation',float(flat[-1]),red)]):
    y=129+j*55
    text(578,y+5,lab,15,ink,"end")
    x=598+1100*p
    print(f'<rect x="598" y="{y-12}" width="{max(1,x-598)}" height="24" fill="{c}"/>')
    text(x+10,y+5,'%.2f%%'%(100*p),15,c,'start')
text(673,302,'87,296 disjoint synthetic triples',14)
print('</svg>')
