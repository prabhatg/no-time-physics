from pathlib import Path
from math import log10
data={}
for l in Path('thin.log').read_text().splitlines()[1:]:
 d,n,p,k,m,v,r,f=l.split()
 if d=='4' and float(p)==.5:data[k,int(n)]=float(r)
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 950 468" width="950" height="468"><title>RMS change after half the events are removed in four dimensions</title><rect width="950" height="468" fill="#f6f9fc"/>']
def text(x,y,a,size=16,color='#16344c',w=400):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-weight="{w}" font-size="{size}" fill="{color}">{a}</text>')
def line(x,y,X,Y,color='#c9d7e1',w=1):
 s.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{color}" stroke-width="{w}"/>')
def h(x):return round(374-39*(1+log10(x)),3)
text(32,42,'How much does the response change after thinning?',26,w=700)
text(32,74,'Four-dimensional diamonds   ·   50% retention   ·   RMS point difference on a log scale',17)
for i in range(-1,7):
 y=h(10**i)
 line(119,y,646,y)
 text(30,y+5,f'{10**i:,}',14)
N=[96,256,640]
X=[125,375,625]
for x,n in zip(X,N):text(x-13,405,n)
text(217,440,'Expected events before thinning',17)
for k,col,dy,title in [('sharp','#ad482d',0,'Sharp inverse'),('fraction','#86568e',0,'Fixed fraction'),('link','#315e98',-12,'Link kernel'),('smeared','#006c5c',15,'Fixed physical scale')]:
 ys=[h(data[k,n]) for n in N]
 for i in (0,1):line(X[i],ys[i],X[i+1],ys[i+1],col,3)
 for x,y in zip(X,ys):s.append(f'<circle cx="{x}" cy="{y}" r="5.6" fill="{col}"/>')
 line(630,ys[-1],670,ys[-1]+dy,col)
 text(682,ys[-1]+dy+6,title,17,col,700)
Path('results.svg').write_text(''.join(s)+'</svg>')
