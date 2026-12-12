from math import pi
angles=[(3/5,5/13,8/17),(12/13,4/5,15/17)]
short=['','A','B','C','AB','AC','BC','ABC','ABab','Aa','Bb','Cc','AA','BB','CC']
held=['BAba','ACac','BCbc','ACbacB']
laws=['direct','memory','mixed','opposite']
windows=[[(k*pi/2,1)] for k in range(4)]+[[((2*k+1)*pi/4,1)] for k in range(8)]
for s in (1,-1):
    windows.append([(2*pi*k/3,(3+s*v)/18) for k,v in enumerate([2,1,-1,-2,-1,1])])
for r in (0,1):
    windows.append([((4*k+2*r)*pi/9,1/9) for k in range(9)])
N=2**24
