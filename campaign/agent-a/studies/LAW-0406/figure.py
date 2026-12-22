"""Deterministic SVG using the analytic lattice and prospective designs."""
from math import log10,erfc,sqrt
from pathlib import Path
navy='#12314b'; teal='#087d74'; amber='#b04f20'; grey='#465d70'; bg='#f4f7fa'
S=['<svg xmlns="http://www.w3.org/2000/svg" width="1150" height="480" viewBox="0 0 1150 480" role="img"><title>Nonzero charge can hide at large Higgs weight. One direct experiment can reject a specified alternative.</title><rect width="1150" height="480" fill="'+bg+'"/>']
def txt(x,y,t,sz=15,c=navy,b=400,anchor="start"):
    S.append(f'<text x="{x:.2f}" y="{y:.2f}" font-family="DejaVu Sans, sans-serif" font-size="{sz}" font-weight="{b}" fill="{c}" text-anchor="{anchor}">{t}</text>')
def line(x,y,X,Y,c='#d2dce3',w=1):
    S.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{X:.2f}" y2="{Y:.2f}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    S.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.8" fill="{c}" stroke="white"/>')
txt(35,40,'LAW-0406    /    What can a neutron charge test decide?',24,navy,700)
txt(35,70,'A family of allowed charges approaches zero. A finite measurement separates only specified alternatives.',16,grey)
txt(35,115,'01    Smallest allowed magnitude',18,navy,700)
txt(597,115,'02    Power of a direct deflection test',18,navy,700)
txt(35,139,'Equality at d = 6t + 5. The Higgs weight is 3d.',14,grey)
txt(597,139,'Two-sided test at 5% size. Total uncertainty includes bias control.',14,grey)
line(568,101,568,440)
for j in range(0,25,6):
    y=168+7.6*j
    line(99,y,524,y)
    txt(90,y+5,'1' if not j else '1e−'+str(j),13,grey,400,'end')
    x=99+425*j/24
    txt(x,374,'1' if not j else '1e'+str(j),13,grey,400,'middle')
for j in range(1,601):
    def pt(i):return 99+425*i/600,168+7.6*log10(1+10**(24*i/600))
    line(*pt(j-1),*pt(j),teal,3)
for j in [0,2,6,10,14,18,22]:
    d=6*10**j+5
    dot(99+425*log10(d)/24,168+7.6*log10(1+d),teal)
line(99,327.6,524,327.6,amber,1.7)
txt(110,317,'Illustrative 1e−21 threshold',14,amber)
txt(310,407,'Integer d  ·  logarithmic scale',14,grey,400,'middle')
txt(35,447,'Bound     |qₙ / qₑ| ≥ 1 / (d + 1)  for nonzero charge',15,teal,700)
for pct in [0,25,50,75,90,100]:
    y=350-1.82*pct
    line(651,y,1092,y,amber if pct==90 else '#d2dce3')
    txt(641,y+5,str(pct)+'%',12,amber if pct==90 else grey,400,'end')
for i in range(6): txt(651+441*i/5,374,str(i),13,grey,400,'middle')
for miss,c in [(1,amber),(3.5,teal)]:
    def point(s):
        f=lambda x:erfc(-x/sqrt(2))/2
        return 651+441*s/5,350-182*(f(miss/s-1.95996398454)+f(-miss/s-1.95996398454))
    for j in range(1,501): line(*point(max(.001,(j-1)/100)),*point(j/100),c,3)
    dot(*point(miss/3.241515),c)
txt(871,407,'Total standard error  ·  units of 10⁻²² e',14,grey,400,'middle')
txt(597,447,'Miss 3.5 × 10⁻²² e',15,teal,700)
txt(864,447,'Miss 1 × 10⁻²² e',15,amber,700)
Path("results.svg").write_text(''.join(S)+'</svg>\n')
