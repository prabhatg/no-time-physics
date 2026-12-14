"""Outcome summary and rational bounds on the sampling scale (Wilson, descriptive)."""
from fractions import Fraction as Q
from boxes import Box,root
N=32768
def band(k):
 z=Q(196,100);p=Q(k,N)
 radius=z*root((p*(1-p)+z*z/(4*N))/N,2)
 return ((p+z*z/(2*N)+Box(-radius.hi,radius.hi))/(1+z*z/N)).show(7)
rows={}
for name in ['score','refine']:
 for line in open(name+'.log'):
  if line[0].isdigit():
   i,j,r,v,*a=line.split()
   rows[int(i),int(j),int(r)]=list(map(int,a[:-1]))
print('model A r column count proportion Wilson nominal .95 bounds')
for key,row in rows.items():
 for i,k in enumerate(row):
  if k:print(*key,i,k,Q(k,N),band(k))
with open('outcomes.svg','w') as f:
 def out(s):print(s,file=f)
 def txt(x,y,s,t=16,c='#173345',anchor='start'):out(f'<text x="{x}" y="{y}" font-size="{t}" fill="{c}" text-anchor="{anchor}">{s}</text>')
 out('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="428" viewBox="0 0 900 428"><rect width="900" height="428" fill="#f5f7f5"/><g font-family="sans-serif">')
 txt(30,40,'How often does an expanding history survive?',26)
 txt(30,70,'32,768 independent draws per row    /    32 steps between survey redshifts',16)
 txt(30,112,'Amplitude A');txt(175,112,'Positive expansion at every sampled node')
 txt(763,112,'Beat flat Λ',16,'#173345','middle')
 txt(852,112,'Both¹',16,'#173345','middle')
 for i,title in enumerate(['Today supplied, fixed cone history','Expansion changes the cone, Gaussian initial action']):
  y=146+i*123
  txt(30,y,title,17,'#065b67')
  for j,b in enumerate([0,2]):
   a=rows[i,b,32];h=y+33+j*35
   txt(35,h+5,['1','0.08π'][j])
   out(f'<rect x="175" y="{h-10}" width="418" height="20" fill="#dce6eb"/><rect x="175" y="{h-10}" width="{418*a[0]/N:.3f}" height="20" fill="#007478"/>')
   txt(675,h+5,f'{a[0]:,}',16,'#173345','end')
   txt(763,h+5,a[2],16,'#173345','middle');txt(852,h+5,a[4],16,'#173345','middle')
 txt(30,391,'¹ Both the distance score and the present density band 0.6–0.8. All counts include sampling error.',15)
 txt(30,414,'An expanding grid path can still fail between samples. The two amplitudes are fixed controls.',15)
 out('</g></svg>')
