import csv
rows=[r for r in csv.DictReader(open('/home/claude/scratch/w592/campaign/agent-a/studies/LAW-0276/hits.csv'))]
hits=[float(r['beta']) for r in rows if float(r['status'])>0 and .65<=float(r['omega'])<=.75]
print("target hits",len(hits),"beta range",min(hits),max(hits),"ratio to .00783:",min(hits)/.00783,max(hits)/.00783)
print("conformal mass in de Sitter: 12*xi*H^2 with xi=1/6 ->",12/6,"H^2 (A's m^2=2H^2 field is the conformally coupled scalar)")
