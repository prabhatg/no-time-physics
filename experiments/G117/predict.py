from base import *
def run(out):
    c=config(); data=read('G116_stamps.csv');m,k=c['mass'],c['K'];a,b=[float(next(r['incident_E'] for r in data if r['mode']=='coast' and r['branch']==z)) for z in ('AB_10','BA_10')]; rows=[]
    for name,eb in [('wide',b),('near',a+(b-a)*c['gap_fraction'])]:
        hs=[math.sqrt(k*k+2*e*k/m) for e in (a,eb)];h,j=hs;g=1+k*k
        target=[g*c['x']+v*c['wait'] for v in hs]
        for rig,x,ws in [('reference',c['x'],[c['wait']]*2),('A_match',target[0]/g,[0.,0.]),('hidden',c['shorter_space'],[(t-g*c['shorter_space'])/u for t,u in zip(target,hs)])]:
            r,t=[g*x+u*w for u,w in zip(hs,ws)]; step=c['quantum'];rq,tq=[step*math.floor(v/step+.5) for v in (r,t)]
            w=(t-r)/(j-h);wq=(tq-rq)/(j-h)
            rows+=record(name+'/'+rig,echo_A=r,echo_B=t,local_A=ws[0],local_B=ws[1],inferred_x=(r-h*w)/g,inferred_w=w,
                         quantized_x=(rq-h*wq)/g,quantized_w=wq,w_error_bound=step/(j-h),true_x=x)
    write(out,'forecast.csv',rows)
if __name__=='__main__':run(sys.argv[1])
