import re
from math import log10
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1010 408" role="img" aria-label="Smooth control errors fall. Suppressing noise also removes excitations."><rect width="1010" height="408" fill="#f7fafc"/><g font-family="sans-serif">']
def t(x,y,text,n=14,c='#233247',w=400):
    out.append(f'<text x="{x}" y="{y}" font-size="{n}" font-weight="{w}" fill="{c}">{text}</text>')
def line(x,y,u,v,c='#d1dce3',w=1):
    out.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}"/>')
t(28,37,'LAW-0177    |    Locality of the average and the fate of the gauge state',23,w=650)
t(28,71,'Absolute error of the smooth control',17,w=650)
t(551,71,'What if we average over suborders?',17,w=650)
for i in range(7):
    y=108+36*i
    t(24,y+4,'1' if not i else '10⁻'+'⁰¹²³⁴⁵⁶'[i],13)
    line(65,y,495,y)
data=[list(map(float,re.findall(r'\[([^ ]+)',r))) for r in open('symbol.log').readlines()[1:]]
for j,col in enumerate(['#13568e','#cf531d','#008277']):
    a=[]
    for i,v in enumerate(data):
        x=66+38*i
        y=108-36*log10(abs(v[j]-[1,-1,0][j]))
        if j==0:t(x-5,345,i+1,12)
        if a:line(*a,x,y,col,2.4)
        a=x,y
        out.append(f'<circle cx="{x}" cy="{y}" r="3.4" fill="{col}"/>')
    t(75+130*j,394,['Electric','Magnetic','Linear pulse'][j],15,col,650)
t(90,370,'Resolution index j, with h = 2⁻ʲ in benchmark units')
line(519,87,519,384)
for i,(a,b,c) in enumerate([('A remote pulse leaves a variance floor','Var ≥ constant × p² h⁻¹²','#b64418'),('Mean-square locality therefore requires','p / h⁶ → 0','#13568e'),('At fixed integrated coupling, this forces','Total electric excitation → 0','#008277')]):
    t(553,117+86*i,a,16)
    t(553,149+86*i,b,22,c,650)
t(551,360,'p is the fraction of events retained. The obstruction')
t(551,381,'assumes fresh rotors initially at zero electric flux.')
open('test.svg','w').write(''.join(out)+'</g></svg>\n')
