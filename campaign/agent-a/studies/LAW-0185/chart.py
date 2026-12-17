import numpy as np
a=np.genfromtxt('front.csv',delimiter=',',dtype=None,encoding='utf-8',names=True)
print('<svg xmlns="http://www.w3.org/2000/svg" width="980" height="400" viewBox="0 0 980 400" role="img" aria-labelledby="t d"><title id="t">Two frame tests in 3+1 dimensions</title><desc id="d">The edge of interference approaches the scalar edge while the boost response remains well above unity.</desc><rect width="980" height="400" fill="#f5f7fc"/>')
def label(x,y,t,size=16,col='#18324c',align='start'):
 print(f'<text font-family="DejaVu Sans,sans-serif" font-size="{size}" fill="{col}" text-anchor="{align}" x="{x}" y="{y}">{t}</text>')
def line(x,y,X,Y,color='#cdd9e4',w=1):
 print(f'<path d="M{x} {y}L{X} {Y}" fill="none" stroke="{color}" stroke-width="{w}"/>')
label(25,33,'LAW-0185     /     3+1 dimensions     /     24 intervals per count',18)
scores=open('maxwell/score.log').read().split('sample 4 poisson ')[1:]
for panel,(l,h,title,subtitle) in enumerate([(.7,1.05,'Record frontier / scalar frontier','Paired mean ratio with one standard error'),(1,2.05,'Boosted / original electric response','Smeared action, ratio of summed responses')]):
 x=83+panel*480;label(x-53,77,title,20);label(x-53,103,subtitle,15)
 def Y(v):return round(315-(v-l)/(h-l)*184,3)
 for v in ([.7,.8,.9,1] if not panel else [1,1.25,1.5,1.75,2]):
  label(x-10,Y(v)+5,str(v),14,align='end')
  line(x,Y(v),x+360,Y(v),'#355979' if v==1 else '#c8d5e1',2 if v==1 else 1)
 last=None
 for i,n in enumerate([128,512,2048]):
  X=x+50+i*130
  f=a[(a['d']==4)&(a['kind']=='poisson')&(a['n']==n)]
  s=f['scalar'];k=f['coherence'];v=k.mean()/s.mean();e=(k-v*s).std(ddof=1)/np.sqrt(24)/s.mean()
  if panel:v=float(scores[i].split('\nsmear ')[1].split()[9])
  col=['#00786c','#b44719'][panel];y=Y(v)
  if last:line(*last,X,y,col,3)
  last=X,y
  if not panel:line(X,Y(v-e),X,Y(v+e),col,2)
  print(f'<circle cx="{X}" cy="{y}" r="4" fill="{col}"/>')
  label(X,y-13 if panel or i<2 else y+22,f'{v:.3f}',15,col,'middle')
  label(X,340,str(n),15,align='middle')
 label(x+180,373,'Mean event count',16,align='middle')
print('</svg>')
