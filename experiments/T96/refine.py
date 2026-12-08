"""The preregistered 3→4 accuracy score is retained in checks.csv."""
from color import Meson, Reference
from record import write
rows=[]
for j in (.28,.42):
    models=[Meson(d,.55,j,N=23 if d==5 else 17) for d in (3,4,5)]
    for sign,s in zip((-1,1),Reference().hits(.94)):
        p=[m.p1(m.state(s)) for m in models]
        rows.append(dict(J=j,branch_sign=sign,degree3=p[0],degree4=p[1],degree5=p[2],
                         change_34=abs(p[0]-p[1]),change_45=abs(p[1]-p[2])))
write("refinement.csv",rows)
