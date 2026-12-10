"""Replay the full material and clock ledger independently for the decisive histories."""
import csv,json,cmath,math
j=json.load(open('witnesses.json'))['reverse_bypass']
traces={'signed_min':j['signed'],'positive_min':j['positive'],'nonnegative_min':j['nonnegative'],'registered':j['registered'],
        'hand_six':['B-S+S+S+A+R+','A+R+B+S-S-S+'],'blocked':['A+R+B-S+S+S+'],
        'gross_only':['A+A+B+B-B+R+R+'],'extrema':[j['extreme4'],j['extreme-4']]}
with open('ledger.csv','w') as f:
    rec=csv.writer(f,lineterminator='\n')
    rec.writerow('comparison id event action accepted X Z Y fuelA fuelB fuelR fuelS wasteA wasteB wasteR wasteS deniedA deniedB deniedR deniedS A B R S grossA grossB'.split())
    for name,paths in traces.items():
        fields=[]
        for n,path in enumerate(paths):
            s=[2,2,2]
            cap=[3,3,3,0 if name=='gross_only' else 4]
            spent=[0]*4
            denied=[0]*4
            net=[0]*4
            for i in range(0,len(path),2):
                op=path[i:i+2]
                p='ABRS'.index(op[0])
                sign=1 if op[1]=='+' else -1
                flow=[(-1,1,0),(0,-2,2),(1,0,-1),(0,-1,1)][p]
                after=[x+y*sign for x,y in zip(s,flow)]
                success=min(after)>=0 and max(after)<=4
                spent[p]+=1
                assert spent[p]<=cap[p]
                if success:
                    s=after
                    net[p]+=sign*max(flow)
                else: denied[p]+=1
                gross=(spent[0]-denied[0],2*(spent[1]-denied[1]))
                rec.writerow([name,n,i//2+1,op,int(success),*s,*[v-u for v,u in zip(cap,spent)],*spent,*denied,*net,*gross])
            if name=='blocked':
                assert denied[1]==1
                continue
            assert not any(denied) and s==[2]*3 and net[0]-net[1]==net[3]
            if name=='gross_only':
                assert gross==(2,6) and net==[2,2,2,0]
            if name=='extrema':
                assert abs(net[3])==4
            if name in ('signed_min','nonnegative_min','positive_min','registered','hand_six'):
                assert net[0]>0
                fields.append(((spent,net[0],gross),net[1]))
            if name=='registered':
                a,b=[cmath.exp(2j*math.pi*x/17) for x in net[:2]]
                dark=abs(a-b)**2/4
                q=(a*b.conjugate()).imag
                assert abs(dark-(1-math.cos(4*math.pi/17))/2)<1e-10
                assert abs(q-math.sin(2*math.pi*net[3]/17))<1e-10
                print('registered A B S dark quadrature',net[0],net[1],net[3],round(dark,12),round(q,12))
        if fields:
            assert fields[0][0]==fields[1][0] and fields[0][1]!=fields[1][1]
            if name=='registered':assert {x[1] for x in fields}=={0,4}
            print(name,'length',len(paths[0])//2,fields)
