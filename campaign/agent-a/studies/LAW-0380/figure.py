from pathlib import Path
lines=Path('sm.log').read_text().split('method fit')[0].splitlines()
one=[float(row.split()[-1]) for row in lines if row.startswith('zero lambda') and '0.11800000' in row and '172.10000000' in row][0]
two=[float(row.split()[-1]) for row in lines if row.startswith('double zero') and '0.11800000' in row][0]
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 435" width="940" height="435"><title>Conditional Higgs masses for two imposed Planck boundary conditions</title><rect width="940" height="435" fill="#f8fafc"/>']
def label(x,y,t,fs=17,color='#162f48',bold=400):
 out.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans, sans-serif" font-size="{fs}" font-weight="{bold}">{t}</text>')
def X(m):return 264+(m-124)*61
def box(x,y,w,h,c):
 out.append(f'<rect x="{x:.3f}" y="{y}" width="{w:.3f}" height="{h}" fill="{c}"/>')
label(30,44,'Two imposed Planck conditions give different Higgs masses',25,bold=700)
label(30,78,'Top-dominant two-loop calculation at αs(MZ) = 0.1180',18)
for i in range(124,134):
 box(X(i),110,1,216,'#dce3ec')
 label(X(i)-13,350,i,15)
box(X(125.02),110,X(125.24)-X(125.02),216,'#c1e6dc')
for i,(t,m,c) in enumerate([('PDG measurement',125.13,'#04645d'),('Quartic zero',one,'#294e97'),('Quartic and slope zero',two,'#9a401b')]):
 y=148+i*72
 label(28,y+5,t,17)
 out.append(f'<circle cx="{X(m):.2f}" cy="{y}" r="7" fill="{c}"/>')
 label(X(m)+13,y+6,f'{m:.2f}',17,c,700)
label(860,350,'GeV',15)
label(28,392,'Green band shows the quoted ±0.11 GeV measurement uncertainty. Model points are conditional.',16)
label(28,417,'The first calculation fixes the top pole mass at 172.1 GeV. The second solves for it.',16)
Path('results.svg').write_text(''.join(out)+'</svg>'+chr(10))
