import numpy as np
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 500" font-family="DejaVu Sans,sans-serif"><rect width="960" height="500" fill="#f9fafb"/>')
navy='#18364d';teal='#007567';red='#b64223';faint='#ccd6e0'
def text(x,y,s,size=15,color=navy,anchor='start'):print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{s}</text>')
def line(x,y,a,b,c=faint):print(f'<path d="M{x} {y} L{a} {b}" stroke="{c}"/>')
def path(coords,c):print('<polyline points="'+' '.join('%.2f,%.2f'%p for p in coords)+f'" stroke="{c}" stroke-width="3" fill="none"/>')
text(36,40,'The plasma can change which phase grows',26)
text(36,72,'Two-field model   /   same starting displacement   /   synthetic response coefficients',16)
text(36,120,'Amplitude during cooling',18)
text(502,120,'Amplitude at 4 GeV with cross dissipation',18)
for a in (67,540):
 for k in range(5):
  y=367-54*k
  line(a,y,a+355,y)
  text(a-10,y+5,['0.01','0.1','1','10','100'][k],13,navy,'end')
for i in range(5):
 text(67+355*i/4,391,str(8-i),14,navy,'middle')
for s,col in [(1,red),(-1,teal)]:
 T,x=np.loadtxt('path%d.dat'%s).T
 mask=T>=4
 path(zip(67+355*(8-T[mask])/4,259-54*np.log10(abs(x[mask]))),col)
 pts=[]
 for row in open('fields.log').readlines()[1:]:
  k,m,j,r,u,*_=row.split()
  if int(m) or int(j)!=s or int(r)!=24:continue
  a=540+71*len(pts);y=259-54*np.log10(abs(float(u)/2.61716e-6))
  pts.append((a,y))
  print(f'<circle cx="{a}" cy="{y}" r="4.5" fill="{col}"/>')
  if s==1:text(a,391,['0','10⁻⁶','10⁻⁵','10⁻⁴','10⁻³','10⁻²'][len(pts)-1],14,navy,'middle')
text(115,422,'Temperature in GeV at zero drag',15)
text(614,422,'Response coefficient κ',15)
text(36,467,'s = +1',16,red);text(118,467,'s = −1',16,teal)
text(212,467,'Both panels show |ϕ / ϕ₈| on a logarithmic scale. Points are separate trials.',15)
print('</svg>')
