from pathlib import Path
import numpy as np
rows=[list(map(int,x.split()))[:4] for x in Path('witness.dat').read_text().splitlines()]
df=np.array(rows)
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 460" font-family="sans-serif" fill="#182d40"><rect width="940" height="460" fill="#f6f8fa"/>')
def label(x,y,s,z=15,a='start',b='normal'):
 print(f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{b}" text-anchor="{a}">{s}</text>')
label(30,42,'How many modes does causal propagation require?',26,b='bold')
label(30,72,'3+1 dimensions  ·  twelve histories at each size  ·  one charged sector')
for k,(c,name) in enumerate([('#ba5229','Spectral budget'),('#006e71','Required by a causal submatrix (median and range)')]):
 x=32+245*k
 print(f'<rect x="{x}" y="96" width="20" height="13" fill="{c}"/>')
 label(x+30,109,name)
for j in range(0,351,50):
 x=140+j*2.1
 print(f'<path d="M{x} 137V377" stroke="#cbd2dc"/>')
 label(x,402,j,14,'middle')
for k,n in enumerate([128,256,512]):
 y=175+82*k
 label(30,y+5,'N = '+str(n),17,b='bold')
 a=2*df[(df[:,0]==4)&(df[:,1]==n),3]
 for i,(c,t) in enumerate([('#ba5229',int(.5*n**.75)*2),('#006e71',int(np.median(a)))]):
    v=y-23+i*26
    print(f'<rect x="140" y="{v}" width="{t*2.1}" height="20" fill="{c}"/>')
    if i:
        x=140+a.min()*2.1;w=(a.max()-a.min())*2.1
        print(f'<path d="M{x} {v+4}v12m0 -6h{w}m0 -6v12" stroke="#152a3e" stroke-width="2"/>')
    label(155+(a.max() if i else t)*2.1,v+16,t,16,b='bold')
label(30,442,'Each witness gives a lower bound. It uses only spacelike zeros, zero contact and nonzero causal links.',15)
print('</svg>')
