import csv
with open('branch.csv') as f:
    rows=list(csv.DictReader(f))
print('<svg xmlns="http://www.w3.org/2000/svg" width="1020" height="470" viewBox="0 0 1020 470" role="img"><title>Light response stays near half the Einstein value while the central gradient eigenvalue falls to zero</title>')
print('<rect width="100%" height="100%" fill="#fcfaf5"/><g font-family="DejaVu Sans, sans-serif" fill="#183248">')
def label(x,y,s,size=15,anchor='start',color='#183248',weight='normal'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{weight}">{s}</text>')
def line(x,y,a,b,color='#d6dfe0',dash='none'):
    print(f'<path d="M{x},{y} L{a},{b}" stroke="{color}" stroke-dasharray="{dash}" fill="none"/>')
label(46,42,'Screening fails before the weak branch turns',26,weight='bold')
label(46,72,'Static sphere   /   leading weak potentials   /   exact dependence on relative radii',16)
for i in range(2):
    x=79+491*i
    X=lambda l:x+390*l/2.5
    Y=lambda h:351-218*h/(1.1 if not i else 4)
    label(x,111,['Local slip γ','Smallest central eigenvalues'][i],18,weight='bold')
    for t in ([0,.25,.5,.75,1] if not i else [0,1,2,3,4]):
        line(x,Y(t),x+390,Y(t))
        label(x-10,Y(t)+5,str(t),13,'end')
    for t in [0,.5,1,1.5,2,2.5]:
        label(X(t),374,str(t),13,'middle')
    xx=X(2.42480148)
    line(xx,131,xx,351,'#ba4323','4 4')
    label(xx-7,334,'fold',14,'end','#ba4323')
    for col,color in ([('gamma','#006c68')] if not i else [('minG','#006c68'),('minK','#5050a0')]):
        pts=' '.join('%.3f,%.3f'%(X(float(r['L'])),Y(float(r[col]))) for r in rows)
        print(f'<polyline fill="none" stroke="{color}" stroke-width="3.4" points="{pts}"/>')
    if not i:
        line(x,Y(1),xx,Y(1),'#59666c','7 3')
        label(x+8,Y(1)+21,'Einstein  1',15)
        label(x+8,Y(.50)-11,'0.503 → 0.499',15,color='#006c68',weight='bold')
    else:
        label(x+10,168,'K   kinetic',15,color='#5050a0',weight='bold')
        label(x+10,218,'G   gradient',15,color='#006c68',weight='bold')
    label(x+195,403,'Mean load L',16,'middle')
label(46,446,'The fold at L ≈ 2.4248 is a limit of the reduced equations. The exact static bound is L &lt; 3.5 in the stated box.',15)
print('</g></svg>')
