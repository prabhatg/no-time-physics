from pathlib import Path
from itertools import combinations
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 348" width="960" height="348">')
print('<title>Six orders with three interior points. Two have a loop invisible to any four-edge action.</title>')
print('<rect width="960" height="348" fill="#f4f6f8"/>')
def label(x,y,t,size=16,c='#193348'):
    print(f'<text x="{x}" y="{y}" text-anchor="middle" fill="{c}" font-family="sans-serif" font-size="{size}">{t}</text>')
label(480,34,'Which loops does a diamond action see?',24)
label(480,60,'Three interior events in increasing first null rank. The labels give the second rank.',15)
for k,line in enumerate(Path('controls.log').read_text().splitlines()[2:8]):
    s=line.split()
    p=[0,*map(int,s[1:4]),4];n=int(s[-1]);m=int(s[-3])
    x=80+160*k
    color='#b33816' if m==5 else '#006862'
    def point(i):return x+27*(i-p[i]),252-21*(i+p[i])
    for i,j in combinations(range(5),2):
        if p[i]<p[j] and not any(p[i]<a<p[j] for a in p[i+1:j]):
            a,b=point(i);c,d=point(j)
            print(f'<path d="M {a} {b} L {c} {d}" stroke="{color}" stroke-width="3"/>')
    for i in range(5):
        a,b=point(i)
        print(f'<circle cx="{a}" cy="{b}" r="5" fill="#193348"/>')
    label(x,286,''.join(s[1:4]),19)
    label(x,309,'Unseen loop' if m==5 else ('No loop' if m==0 else ('1 face' if n==1 else '3 faces')),16,color)
label(480,337,'The two five-edge loops have zero Haar mean, even at arbitrarily strong plaquette weight.',15)
print('</svg>')
