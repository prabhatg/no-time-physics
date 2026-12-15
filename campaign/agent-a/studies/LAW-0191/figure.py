import csv
def rows(p):
    with open(p) as f:return list(csv.DictReader(f))
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 380" role="img"><title>Physical weight ceiling and moving binding test</title><rect width="940" height="380" fill="#fafaf7"/><g font-family="sans-serif" fill="#172c39">')
def label(x,y,s,size=14,align="start",color="#172c39"):
    print(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{align}" fill="{color}">{s}</text>')
def line(x,y,a,b,c="#bfcbc9",w=1):
    print(f'<path d="M{x} {y} L{a} {b}" fill="none" stroke="{c}" stroke-width="{w}"/>')
label(25,34,"How much of the pair can survive?",21)
label(25,60,"Upper limit on mean residue, moving shell",15)
label(503,34,"Speed agreement can mislead",21)
label(503,60,"Moving binding × boost / rest binding",15)
line(465,20,465,355)
for j in range(6):
    y=300-j*40
    label(57,y+5,str(j*10)+'%',13,"end")
    line(65,y,435,y)
label(428,92,"half-weight target",13,"end","#963712")
colors=["#183557","#107875","#d88728","#a44220"]
b=rows("bounds.csv")
for i,d in enumerate([10,20,40,80]):
    for j,row in enumerate(b[i*4:i*4+4]):
        ht=200*float(row["upper_ratio_shell"])
        x=85+90*i+16*j
        line(x,300,x,round(300-ht,2),colors[j],12)
        if i==0:
            line(99+j*80,354,115+j*80,354,colors[j],7)
            label(120+j*80,359,"N="+row["N"],13)
    label(109+90*i,322,"1/"+str(d),14,"middle")
label(37,322,"m",14)
e=rows("exchange/finite.csv")
for j in (1,2,3):
    y=305-68*j
    line(540,y,910,y,"#168077" if j==1 else "#bccdca",2 if j==1 else 1)
    label(532,y+5,str(j),14,"end")
for j,m in enumerate(["0","2","1"]):
    color=[colors[1],colors[2],colors[3]][j]
    label(612,302+24*j,["Full Maxwell","Instantaneous transverse","Coulomb only"][j],14)
    line(577,297+24*j,602,297+24*j,color,5)
    for i,p in enumerate([.5,1,2]):
        r=[z for z in e if z["model"]==m and float(z["eta"])==0 and float(z["P_M"])==p]
        a=min(float(z["ratioL"]) for z in r)
        b=max(float(z["ratioU"]) for z in r)
        x=580+130*i+19*j
        lo,hi=round(305-68*a,2),round(305-68*b,2)
        line(x,hi,x,lo,color,6)
        for y in [hi,lo]:line(x-6,y,x+6,y,color,4)
        if j==1:label(x,272,str(p),14,"middle")
label(515,272,"P/M",14)
print("</g></svg>")
