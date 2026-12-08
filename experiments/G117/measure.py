from base import *
import numpy as np
from scipy.optimize import brentq
def run(out):
    c=config();rows=[];stamps=[];summaries=[];bench=read('G116_stamps.csv');a,b=[float(next(r['incident_E'] for r in bench if r['mode']=='coast' and r['branch']==name)) for name in ('AB_10','BA_10')]
    k=c['K'];m=c['mass'];v=(k*k-1)/(k*k+1);gamma=1/math.sqrt(1-v*v)
    def ray(x,e,wait):
        t=brentq(lambda t:x+v*t-t,0,100); E=gamma*m+e;P=gamma*m*v+e;star=math.sqrt(E**2-P**2);t2=t+wait*E/star;x2=t+wait*P/star
        return t2+x2,c['clock_origin']+t/gamma,c['clock_origin']+t/gamma+wait
    for name,B in [('wide',b),('near',a+(b-a)*c['gap_fraction'])]:
        es=[a,B];target=[ray(c['x'],e,c['wait'])[0] for e in es]
        xalt=brentq(lambda x:ray(x,a,c['alternative_wait'])[0]-target[0],1,50)
        wh=[brentq(lambda w:ray(c['shorter_space'],e,w)[0]-ref,0,8) for e,ref in zip(es,target)]
        for rig,x,ws in [('reference',c['x'],[c['wait']]*2),('A_match',xalt,[c['alternative_wait']]*2),('hidden',c['shorter_space'],wh)]:
            readings=[];proper=[]
            for i,(e,w) in enumerate(zip(es,ws)):
                stamp,tin,tout=ray(x,e,w);readings.append(stamp);proper.append(tout-tin)
                stamps.append(dict(colors=name,rig=rig,line='AB'[i],incident=e,initial_x=x,station_launch=0,station_return=stamp,mirror_in=tin,mirror_out=tout,reported_wait=tout-tin))
            C=np.array([[ray(1,e,0)[0],ray(0,e,1)[0]] for e in es]);q=c['quantum'];rounded=np.floor(np.array(readings)/q+.5)*q
            xi,wi=np.linalg.solve(C,readings);xq,wq=np.linalg.solve(C,rounded);radius=q*.5*sum(abs(np.linalg.inv(C)[1]))
            rows+=record(name+'/'+rig,echo_A=readings[0],echo_B=readings[1],local_A=proper[0],local_B=proper[1],inferred_x=xi,inferred_w=wi,
                         quantized_x=xq,quantized_w=wq,w_error_bound=radius,true_x=x)
            summaries.append(dict(colors=name,rig=rig,true_x=x,inferred_x=xi,inferred_common_wait=wi,rounded_x=xq,rounded_wait=wq,
                                  rounded_A=rounded[0],rounded_B=rounded[1],absolute_wait_error_bound=radius,local_A=proper[0],local_B=proper[1]))
    S=lambda grid,rig:next(r for r in summaries if r['colors']==grid and r['rig']==rig)
    R=lambda grid,rig,line:next(r for r in stamps if r['colors']==grid and r['rig']==rig and r['line']==line)['station_return']
    bencherr=max(abs(R('wide','reference',l)-float(next(r['return_t'] for r in bench if r['mode']=='coast' and r['branch']==which))) for l,which in [('A','AB_10'),('B','BA_10')])
    check(out,rows,[('transfer from G116',bencherr,'<=',2e-9),('A-matched rival B difference',abs(R('wide','reference','B')-R('wide','A_match','B')),'>=',.03),
                    ('hidden local delays',min(S('wide','hidden')['local_A'],S('wide','hidden')['local_B']),'>=',1.01),('near/wide rounding-condition ratio',S('near','reference')['absolute_wait_error_bound']/S('wide','reference')['absolute_wait_error_bound'],'>=',30)])
    write(out,'local_stamps.csv',stamps);write(out,'inversion.csv',summaries)
    figure(out,'Changing the mirror can hide a change in separation','Coordinate separation, in supplied length units',[(r['rig']+' true',r['true_x']) for r in summaries[:3]]+[(r['rig']+' echoes, common wait',r['inferred_x']) for r in summaries[:3]])
if __name__=='__main__':run(sys.argv[1])
