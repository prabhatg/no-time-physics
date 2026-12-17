import numpy as np
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 680" width="1000" height="680" font-family="DejaVu Sans,sans-serif" fill="#172f48"><rect width="1000" height="680" fill="#f9fbfc"/>')
def text(x,y,t,size=16,color='#172f48',anchor='start',weight=400):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{t}</text>')
def line(x,y,x2,y2,col='#dbe2e9',w=1,dash='none'):
    print(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def curve(x,y,color,width=2,dash='none'):
    pts=' '.join(f'{a:.2f},{b:.2f}' for a,b in zip(x,y))
    print(f'<polyline points="{pts}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}" fill="none"/>')
blue='#1a5c97';green='#008573';rust='#b34227';gray='#8398b1';gold='#9c6509'
text(44,39,'Does the radial population stop falling?',25,weight=700)
for x,c,n in [(58,blue,'56³, seed 268'),(282,green,'56³, seed 269'),(500,gray,'48³, seed 268'),(727,rust,'Conditional ceiling')]:
    line(x,72,x+25,72,c,4);text(x+34,78,n)
def X(t):return 86+(t-4800)*860/15200
def Y(j):return 331-222*(j-.17)/.055
for j in [.17,.18,.19,.20,.21,.22]:
    line(86,Y(j),946,Y(j));text(75,Y(j)+5,f'{j:.2f}',14,anchor='end')
for t in [4800,8000,12000,16000,20000]:
    line(X(t),108,X(t),331);text(X(t),352,f'{t:,}',14,anchor='middle')
text(495,112,'Rest energy / total energy, omitting k = 0',16,weight=700)
for tag,c in [('small',gray),('finer',blue),('second',green)]:
    t,e,u,j=np.loadtxt('long/'+tag+'.data').T[:4]
    ok=(t>=4800)&(u<.05)
    curve(X(t[ok]),Y(j[ok]),c,2.1)
line(86,Y(.17457156),946,Y(.17457156),rust,2,'6 4')
text(100,305,'J = .17457',15,rust)
text(510,381,'Elapsed model time  mt',16,anchor='middle')
text(50,423,'The lowest moving mode at mt = 4,800',21,weight=700)
t,y=np.loadtxt('response/late4800k1.trace').T[:2]
fit=next(l for l in open('response/stats.log') if l.startswith('late4800k1 '))
z,w,g=map(float,fit.split()[2:5])
xx=86+t*860/64
print('<rect x="516" y="461" width="430" height="142" fill="#e7f1f0"/>')
for a in [-1,0,1]:
    line(86,532-a*69,946,532-a*69);text(75,537-a*69,str(a),15,anchor='end')
for a in [0,16,32,48,64]:text(86+a*860/64,625,str(a),15,anchor='middle')
curve(xx,532-y*69,blue,2.8)
curve(xx,532-z*np.exp(-g*t)*np.sin(w*t)/w*69,rust,1.9,'5 4')
text(98,451,'Fit interval',15)
text(532,451,'Held out · 9.7% relative RMS error',15)
text(697,419,'Response',16,blue);text(808,419,'Fit / forecast',16,rust)
text(510,656,'Time after impulse  mΔt',16,anchor='middle')
print('</svg>')
