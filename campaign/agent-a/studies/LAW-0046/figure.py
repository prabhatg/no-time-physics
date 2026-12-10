"""Deterministic SVG from the model probabilities and paired sample."""
from csv import DictReader
from html import escape
from pathlib import Path
def data(f):
    with open(f+'.csv') as stream:return list(DictReader(stream))
scores={(r['world'],r['route'],r['group']):float(r['actual']) for r in data('scores') if r['metric']=='both_control'}
obs={r['world']:r for r in data('contrasts') if r['metric']=='score'}
ink='#102d41'; blue='#00746d';red='#af4924';muted='#426177';grey='#d0dce2'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="622" viewBox="0 0 1080 622" role="img" aria-labelledby="heading">','<title id="heading">Shared source noise and a detector that reads source tags have the same signature</title>','<rect width="1080" height="622" fill="#fbfbf8"/>']
def label(x,y,t,n=17,c=ink,w=400,a='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{n}" font-weight="{w}" fill="{c}" text-anchor="{a}">{escape(t)}</text>')
def line(x,y,u,v,c=grey,w=1):
    s.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c,r=6):
    s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
label(36,38,'LAW-0046     /     SIMULATED CLOCK READOUT',15,blue,700)
label(36,84,'A detector that reads the tag can mimic the source',32,ink,700)
label(36,119,'Each reader passes 62.5% of the singlet controls. Crossing the right carriers changes which pairs agree.',18,muted)
line(36,147,1040,147,ink)
label(36,180,'Origin of noise',17,ink,700)
label(259,180,'Both controls pass (%)',17,ink,700)
label(660,180,'Signed error contrast after crossing',17,ink,700)
label(260,211,'Straight',14,muted)
label(393,211,'By source',14,blue)
label(530,211,'By bank',14,red)
def xpos(x):return 850+x*580
for t in [-.25,0,.25]:
    x=xpos(t)
    line(x,222,x,488,ink if t==0 else grey,1.2)
    label(x,211,('0' if t==0 else '%+.2f'%t),14,muted,400,'middle')
for j,(w,name) in enumerate([('independent','Independent'),('source','Shared at source'),('bank','Shared at bank'),('mixed','Mixture'),('tag','Bank reads tag')]):
    y=253+j*52
    label(36,y,name,17,ink,700 if w in ('tag','source') else 400)
    for x,r,g,col in [(262,'straight','source',muted),(400,'crossed','source',blue),(530,'crossed','bank',red)]:
        q=scores[w,r,g]
        label(x,y,'%.2f'%(q*100),18,col,700)
        line(x,y+9,x+100*q/.55,y+9,col,3)
    row=obs[w]; est=float(row['estimate']);se=float(row['se']);pred=float(row['expected'])
    dot(xpos(pred),y-9,ink)
    line(xpos(est-2*se),y+5,xpos(est+2*se),y+5,blue,3)
    dot(xpos(est),y+5,blue,5)
    if j<4:line(34,y+26,1041,y+26)
line(36,499,1040,499,ink)
dot(45,530,ink)
label(63,536,'Model prediction',16)
line(237,530,277,530,blue,3);dot(257,530,blue,5)
label(290,536,'Sample estimate ± 2 standard errors, 64 million blocks per case',16)
label(36,581,'Contrast = score covariance by source minus covariance by detector bank. Every reported label is correct.',16,muted)
Path('crossing.svg').write_text('\n'.join(s+['</svg>','']))
