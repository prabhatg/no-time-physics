from math import *
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 910 375" width="910" height="375"><rect width="910" height="375" fill="#f5f8fa"/><g font-family="sans-serif" fill="#193449">')
def txt(x,y,s,n=14,w=400,align='start'):
    print(f'<text x="{x}" y="{y}" font-size="{n}" font-weight="{w}" text-anchor="{align}">{s}</text>')
txt(32,37,'Two ways to change the number of receivers',24,700)
txt(32,62,'Logarithmic negativity of one measured pair, in nats. The two preparations have different inputs.',15)
for i,(title,tag,sub,color) in enumerate([('Append shared future events','tips','Additional future events','#A44519'),('Divide a fixed quantum source','ports','Output modes per side','#006e78')]):
    x=85+445*i
    txt(x-17,103,title,17,700)
    for h in [0,.5,1,1.5]:
        y=301-115*h
        txt(x-12,y+5,str(h),13,400,'end')
        print(f'<path d="M{x} {y}h332" stroke="#c9d6de"/>')
    data={int(a[1]):float(a[4]) for a in map(str.split,open('families.log')) if a[0]==tag}
    keys=[0,1,2,4,8,16,32] if tag=='tips' else [1,2,4,8,16]
    pts=[]
    for j,k in enumerate(keys):
        b=x+12+308*j/(len(keys)-1);h=301-115*data[k]
        pts.append(f'{b},{h}')
        print(f'<circle cx="{b}" cy="{h}" r="5" fill="{color}"/>')
        txt(b,324,str(k),14,400,'middle')
    print(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="2.5"/>')
    txt(x+166,353,sub,14,600,'middle')
print('</g></svg>')
