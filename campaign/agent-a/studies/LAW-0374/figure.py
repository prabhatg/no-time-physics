from pathlib import Path
rows=[[float(i) for i in l.split()] for l in Path('pulse.log').read_text().splitlines()[2:7]]
a=['<svg xmlns="http://www.w3.org/2000/svg" width="1020" height="418" viewBox="0 0 1020 418"><rect width="1020" height="418" fill="#f7f9fc"/>']
def text(x,y,msg,n=17,color='#102941',w=400):
    a.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-weight="{w}" font-size="{n}" fill="{color}">{msg}</text>')
def bar(x,y,w,color):
    a.append(f'<rect x="{x}" y="{y}" width="{w:.3f}" height="16" fill="{color}" rx="3"/>')
text(30,43,'Reversing the pulse changes the ruler reading',28,w=700)
text(30,75,'The full volume is unchanged. The ruler uses a separate pair of spacelike markers.',18)
text(30,124,'Pulse',18,w=700)
text(232,124,'Excess volume',18,w=700)
text(619,124,'Width after / before',18,w=700)
for i,(_,f,b,p,w,*_) in enumerate(rows):
    y=160+43*i
    text(30,y,['Flat','Constant','Sign reversal','Strong early','Strong late'][i])
    bar(232,y-14,245*(f-1)/.03,'#277188')
    text(491,y,'%.3f%%'%(100*(f-1)))
    bar(619,y-14,245*w,'#a24e24')
    text(879,y,'%.4f'%w)
text(30,388,'LAW-0374   /   Exact plane-wave targets evaluated numerically. All bars start at zero.',16,'#39566e')
Path('results.svg').write_text('\n'.join(a+['</svg>'])+'\n')
