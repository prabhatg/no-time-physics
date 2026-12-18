"""Boundary ratios, computed from finite.log."""
print('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="455" viewBox="0 0 900 455"><rect width="900" height="455" fill="#fafaf7"/><g font-family="sans-serif" fill="#132941">')
def label(x,y,s,size=15,weight=400,color='#132941'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}">{s}</text>')
label(35,40,'Boundary response on 768 synthetic causal diamonds',24,700)
label(35,68,'Mean integrated half-curvature / joint area    ·    Shaded band spans 0.8 to 1.2',16)
for j,m in enumerate([128,512,2048]):
    x=78+273*j
    label(x+40,106,'Mean count '+str(m),16,600)
    print(f'<rect x="{x}" y="264" width="231" height="28" fill="#dbe9d1"/>')
    for i in range(4):
        y=348-70*i
        print(f'<path d="M{x} {y}h231" stroke="#8396a4" stroke-dasharray="3 3"/>')
        label(x-21,y+5,str(i))
    for k,r in enumerate(['1.375','1.5','4']):
        label(x+14+k*77,373,r)
        for n,col in enumerate(['#27539b','#cb561f']):
            row=open('finite.log').read().splitlines()[j*16+1+3*n+k].split()
            assert row[1]==r
            v=float(row[11])
            h=70*v
            print(f'<rect x="{x+10+k*77+n*25}" y="{348-h:.3f}" width="22" height="{h:.3f}" fill="{col}"/>')
label(62,417,'r = nonlocal length / event length',16)
label(465,417,'■  Links',17,600,'#27539b')
label(620,417,'■  Signed layers',17,600,'#cb561f')
print('</g></svg>')
