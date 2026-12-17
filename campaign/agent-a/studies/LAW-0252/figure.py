from collections import defaultdict
import math
rows=defaultdict(list)
for line in open('lock.log'):
 a=line.split()
 if a[1]=='512':rows[a[0]].append(list(map(float,a[2:])))
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 510" fill="#18304b" font-family="sans-serif" font-size="14"><title>Fluctuation suppression and the missing radiation</title><rect width="940" height="510" fill="#fbfcff"/>')
def label(x,y,t,size=14):
 print(f'<text x="{x}" y="{y}" font-size="{size}">{t}</text>')
label(24,38,'Reducing the anomaly does not guarantee energy delivery',25)
label(24,67,'Gaussian patches at fixed drive   /   4,096 samples   /   illustrative responses',16)
label(75,112,'Local fluctuation ratio R',18)
label(522,112,'Energy / target density at the endpoint',18)
xx=lambda t:75+(t+3)*114
yy=lambda r:150-68*math.log10(r)
for r in [1,.1,.01,.001,.0001]:
 y=yy(r);label(12,y+4,str(r));print(f'<path d="M75 {y}H417" stroke="#d6deea"/>')
for t in [-3,-2,-1,0]:label(xx(t)-5,450,t)
label(146,472,'Growth phase k(t − t₀)')
print(f'<path d="M75 {yy(.106)}H417" stroke="#666" stroke-dasharray="4 4"/>')
label(95,238,'0.106 reference')
colors=['#47596e','#136894','#028878','#724ba3','#dd712e','#b6394b']
for i,(k,title) in enumerate([('D0','Free'),('A10','Feedback 10'),('A100','Feedback 100'),('D200','Dirac 200'),('D400','Dirac 400'),('D600','Dirac 600')]):
 v=rows[k];p=' '.join('%.1f,%.1f'%(xx(z[0]),yy(z[1])) for z in v if z[0]>=-3)
 print(f'<polyline stroke="{colors[i]}" points="{p}" fill="none" stroke-width="2.7"/>')
 y=145+45*i
 label(524,y+15,title)
 w=245*v[-1][5];heat=245*v[-1][7]
 print(f'<rect x="500" y="{y+3}" width="13" height="13" fill="{colors[i]}"/><rect x="632" y="{y}" width="{w}" height="20" fill="#829bb4"/><rect x="{632+w}" y="{y}" width="{heat}" height="20" fill="#b7542f"/>')
 label(640+w+heat,y+15,'%.2f'%v[-1][-1])
label(542,420,'Blue = fields     Orange = dissipated work')
label(537,447,'Dirac labels give carrier mass in GeV.')
label(25,498,'The dashed comparison assumes the earlier charge budget. Deposited work has no established visible branching fraction.',13)
print('</svg>')
