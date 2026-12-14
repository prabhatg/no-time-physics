import matplotlib.pyplot as p
from matplotlib.patches import Rectangle
import csv
R=list(csv.DictReader(open("couplings.csv")))
fig,axs=p.subplots(2,3,figsize=(10,5.7),gridspec_kw={'width_ratios':[9,7,7]})
fig.subplots_adjust(left=.20,right=.96,bottom=.17,top=.74,hspace=.55,wspace=.20)
fig.text(.04,.92,'Which pairs can a singlet couple?',size=19,weight='bold',color='#152b41')
fig.text(.04,.855,'Each colored square marks an available cubic entry in a sparse cohomology basis.',size=11)
for i,f in enumerate(['1111','1110']):
    for j,h in enumerate([0,2,1]):
        a=axs[i,j];a.axis('off')
        m,n=[(6,9),(4,7),(4,7)][j]
        data=[r for r in R if r['f']==f and int(r['sector'])==h]
        def lookup(key):return sorted(set(int(r[key]) for r in data))
        entries={(lookup('col').index(int(r['col'])),lookup('row').index(int(r['row']))) for r in data}
        for x in range(n):
            for y in range(m):
                a.add_patch(Rectangle((x,y),.93,.90,facecolor=('#027d78' if i==0 else '#bc501a') if (x,y) in entries else '#e4ebf1'))
        a.set(xlim=(0,n),ylim=(m,0))
        a.set_title(['L','Q','Qᶜ'][j]+'   ·   rank '+str([[2,0,0],[5,2,2]][i][j]),size=12,weight='bold')
    fig.text(.04,[.60,.265][i],['Full rank','Rank three'][i],weight='bold',size=12)
    fig.text(.04,[.55,.215][i],['(1, 1, 1, 1)','(1, 1, 1, 0)'][i],size=11)
fig.text(.04,.065,'Rows are conjugates, columns are copies. The lower ranks are algebraic maxima before flatness tests.',size=10)
fig.savefig('support.png',dpi=150)
