import numpy as np
import matplotlib.pyplot as plt
import csv
navy='#173550';red='#A04020';teal='#006B67'
plt.rcParams.update({'text.color':navy,'axes.labelcolor':navy,'xtick.color':navy,'ytick.color':navy,
                     'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
                     'font.size':10,'axes.edgecolor':'#ABC2CF','font.family':'DejaVu Sans'})
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4.8))
fig.subplots_adjust(top=.73,left=.07,right=.965,bottom=.22,wspace=.26)
fig.text(.042,.9,'Equal conversion, opposite charged response',fontsize=17,weight='bold')
fig.text(.042,.825,'Bicubic compactification   /   transverse circle   /   fixed charge labels   /   no KK momentum',fontsize=11)
r=2.**np.linspace(-2,2,129);D=r*r+r+1
F=(r-1)**2/(2*D);S=-3*(r*r-1)/(2*D)
with open('curve.csv','w') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['x_over_y','F','S'])
    for row in zip(r,F,S):w.writerow(['%.10g'%v for v in row])
for ax,Y,col,labs,title in [(a,F,teal,['1/14','1/14'],'Converted power ratio  F'),(b,S,red,['+9/14','−9/14'],'Signed mass response  S')]:
    ax.set_xscale('log',base=2);ax.set_xticks([.25,.5,1,2,4],['¼','½','1','2','4'])
    ax.grid(axis='y',color='#DEE7EB')
    ax.set_title(title,loc='left',weight='bold',fontsize=11)
    ax.set_xlabel('Shape  x / y');ax.plot(r,Y,color=col,lw=2.5)
    ax.axvline(1,color=navy,ls=':',lw=.9)
    for i,lab in zip([32,96],labs):
        ax.scatter([r[i]],[Y[i]],s=55,c=col,edgecolors='white',zorder=4)
        ax.annotate(lab,(r[i],Y[i]),xytext=((20 if i==32 else -20) if ax==a else 0,12),textcoords='offset points',ha='center',color=col,weight='bold')
fig.text(.042,.043,'Analytic response at leading order. The mass comparison uses a pure plus input and a nonzero radion signal.',fontsize=9)
fig.savefig('comparison.png',dpi=150)
