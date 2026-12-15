import numpy as np
x=np.genfromtxt("dispersion.csv",delimiter=",",names=True)
y=x[x['tilt']==0]
z=x[x['tilt']>0]
ms=[.1,.05,.025,.0125]
def label(x,y,txt,s=15,col="#183042",weight="normal",anchor="start"):
    print(f'<text x="{x}" y="{y}" font-size="{s}" fill="{col}" font-weight="{weight}" text-anchor="{anchor}">{txt}</text>')
def line(x,y,X,Y,c="#d1dade",w=1):
    print(f'<path d="M{x} {y}L{X} {Y}" stroke="{c}" stroke-width="{w}"/>')
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 515" font-family="DejaVu Sans,sans-serif"><rect width="1020" height="515" fill="#fff"/>')
label(31,42,"Speed agreement improves as the finite-N requirement rises",24,weight="bold")
label(32,76,"Leading vacuum calculation across four mass scales. The spacing is fixed in lattice units.",16)
label(34,125,"Largest speed spread (%)",18,weight="bold")
label(544,125,"Necessary N for local response",18,weight="bold")
ax=lambda i:103+113*i
left=lambda x:round(325-55*np.log10(x),2)
right=lambda x:round(425-31*(np.log10(float(x))-7),2)
for t in [.001,.01,.1,1,10,100]:
    h=left(t)
    label(81,h+5,f"{t:g}",14,anchor='end')
    line(94,h,477,h,("#7c858b" if t==1 else "#d1dade"),(2 if t==1 else 1))
for t in [7,9,11,13,15]:
    h=right(10**t)
    label(594,h+5,'1e'+str(t),14,anchor='end')
    line(603,h,981,h)
cost=[float(s.split()[4]) for s in open('cost.log') if s.startswith('0.')]
assert len(cost)==4
for data,off,c,coord in [([max(a['spread'][a['m']==m])*100 for m in ms],0,c,left) for a,c in [(y,'#036c75'),(z,'#a74014')]]+[(cost,510,'#633c96',right)]:
    for i,t in enumerate(data):
        h=coord(t)
        if i:line(ax(i-1)+off,coord(data[i-1]),ax(i)+off,h,c,3)
        print(f'<circle cx="{ax(i)+off}" cy="{h}" r="5" fill="{c}"/>')
        if off or c=='#036c75':label(ax(i)+off,461,str(ms[i]),14,anchor="middle")
label(111,225,"Spatial tilt",14,"#a74014","bold")
label(193,376,"Equal axes",14,"#036c75","bold")
label(610,164,"90% of the auxiliary variance floor",14,"#633c96","bold")
label(32,496,"Bare photon comparison, six momenta per mass. Both horizontal axes show m. Logarithmic vertical scales.",15)
print('</svg>')
