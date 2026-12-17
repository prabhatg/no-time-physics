from expansion import z,dm,em,dh,eh,fit,template
o=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="444" viewBox="0 0 940 444" font-family="sans-serif" fill="#142d46">',
   '<rect width="940" height="444" fill="#f9fbfc"/>']
def label(x,y,t,size=14,col='#142d46',anchor='start'):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}">{t}</text>')
label(32,39,'Where the count model misses the distances',24)
label(32,64,'Forecast minus measurement, divided by the reported error on each coordinate',15)
models=[('A and U','#196795'),('C, adjustable cell','#ca5a17'),('C, unit cell','#793d8a')]
for c,(t,color) in enumerate(models):
    label(32+185*c,95,'●  '+t,15,color)
pred=[]
for c in range(3):
    a,b,*_=fit(c,5,(.15,.5,20,40))
    pred.append(template(a,c)*b)
for j,(name,value,sigma) in enumerate([('Transverse   DM / rd',dm,em),('Radial   DH / rd',dh,eh)]):
    l=70+458*j
    label(l,132,name,18)
    o.append(f'<rect x="{l+305}" y="140" width="66" height="220" fill="#e4eaf0"/>')
    for k in range(-8,9,2):
        y=250-k*13
        label(l-12,y+5,k,13,anchor='end')
        color='#647990' if not k else '#ccd7df'
        o.append(f'<path d="M{l} {y} h371" stroke="{color}"/>')
    for i,zi in enumerate(z):
        x=l+28+i*62
        label(x,380,'%.3f'%zi,13,anchor='middle')
        for c,(_,color) in enumerate(models):
            y=250-13*(pred[c][i,j]-value[i])/sigma[i]
            assert 139<y<361
            o.append(f'<circle cx="{x+10*(c-1)}" cy="{y:.2f}" r="4.5" fill="{color}"/>')
label(32,416,'Redshift by bin  ·  Shading marks the reserved pair. Fits include within-bin correlations.  ·  DESI DR2 II, Table 1',14)
print('\n'.join(o+['</svg>']))
