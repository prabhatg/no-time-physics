import numpy as np
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 484" font-family="DejaVu Sans,sans-serif"><rect width="980" height="484" fill="#fbfcfd"/>')
navy='#16334e';teal='#00776f';red='#bb4727';faint='#d0dbe4'
def text(x,y,s,size=15,color=navy,anchor='start'):print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{s}</text>')
def line(x,y,a,b,c=faint):print(f'<path d="M{x} {y} L{a} {b}" stroke="{c}"/>')
text(36,40,'How much radiation stays visible?',26)
text(36,72,'Thermal absorption model   /   fixed initial energy   /   before late radial decays',16)
text(36,121,'Opening the visible channel',18)
text(505,121,'Changing the duplicate carrier',18)
for x in [76,555]:
 for j in range(5):
  line(x,365-51*j,x+350,365-51*j)
  text(x-9,370-51*j,str(25*j)+'%',13,navy,'end')
for i,row in enumerate(open('band.log').readlines()[1:10]):
 q=row.split();v=float(q[3]);x=82+i*38
 print(f'<rect x="{x}" y="{365-204*v}" width="25" height="{204*v}" fill="{teal if v>.9 else red}"/>')
 text(x+12,388,str(int(q[0])//1000),13,navy,'middle')
for i,row in enumerate([open('trial.log').readlines()[k] for k in [6,3,9]]):
 v=float(row.split()[3]);x=590+i*114
 print(f'<rect x="{x}" y="{365-204*v}" width="58" height="{204*v}" fill="{teal}"/>')
 text(x+29,356-v*204,'%.1f%%'%(100*v),13,navy,'middle')
 text(x+29,388,['6','90','1512'][i],14,navy,'middle')
text(128,417,'Visible carrier mass in TeV')
text(587,417,'Duplicate carrier mass in TeV')
text(36,457,'Heavy copy, hot gluon decay blocked',14)
text(505,457,'90 TeV visible carrier, vacuum gluon seed',14)
print('</svg>')
