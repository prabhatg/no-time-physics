"""Panel figure generated solely from archived tables."""
from pathlib import Path
def rows(name):
 return [s.split() for s in Path(name).read_text().splitlines()]
def text(x,y,v,n=16,c='#20394b',a='start',b=400):
 print(f'<text x="{x}" y="{y}" font-size="{n}" fill="{c}" text-anchor="{a}" font-weight="{b}">{v}</text>')
def line(x,y,u,v,c='#dce5e9',w=1):
 print(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
def curve(pts,c):
 print('<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)+f'" fill="none" stroke="{c}" stroke-width="3"/>')
 for x,y in pts:print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.5" fill="{c}"/>')
blue='#204763';red='#be5128';green='#008275'
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 480" font-family="DejaVu Sans, sans-serif"><rect width="1240" height="480" fill="#fbfcfa"/>')
text(30,41,'LAW-0205    /    Testing one spectrum across three measurements',25,blue,b=700)
line(30,59,1210,59)
for i,(head,sub) in enumerate([('Electric response','Share of soft coefficient (%)'),('Shallow binding','Gap error after matching (%)'),('Independent instruments','Copies for 90% success')]):
 x=35+410*i
 text(x,99,head,22,b=700);text(x,128,sub)
for x in [412,822]:line(x,83,x,445)
shares=[int(r[-3])/1e8 for r in rows('cuts.log') if r[:2]==['B','z']]
for j,(name,p) in enumerate(zip(['Common cutoff','Optimal row cutoffs','Full target'],[shares[1],shares[0],100])):
 y=174+j*81
 text(35,y,name,16)
 text(373,y,f'{p:.2f}%',16,blue,'end',700)
 line(36,y+22,373,y+22,'#e5ebec',17)
 line(36,y+22,36+3.37*p,y+22,green if j<2 else blue,17)
text(35,410,'Stress positivity limits how much',15)
text(35,432,'the charged states can supply.',15)
for j in [0,.25,.50,.75,1,1.25]:
 y=365-j*142
 line(504,y,785,y,green if j==1 else '#dee6e9')
 text(495,y+4,f'{j:g}',13,blue,'end')
for i in range(1,6):text(443+65*i,388,i,14,blue,'middle')
for name,c,x in [('Earlier charge',blue,453),('Transferred',red,635)]:
 line(x,157,x+20,157,c,3);text(x+25,162,name,14,c)
old=[(int(r[5]),int(r[16])/1e7) for r in rows('pair/matching.log') if r[:5]==['score','10','26','2','0'] and r[6:8]==['1','199']]
new=[(int(r[4]),(int(r[9])-1e9)/1e7) for r in rows('transfer.log') if r[:4]==['pole','10','26','2'] and r[5:7]==['1','199']]
assert len(old)==4 and len(new)==5 and .06<old[3][1]<.063 and 1.11<new[4][1]<1.12
for data,c in [(old,blue),(new,red)]:curve([(443+65*p,365-142*v) for p,v in data],c)
text(645,428,'Momentum P at vector mass 0.5',15,blue,'middle')
costs=list(map(int,rows('copies.log')[0][-3:]))
for i,(title,v) in enumerate(zip(['Duration ratio','Spatial ruler','Both together'],costs)):
 y=174+81*i
 text(855,y,title)
 text(1194,y,v,16,blue,'end',700)
 line(855,y+21,855+.96*v,y+21,blue if i==2 else green,17)
text(855,410,'Common cutoff, unit efficiency,',15)
text(855,432,'10% accuracy on each reading.',15)
print('</svg>')
